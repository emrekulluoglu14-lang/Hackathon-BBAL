# İstanbul ilçelerine göre yeşil alanlar: kaynaklar ve YZ kaydı

## Veri Kaynakları Listesi
| # | Kaynak | URL | Erişim | Not |
|---|---|---|---|---|
| 1 | İBB Açık Veri Portalı, "Kentsel Açık ve Yeşil Alanlar" (GeoJSON, katman adı "yaysis_mahal"; açık veri, API key gerekmez) | https://data.ibb.gov.tr/dataset/kentsel-acik-ve-yesil-alanlar/resource/41ddb7a6-6931-4176-9614-2c2892da5307 | 14.12.2026 | Kullanıcı tarafından indirilip yüklendi (proje dosyası "İstanbul Kentsel Açık ve Yeşil Alan Koordinatları", 50,2 MB). 1.371 alan; alanlar: ILCE, MAHALLE (alanın adı), TUR, poligon. |
| 2 | EPSG:32635, WGS 84 / UTM zone 35N (alan hesabı projeksiyonu) | https://epsg.io/32635 | 14.12.2026 | Metre birimli; İstanbul (28–30° D) bu dilimin içinde. |

Not: Veride m² alanı hazır yoktur; tüm alan değerleri poligonlardan hesaplanmıştır. İlçe nüfusu verisi (TÜİK ADNKS) bu ortamdan erişilemediği için kişi başı yeşil alan hesaplanmadı; nüfus değeri uydurulmadı.

## Temizleme ve hesap mantığı
1. 1.371 kaydın hepsi okundu; boş ilçe/tür/geometri yok, birebir tekrar eden geometri yok.
2. 8 geçersiz (kendini kesen) poligon `make_valid` ile onarıldı.
3. Her poligon EPSG:4326'dan EPSG:32635'e dönüştürüldü ve alanı m² olarak hesaplandı.
4. Çakışma kontrolü: 26 çift poligon toplam ~5.100 m² (0,5 ha) üst üste biniyor; toplamın %0,01'i olduğu için düzeltilmedi.
5. İlçe ve tür bazında adet ve toplam alan (m², ha, İstanbul içindeki pay %) hesaplandı.

Sonuçlar: toplam 5.478 ha (54,8 km²). En büyük ilçe toplamı Eyüpsultan (719,0 ha, %13,1; büyük kısmı 15 Temmuz Kent Ormanı), en çok alan Şile'de (104 adet ama toplam yalnızca 34,7 ha). Türlere göre en büyük pay karayolu kavşak/şev/refüj yeşilliklerinde (1.910,9 ha, %34,9), parklar ikinci (1.231,2 ha, %22,5).

## Sınırlamalar
- Veri İBB'nin yönettiği alanların envanteridir; ilçe belediyelerinin parkları, özel/askeri alanlar ve doğal ormanlar dahil olmayabilir. Bu yüzden "ilçedeki tüm yeşil alan" olarak sunulmamalı.
- Karayolu ve cadde refüjleri de "yeşil alan" sayılıyor; insanların kullanabildiği yeşil alanı ölçmek için yalnızca Park, Koru, Kent Ormanı, Mesire Alanı vb. türler filtrelenebilir.
- Verinin hangi tarihte güncellendiği dosyada yazmıyor.
- Sentetik veri kullanılmadı.

## Doğrulama (3 kontrol)
1. Bağımsız yeniden hesap (kod/verify.py): alanlar projeksiyonsuz olarak elipsoid üzerinde (pyproj.Geod) ve ayrı WKT_GEOM sütunundan tekrar hesaplandı. 39 ilçenin hepsinde fark %0,06'nın altında; adetler birebir aynı.
2. CSV bütünlüğü: 39 ilçe, 1.371 alan; alan bazlı CSV toplamları ilçe özetiyle, tür özeti toplamı ilçe özeti toplamıyla eşleşiyor; paylar toplamı %100.
3. Grafikler doğrudan özet CSV'lerden çizildi ve görsel olarak kontrol edildi (etiket kesilmesi düzeltildi; ör. Eyüpsultan 719,0 ha, Şile 104 adet CSV ile aynı). Ayrıca en büyük alanlar adla kontrol edildi (15 Temmuz Kent Ormanı, Hacıosman Kent Ormanı vb.); büyüklükleri makul.

## Prompt Book kaydı
- **Araç:** Claude (Anthropic), Claude Opus 5.5 modeli
- **Amaç:** İBB açık verisindeki yeşil alanlardan ilçelere göre grafik üretmek
- **Prompt metni:** Kullanıcı İBB "Kentsel Açık ve Yeşil Alanlar" dosyasını yükledi ve "bu arada grafikte yapabilirsin bununla alakalı" yazdı.
- **Çıktı özeti:** GeoJSON incelendi, poligon alanları UTM 35N'de hesaplandı; 3 grafik (ilçe toplam alan, ilçe alan sayısı, türe göre alan), 3 CSV ve Python kodu üretildi.
- **Doğrulama:** Yukarıdaki 3 kontrol; ekip birkaç bilinen alanın büyüklüğünü (ör. bir parkın İBB sayfasındaki m² değeri) CSV ile karşılaştırabilir.

## Dosyalar
- grafik1_ilce_toplam_alan.png, grafik2_ilce_alan_sayisi.png, grafik3_tur_toplam_alan.png
- ilce_ozet.csv, tur_ozet.csv, yesil_alanlar_temiz.csv (alan başına: ilçe, ad, tür, m², merkez koordinatı)
- kod/: build.py (temizleme + alan hesabı), plot.py (grafikler), verify.py (bağımsız kontrol). Gerekli paketler: shapely, pyproj, pandas, matplotlib.
- Çalıştırma: `python3 build.py <geojson> <çıktı klasörü>`, ardından `plot.py <çıktı>` ve `verify.py <geojson> <çıktı>`.
