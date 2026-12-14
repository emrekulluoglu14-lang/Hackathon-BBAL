"""
ISTANBUL IKLIM KALKANI - Tek ekranli prototip
Calistirma:  streamlit run app.py
Once:        python veri_hazirla.py   (data/ilce_risk.csv ve data/ilce_gunluk.csv olusur)
"""
import os
import re
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

WHO_24SAAT = {"pm10": 45, "pm2_5": 15, "no2": 25}   # WHO 2021, 24 saatlik kilavuz (ug/m3)
KIRLETICI_AD = {"pm10": "PM10", "pm2_5": "PM2.5", "no2": "NO2"}
SEVIYE_RENK = {"Düşük": "#2e9e44", "Orta": "#f2c12e", "Yüksek": "#f07f1d", "Çok yüksek": "#d62828"}
VERI_YOK_RENK = "#d9d9d9"
SVG_DOSYASI = "assets/istanbul.svg"

st.set_page_config(page_title="İstanbul İklim Kalkanı", layout="wide")


# ---------------- Veri ----------------
@st.cache_data
def veri_yukle(son_degisim):
    """son_degisim: CSV'nin degisme zamani. Dosya degisince onbellek yenilenir (eski veri gosterilmez)."""
    risk = pd.read_csv("data/ilce_risk.csv", encoding="utf-8-sig")
    gunluk = pd.read_csv("data/ilce_gunluk.csv", encoding="utf-8-sig", parse_dates=["tarih"])
    if os.path.exists("data/sicaklik_ilce.csv"):
        sicaklik = pd.read_csv("data/sicaklik_ilce.csv", encoding="utf-8-sig", parse_dates=["tarih"])
    else:
        sicaklik = None
    return risk, gunluk, sicaklik


if not (os.path.exists("data/ilce_risk.csv") and os.path.exists("data/ilce_gunluk.csv")):
    st.error("Veri yok. Önce terminalde şunu çalıştırın:  python veri_hazirla.py")
    st.stop()

risk, gunluk, sicaklik = veri_yukle(os.path.getmtime("data/ilce_risk.csv"))


# Harita katmanlari: ad -> skor sutunu (sadece verisi olanlar gosterilir)
KATMANLAR = {"Toplam iklim riski": "risk_skoru", "Hava kirliliği": "hava_skoru", "Sıcaklık": "isi_skoru"}
KATMANLAR = {ad: sutun for ad, sutun in KATMANLAR.items() if sutun in risk and risk[sutun].notna().any()}


def seviye(skor):
    """0-25 Dusuk, 25-50 Orta, 50-75 Yuksek, 75-100 Cok yuksek (takimin sectigi araliklar)."""
    if skor < 25:
        return "Düşük"
    if skor < 50:
        return "Orta"
    if skor < 75:
        return "Yüksek"
    return "Çok yüksek"


def renk(skor):
    return VERI_YOK_RENK if pd.isna(skor) else SEVIYE_RENK[seviye(skor)]


def tahmini_mi(satir, sutun):
    """Hava verisi modelden geliyorsa kesikli/soluk ciz. Sicaklik katmaninda hepsi model, ayrim yok."""
    return sutun != "isi_skoru" and "tahmini" in satir["kaynak"]


# ---------------- SVG harita ----------------
def sade(metin):
    """Turkce harfleri sadelestirir: 'Kadıköy' -> 'kadikoy' (SVG id eslesmesi icin)."""
    tablo = str.maketrans("ıİşŞğĞüÜöÖçÇ", "iissgguuoocc")
    return re.sub(r"[^a-z0-9]", "", metin.translate(tablo).lower())


ILCE_SADE = {sade(i): i for i in risk["ilce"]}
ESKI_ADLAR = {"eyup": "Eyüpsultan",   # eski adi
              "eminonu": "Fatih"}      # Eminonu 2008'de Fatih'e baglandi
for eski, yeni in ESKI_ADLAR.items():
    if yeni in set(risk["ilce"]):      # sadece verisi olan ilceler eslenir
        ILCE_SADE[eski] = yeni


def idden_ilce(svg_id):
    """SVG id'sini ilce adina cevirir. Once birebir, sonra 'icinde geciyor mu' kontrolu."""
    s = sade(svg_id)
    if s in ILCE_SADE:
        return ILCE_SADE[s]
    adaylar = [ad for ad in ILCE_SADE if ad in s]
    return ILCE_SADE[max(adaylar, key=len)] if adaylar else None


def svg_boya(svg, secili, sutun):
    """Her ilce sekline risk rengini, fare ustune gelince gorunen baslik ekler."""
    bilgi = risk.set_index("ilce")
    bulunan = set()

    def degistir(m):
        etiket, tur = m.group(0), m.group(1)
        id_bul = re.search(r'\bid="([^"]+)"', etiket)
        if not id_bul:
            return etiket
        ilce = idden_ilce(id_bul.group(1))
        if ilce is None:
            return etiket
        bulunan.add(ilce)
        satir = bilgi.loc[ilce]
        kalin = 3 if ilce == secili else 0.6
        # Tahmini (model) ilceler: soluk renk + kesikli kenar; olcum olanlar: tam renk + duz kenar
        ek = "fill-opacity:0.45;stroke-dasharray:4 3;" if tahmini_mi(satir, sutun) else ""
        stil = (f'data-ilce="{ilce}" '
                f'style="fill:{renk(satir[sutun])};stroke:#222;stroke-width:{kalin};{ek}"')
        baslik = f'<title>{ilce}: {satir[sutun]}</title>'
        yeni = etiket.replace(f"<{tur}", f"<{tur} {stil}", 1)
        if yeni.endswith("/>"):
            return yeni[:-2] + f">{baslik}</{tur}>"
        return yeni + baslik

    boyali = re.sub(r"<(path|polygon|g)\b[^>]*>", degistir, svg)
    return boyali, bulunan


def bilgi_al(ilce):
    return risk.set_index("ilce").loc[ilce]


def harita_ciz(secili, sutun):
    if not os.path.exists(SVG_DOSYASI):
        st.info(f"Harita dosyası bulunamadı: {SVG_DOSYASI}")
        return
    with open(SVG_DOSYASI, encoding="utf-8") as f:
        svg = f.read()
    # viewBox yoksa ekle (yoksa harita kutuya sigmaz, kesilir)
    kok = re.search(r"<svg\b[^>]*>", svg).group(0)
    if "viewBox" not in kok:
        gen = re.search(r'\bwidth="([\d.]+)', kok).group(1)
        yuk = re.search(r'\bheight="([\d.]+)', kok).group(1)
        svg = svg.replace(kok, kok.replace("<svg", f'<svg viewBox="0 0 {gen} {yuk}"', 1), 1)
    boyali, bulunan = svg_boya(svg, secili, sutun)
    if not bulunan:
        st.warning("SVG'deki id'ler ilçe adlarıyla eşleşmedi. path id'lerini kontrol edin.")
    # Veri olmayan ilceler gri; <g> grubuna verilen renk icindeki sekillere de gecer
    stil = ("<style>svg{width:100%;height:auto;max-height:460px} path,polygon{fill:" + VERI_YOK_RENK +
            "} [data-ilce] path,[data-ilce] polygon{fill:inherit;stroke:inherit;stroke-width:inherit;fill-opacity:inherit;stroke-dasharray:inherit}</style>")
    html = stil + boyali
    if hasattr(st, "iframe"):          # yeni Streamlit surumleri
        st.iframe(html, height=480)
    else:                              # eski surumler
        components.html(html, height=480)
    # Haritada sekli olmayan ilceler (harita 2008 oncesi sinirlari gosteriyor): kutucuk olarak goster
    eksik = sorted(set(risk["ilce"]) - bulunan)
    if eksik:
        st.caption("Bu haritada şekli olmayan ilçeler (skorları aşağıda):")
        kutular = []
        for ilce in eksik:
            satir = bilgi_al(ilce)
            kenar = "dashed" if tahmini_mi(satir, sutun) else "solid"
            arka = renk(satir[sutun]) + ("73" if kenar == "dashed" else "")  # "73" = %45 saydam
            kalin = "3px" if ilce == secili else "1px"
            kutular.append(f"<span style='display:inline-block;margin:2px;padding:2px 8px;border-radius:4px;"
                           f"background:{arka};border:{kalin} {kenar} #222'>"
                           f"{ilce} {satir[sutun]}</span>")
        st.markdown(" ".join(kutular), unsafe_allow_html=True)


# ---------------- Grafikler ----------------
def siralama_grafigi(secili, katman):
    sutun = KATMANLAR[katman]
    veri = risk.dropna(subset=[sutun]).sort_values(sutun)
    fig, ax = plt.subplots(figsize=(6, max(3, 0.28 * len(veri))))
    cubuklar = ax.barh(veri["ilce"], veri[sutun], color=[renk(x) for x in veri[sutun]], edgecolor="#333")
    for cubuk, (_, satir) in zip(cubuklar, veri.iterrows()):
        if tahmini_mi(satir, sutun):
            cubuk.set_hatch("//")
        if satir["ilce"] == secili:
            cubuk.set_linewidth(2.5)
    ax.set_xlim(0, 100)
    ax.set_xlabel(f"{katman} skoru (0-100)")
    ax.set_title(f"İlçe sıralaması: {katman} (taralı = hava verisi tahmini)")
    fig.tight_layout()
    return fig


def zaman_grafigi(ilce):
    veri = gunluk[gunluk["ilce"] == ilce].sort_values("tarih")
    fig, ax = plt.subplots(figsize=(7, 3.4))
    renkler = {"pm10": "#1f77b4", "pm2_5": "#9467bd", "no2": "#d62728"}
    for kod, esik in WHO_24SAAT.items():
        if veri[kod].notna().any():
            ax.plot(veri["tarih"], veri[kod], color=renkler[kod], label=KIRLETICI_AD[kod])
            ax.axhline(esik, color=renkler[kod], linestyle="--", linewidth=1,
                       label=f"WHO {KIRLETICI_AD[kod]} sınırı ({esik})")
    ax.set_ylabel("Günlük ortalama (µg/m³)")
    ax.set_title(f"{ilce} – hava kirliliği, günlük ortalama ({veri['kaynak'].iloc[0]})")
    ax.legend(fontsize=7, ncol=2)
    fig.autofmt_xdate()
    fig.tight_layout()
    return fig


def sicaklik_grafigi(ilce):
    veri = sicaklik[sicaklik["ilce"] == ilce].sort_values("tarih")
    fig, ax = plt.subplots(figsize=(7, 3.4))
    ax.plot(veri["tarih"], veri["tmax"], color="#d62728", label="Gündüz en yüksek")
    ax.plot(veri["tarih"], veri["tmin"], color="#1f77b4", label="Gece en düşük")
    ax.axhline(20, color="#1f77b4", linestyle="--", linewidth=1, label="Tropikal gece eşiği (20 °C)")
    ax.set_ylabel("Sıcaklık (°C)")
    ax.set_title(f"{ilce} – yaz 2026 günlük sıcaklık (model verisi)")
    ax.legend(fontsize=7)
    fig.autofmt_xdate()
    fig.tight_layout()
    return fig


def goster(deger, birim=""):
    """Bos deger icin 'veri yok' yazar."""
    return "veri yok" if pd.isna(deger) else f"{deger:g}{birim}"


def grafik_ciz(fig):
    st.pyplot(fig)
    plt.close(fig)


# ---------------- Ekran ----------------
st.title("🛡️ İstanbul İklim Kalkanı")
st.caption(f"Uygulama sürümü: 14.12 v6 · Veri güncellendi: "
           f"{pd.Timestamp.fromtimestamp(os.path.getmtime('data/ilce_risk.csv')):%d.%m.%Y %H:%M}")
st.caption("Toplam iklim risk skoru = mevcut bileşenlerin ortalaması: hava kirliliği, sıcaklık (tropikal gece), "
           "kişi başı yeşil alan eksikliği")

mod = st.sidebar.radio("Mod", ["Vatandaş", "Belediye"])
ilceler = risk.sort_values("ilce")["ilce"].tolist()
secili = st.sidebar.selectbox("İlçe seç", ilceler)
katman = st.sidebar.radio("Harita katmanı", list(KATMANLAR))
satir = risk.set_index("ilce").loc[secili]

# --- 1) Harita + toplam skor
sol, sag = st.columns([3, 2])
with sol:
    harita_ciz(secili, KATMANLAR[katman])
    st.markdown(" ".join(f"<span style='background:{r};padding:2px 8px;border-radius:4px'>{s}</span>"
                         for s, r in SEVIYE_RENK.items()) +
                " &nbsp; <span style='display:inline-block;border:1px dashed #222;padding:2px 8px;opacity:.6'>soluk + kesikli = hava verisi tahmini (model)</span>",
                unsafe_allow_html=True)

with sag:
    st.subheader(secili)
    sira = int((risk["risk_skoru"] > satir["risk_skoru"]).sum()) + 1
    st.metric("🛡️ Toplam iklim risk skoru", f"{satir['risk_skoru']} / 100")
    st.write(f"**Seviye:** {seviye(satir['risk_skoru'])} · {len(risk)} ilçe içinde **{sira}.** sırada")
    k1, k2, k3 = st.columns(3)
    k1.metric("Hava", goster(satir["hava_skoru"]))
    k2.metric("Sıcaklık", goster(satir.get("isi_skoru")))
    k3.metric("Yeşil alan", goster(satir.get("yesil_skoru")))
    nufus = satir.get("nufus")
    if pd.isna(nufus):
        st.info("👥 Nüfus verisi yok: data/nufus_ilce.csv koyup python veri_hazirla.py çalıştırın.")
    else:
        st.metric("👥 Nüfus (TÜİK ADNKS 2025)", f"{int(nufus):,}".replace(",", "."))
    st.caption(f"Kişi başı yeşil alan (İBB sorumluluğundaki parklar, korular, kent ormanları): "
               f"{goster(satir.get('kisi_basi_yesil_m2'), ' m²')}")
    if mod == "Vatandaş":
        profil = st.radio("Profil", ["Genel", "Çocuk", "65 yaş üstü", "Açık havada çalışan"], horizontal=True)
        st.caption("Genel bilgilendirmedir, tıbbi tavsiye değildir. Sağlık bilgisi sorulmaz/saklanmaz.")
    else:
        profil = "Genel"

st.divider()

# --- 2) Iki ayri bolum: hava kirliligi ve sicaklik
hava, isi = st.columns(2)
with hava:
    st.header("🌫️ Hava kirliliği")
    st.metric("Hava skoru", f"{goster(satir['hava_skoru'])} / 100")
    if "tahmini" in satir["kaynak"]:
        st.warning("Bu ilçede ölçüm istasyonu yok: değerler TAHMİNİ (Open-Meteo/CAMS model verisi). "
                   "📍 Bu ilçeye hava kalitesi ölçüm istasyonu kurulması önerilir.")
    else:
        st.success("Değerler Bakanlık istasyon ÖLÇÜMÜDÜR.")
    st.caption(f"Dönem: {gunluk['tarih'].min():%d.%m.%Y} – {gunluk['tarih'].max():%d.%m.%Y} · "
               "Skor = günlük ortalamanın WHO 24 saatlik sınırını aştığı günlerin yüzdesi")
    asim = [f"{KIRLETICI_AD[k]}: günlerin %{satir[k + '_asim_yuzde']:g} kadarında sınır aşıldı"
            for k in WHO_24SAAT if pd.notna(satir.get(k + "_asim_yuzde"))]
    st.write(" · ".join(asim))
    son = gunluk[gunluk["ilce"] == secili].sort_values("tarih").iloc[-1]
    asanlar = [KIRLETICI_AD[k] for k, e in WHO_24SAAT.items() if pd.notna(son[k]) and son[k] > e]
    st.write(f"**Son gün ({son['tarih']:%d.%m.%Y}):** " +
             (f"WHO sınırı aşıldı: {', '.join(asanlar)}" if asanlar else "WHO sınırları aşılmadı"))
    if mod == "Vatandaş":
        if asanlar and profil != "Genel":
            st.error(f"{profil} grubu için öneri: uzun ve yorucu dış mekân etkinliklerini azaltın, "
                     "trafiğin yoğun olduğu cadde kenarlarında uzun süre kalmayın.")
        elif asanlar:
            st.warning("Öneri: yoğun trafikli yollardan uzak güzergâhları tercih edin.")
        else:
            st.info("Hava kalitesi kılavuz değerlerin altında; olağan etkinlikler için uygun.")
    grafik_ciz(zaman_grafigi(secili))

with isi:
    st.header("🌡️ Sıcaklık")
    if sicaklik is None or pd.isna(satir.get("isi_skoru")):
        st.info("Sıcaklık verisi yok. Önce: python sicaklik_indir.py, sonra python veri_hazirla.py")
    else:
        st.metric("Sıcaklık skoru", f"{goster(satir['isi_skoru'])} / 100")
        st.warning("Sıcaklık değerleri tüm ilçelerde MODEL verisidir (Open-Meteo/ERA5); "
                   "kentsel ısı adasını tam göstermez.")
        st.caption("Dönem: 01.06.2026 – 31.08.2026 · Skor = yaz günlerinin yüzde kaçında gece en düşük "
                   "sıcaklık 20 °C'nin üstünde kaldı (tropikal gece)")
        st.write(f"Tropikal gece sayısı: **{goster(satir['tropik_gece'])}** · "
                 f"Yaz ortalama gündüz en yüksek: **{goster(satir['yaz_tmax_ort'], ' °C')}**")
        if mod == "Vatandaş" and profil != "Genel":
            st.info(f"{profil} grubu için yaz önerisi: sıcak günlerde öğle saatlerinde uzun süre güneş altında "
                    "kalmayın, bol su için, serin ve gölgeli alanları tercih edin.")
        grafik_ciz(sicaklik_grafigi(secili))

st.divider()

# --- 3) Siralama ve belediye tablolari
g1, g2 = st.columns(2)
with g1:
    grafik_ciz(siralama_grafigi(secili, katman))
with g2:
    if mod == "Belediye":
        st.subheader("Öncelik sıralaması (en riskli 10 ilçe)")
        sutunlar = ["ilce", "risk_skoru", "hava_skoru", "isi_skoru", "yesil_skoru", "nufus", "kaynak"]
        tablo = risk.head(10)[[c for c in sutunlar if c in risk and risk[c].notna().any()]]
        st.dataframe(tablo, hide_index=True)
        st.caption("Az kirletici ölçülen ilçelerde hava skoru tek kirleticiye dayanır; karşılaştırırken dikkat.")
        # Istasyon onerisi: istasyonu olmayan ilceler, tahmini hava skoru en yuksekten baslayarak
        oneriler = risk[risk["kaynak"].str.contains("tahmini")].sort_values("hava_skoru", ascending=False)
        if len(oneriler) > 0:
            st.subheader(f"📍 İstasyon kurulması önerilen ilçeler ({len(oneriler)})")
            st.dataframe(oneriler[["ilce", "hava_skoru"]].rename(
                columns={"hava_skoru": "tahmini_hava_skoru"}), hide_index=True)
            st.caption("Kural: istasyonu olmayan ilçeler tahmini hava skoruna göre sıralanır; "
                       "en üsttekiler istasyon için ilk adaylardır.")
    else:
        st.caption("Belediye modunda burada öncelik ve istasyon önerisi tabloları görünür.")

st.caption("Kaynaklar: T.C. Çevre, Şehircilik ve İklim Değişikliği Bakanlığı Ulusal Hava Kalitesi İzleme Ağı "
           "(istasyon ölçümleri) · Open-Meteo Air Quality API / CAMS (model, 'tahmini' işaretli) · "
           "WHO Global Air Quality Guidelines 2021 (24 saatlik kılavuz değerleri) · "
           "Open-Meteo Historical Weather API / ERA5 (yaz 2026 sıcaklık, model) · "
           "ETCCDI iklim uç indisleri (tropikal gece: en düşük sıcaklık > 20 °C) · "
           "TÜİK ADNKS 2025 (ilçe nüfusu) · İBB Açık Veri Portalı, İstanbul Kentsel Açık ve Yeşil Alan "
           "Koordinatları (YAYSİS; yalnızca İBB sorumluluğundaki alanlar, ilçe belediyesi parkları yok).")
