# İstanbul İklim Kalkanı – çalıştırma

## Klasör
```
iklim_kalkani/
  veri_hazirla.py        <- Excel ölçümleri temizler, risk skoru hesaplar
  app.py                 <- Streamlit tek ekran
  hava_indir.py          <- (önceden verilen) model verisini indirir
  data/olcum/*.xlsx      <- 14 Bakanlık istasyon dosyası
  data/hava_kirliligi_ilce.csv  <- hava_indir.py çıktısı
  assets/istanbul.svg    <- ilçe haritası
```

## Adımlar (VS Code terminali, .venv açık)
```
pip install openpyxl
python veri_hazirla.py
streamlit run app.py
```

## Veri kuralları
- 14 istasyon 13 ilçeye düşer (Üsküdar'da Kandilli + Üsküdar istasyonu var, günlük ortalamaları alınır).
- Bu 13 ilçede yalnızca **istasyon ölçümü** kullanılır. Kalan 26 ilçe model verisidir ve uygulamada **"tahmini (model)"** olarak işaretlenir (haritada soluk renk + kesikli kenar, grafikte taralı çubuk).
- Saatlik "-" değerleri eksik veri sayılır. Gün ortalaması için en az 18 geçerli saat gerekir (%75).
- Dönemin %50'sinden azında geçerli günü olan kirletici kullanılmaz (ör. Fikirtepe PM10 ve PM2.5). Ayrıntı: `data/temizlik_raporu.csv`.

## Risk skoru (0–100)
1. Her kirletici için: günlük ortalamanın WHO 24 saatlik sınırını aştığı günlerin yüzdesi.
   Sınırlar: PM10 45, PM2.5 15, NO2 25 µg/m³.
2. Hava skoru = ölçülen kirleticilerin yüzdelerinin ortalaması.
3. `data/isi_ilce.csv` (sütunlar: `ilce,isi_skoru`) eklenirse: risk = %50 hava + %50 ısı. Yoksa risk = hava skoru.
4. Seviye: 0–25 Düşük, 25–50 Orta, 50–75 Yüksek, 75–100 Çok yüksek (bu aralıkları takım seçti, resmi bir sınıflama değildir).

## İstasyon önerisi
- İstasyonu olmayan her ilçede "istasyon kurulması önerilir" uyarısı çıkar.
- Belediye modunda bu ilçeler tahmini skora göre sıralanır; en üsttekiler ilk adaylardır.
- Harita 2008 öncesi sınırları gösterdiği için 9 ilçenin şekli yok (Arnavutköy, Ataşehir, Bayrampaşa, Başakşehir, Beylikdüzü, Esenyurt, Sancaktepe, Sultangazi, Çekmeköy). Bu ilçeler haritanın altında renkli kutucuk olarak gösterilir; şekil uydurulmadı.

**Sınırlılık:** Bazı ilçelerde tek kirletici ölçülüyor (Kadıköy/Fikirtepe yalnızca NO2). Bu ilçelerin skoru tek kirleticiye dayanır.

## Veri kaynakları
- T.C. Çevre, Şehircilik ve İklim Değişikliği Bakanlığı, Ulusal Hava Kalitesi İzleme Ağı (sim.csb.gov.tr): istasyon verisi indirme, 15.09.2026–14.12.2026, saatlik.
- Open-Meteo Air Quality API (CAMS Avrupa modeli): istasyonu olmayan ilçeler için model tahmini.
- WHO Global Air Quality Guidelines (2021): 24 saatlik kılavuz değerleri.

## Prompt Book kaydı (örnek)
- **Araç:** Claude (Anthropic)
- **Amaç:** İstasyon Excel'lerini temizleyip ilçe risk skoru ve Streamlit ekranı yazmak
- **Prompt:** "bunlar veri dosyaları" + 14 xlsx (proje bağlamı: SVG harita, vatandaş/belediye modu, WHO eşikleri)
- **Çıktı:** veri_hazirla.py, app.py
- **Doğrulama:** 3 ayrı ham dosyadan (Kadıköy NO2, Üsküdar iki istasyon, Sultangazi üç kirletici) aşım yüzdeleri farklı bir yöntemle (openpyxl) yeniden hesaplandı ve aynı çıktı; uygulama tüm ilçeler ve modlar için hatasız çalıştırıldı.
