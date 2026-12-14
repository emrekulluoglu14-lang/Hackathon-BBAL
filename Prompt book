Prompt Book
Doğanın İzinde BBAL

1. Önemli Prompt’umuz:
Her prompt sonrası bu kuralları uygula ve/veya kurallara uyduğundan emin ol:
1) Kodun çalıştığından ve prompt ile uyumlu olduğundan emin ol
2) her hangi bir sentetik veri gerekmedikçe üretme(doğruluğundan emin olamadığın bilgilerde dahil), eğer üretirsende sentetik veri olarak işaretle ve belirt.
3) kodu yazdıktan sonra en az 3 kere kontrol et ve eğer hata bulursan düzelt tekrar kontrol et, en son tam çalışan kod/sistem'i oluşturduğunda ve DOĞRULUĞUNDA EMİN OLDUĞUNDA bana yolla
4) Yarışma klavuzuna kesinlikle uygun davran, uymayan içerik bizim ceza almamıza veya diskalifiye edilmemize sebep olabilir sırasıyla tüm kurallara uyup uymadığını yeniden kontrol et uymuyosan sorunu gider, giderdikten sonra tekrar kontrol et, gideremiyosan uyarı mesajıyla belirt bana.
Ek(Yarışma Şartnamesi)

Kullanma amacımız:
Yapay zeka’nın istenmeyen sonuçları vermesini olabildiğince engellemek ve/veya azaltmak.
Cevabı:
Tamam, bu 5 kuralı proje talimatlarına ekledim. Bundan sonraki tüm işlerde uygulanacaklar.

2. Önemli prompt’umuz: 
görsel: (Github’a yüklü(Görsel 1))üstteki veri seti sayfalarını kullanarak bu projeyi nasıl gerçekleştriebilirim 

Kullanma amacımız:
Konuyla alakalı veri seti bulmak
Cevabı:
Bu listeden projeye en çok yarayacaklar şunlar:
Ana veri kaynakları
• İBB Açık Veri (data.ibb.gov.tr): Projenin temeli bu olur. Portalda "hava kalitesi" diye aratıp istasyon ölçümlerini (PM10, PM2.5, NO₂) ve istasyon konumlarını CSV olarak indirin. Yeşil alan veya park verisi varsa onu da alın. İstasyonları SVG'deki ilçelerle eşleştirirsiniz.
• MGM (mgm.gov.tr): İstanbul istasyonlarının sıcaklık istatistikleri buradan alınır. Örneğin Kumköy, Florya ve Göztepe gibi kıyı, kırsal ve merkez istasyonları karşılaştırarak ısı adası farkını bulursunuz. İndirilebilir ham veri sınırlı olabilir, o zaman tabloları elle CSV'ye geçirin ve kaynağını yazın.
• TÜİK (data.tuik.gov.tr): İlçe nüfusu. Bunu "kaç kişi etkileniyor" hesabında kullanırsınız.
• UNFCCC: Sunumdaki COP31 bağlamı ve atıflar için.
Kaggle hesap istediği için ona gerek yok. Hugging Face, EPİAŞ ve FAOSTAT bu konuyla pek ilgili değil.
300 dakikalık plan
• Faz 1 (60 dk): Görev Kartına göre hedef kullanıcıyı netleştirin. Verileri indirip tek bir ilce_veri.csv dosyasında toplayın (ilçe, sıcaklık, PM2.5, nüfus).
• Faz 2 (180 dk):
Veriyi temizleyin: eksik değerleri ve birimleri düzeltin.
Grafikleri çizin: (1) merkez ve kırsal sıcaklık farkı, (2) ilçe bazında PM2.5 sıralaması.
Risk skorunu kurun: ısı puanı + kirlilik puanı. PM2.5 eşiği WHO kılavuzundan alınır.
Tek ekranlı prototipi yapın: Python + Streamlit ya da HTML/JS ile. SVG'deki ilçeler skora göre boyanır, tıklanınca öneri paneli açılır.
• Faz 3 (60 dk): Sunum, Prompt Book (en az 5 prompt), YZ Kullanım Beyanı ve Veri Kaynakları Listesi.
⚠️ Bir de şu var: Her ilçede istasyon yok. Bu boşluğu en yakın istasyonun verisiyle doldurursanız, bunun tahmin olduğunu sunumda açıkça yazmanız gerekiyor. Kodu Görev Kartı açıklandıktan sonra birlikte yazarız.

3. Önemli Prompt'umuz:
sana üç tane fikir atacağım:
Ağaçlandırma ve Yeşil Alan Önceliklendirme Platformu (Belediye & Planlama Odaklı)
Ne Yapar? Yüzey sıcaklığı yüksek ama yeşil örtüsü düşük "sıcak noktaları" tespit ederek yeni
ağaçlandırma, cep bahçesi veya yeşil çatı projelerinin en yüksek soğutma etkisini nerede vereceğini 
belirler.
Özellikleri: Farklı senaryoların (örneğin belirli caddelere
ağaç dikimi veya açık renk çatı kaplaması) tahmini sıcaklık düşüşünü simüle eder; vatandaşların da
"bu sokakta gölge eksik" şeklinde konum bazlı talep girebilmesini sağlar. İklimKalkan: Telefon konumuna 
göre sıcaklık, yağış, rüzgar ve hava kirliliğini tek bir 0–100 risk skorunda birleştiriyor. 
Eşikler her ilçenin kendi geçmişine göre, ağırlıklar da profile göre (yaşlı, astımlı, çocuk, açık havada
çalışan) değişiyor.
üçüncü de bizim svg harita ısı adası ve hava krililiği fikri. bu üç fikri birleştirecek bir proje nasıl yapabiliriz

amaç: 3 fikrin birleştirilerek ortaya homojen bir proje oluşturma isteği
cevap:
Üçünü tek ekranda "İstanbul İklim Kalkanı" adıyla birleştirebilirsiniz. Ortak omurga SVG harita olur, üstüne iki mod eklenir:

1) Harita katmanı (ortak temel): İlçeler 0–100 risk skoruna göre boyanır. Skor = sıcaklık puanı + PM2.5/NO₂ puanı. Veri İBB, MGM ve Open-Meteo'dan gelir.

2) Vatandaş modu (İklimKalkan): Kullanıcı konum vermez, ilçesini haritadan seçer. Ardından genel bir profil seçer: çocuk, 65 yaş üstü, açık havada çalışan ya da hassas grup. 
Profile göre ağırlıklar değişir ve "bugün öğle saatinde dışarı çıkma" gibi öneriler gösterilir. Sağlık bilgisi sorulmadığı için 8.2ç'ye uyar.

3) Belediye modu (Yeşil Alan Önceliklendirme): Önceliklendirme şöyle yapılır: öncelik = risk skoru × nüfus (TÜİK) ÷ kişi başı yeşil alan (İBB).
Böylece en çok fayda sağlanacak ilk 5 ilçe sıralanır. "Ağaçlandırma ile tahmini serinleme" gösterilecekse katsayı kaynaklı bir çalışmadan alınmalı ve "tahmini" 
diye etiketlenmeli. Vatandaş "gölge eksik" talepleri yalnızca kurgusal örnek olarak gösterilmeli.

Minimum Başarı Çıktısı karşılığı:
• Grafikler: (1) ilçe risk sıralaması, (2) seçilen ilçenin sıcaklık/PM2.5 zaman serisi.
• Kural mantığı: risk skoru ve öncelik formülü.
• Tek ekranlı prototip: harita ve mod geçişi.

⚠️ Süreye dikkat: Üç fikir birden 5 saati zorlayabilir. Önerim şu: önce harita ve risk skorunu bitirin
(240. dakikaya kadar MVP hazır olsun), vatandaş ve belediye modlarını sonra ekleyin. Uydu yüzey sıcaklığını kapsam dışı bırakın.
Görev Kartı hedef kullanıcıyı belirleyince hangi moda ağırlık verileceğine o zaman karar verirsiniz.

4. Önemli Prompt'umuz:
tamam. ısı adası, hava kirliliği ve betonlaşma verileri bulunan veri setleri var mı? vaarsa bu veri setlerini kullanarak python, 
pip, matplotlip, jupyter, streamlib, pandas gibi yazılım kullanarak nasıl bir svg haritalaştırması yapabilirim?

Amaç:
Svg haritasının yazılımlarla nasıl yapılabilceğini öğrenmek
Cevabı:
Evet, üçü için de açık kaynak var. Yalnız hiçbiri hazır "ilçe tablosu" halinde gelmiyor, ilçe bazına sizin indirgemeniz gerekiyor.

Veri setleri
• Hava kirliliği: İBB Açık Veri'de "hava" etiketli setler var: istasyon bilgileri ve ölçüm servisi. Bakanlığın Ulusal Hava Kalite İzleme Ağı da istasyon bazında PM10, PM2.5 ve NO₂ veriyor.
• Isı adası: Hazır bir "ısı adası" veri seti yok. Farkı kendiniz hesaplıyorsunuz: merkez istasyonun sıcaklığı eksi kırsal istasyonun sıcaklığı. Veri MGM'den ya da anahtarsız Open-Meteo'dan alınabilir.
• Betonlaşma: Copernicus'un Imperviousness Density katmanı Türkiye'yi de kapsıyor. 
Ancak raster formatında ve indirmek için hesap gerekebiliyor, 5 saatte işlemesi de zor. Daha pratik bir yol var: İBB'deki park ve yeşil alan verisinden kişi başı 
yeşil alanı hesaplayıp betonlaşmanın tersi olarak kullanmak. Bu bir yaklaşım, sunumda öyle belirtilmeli.

SVG haritalaştırma akışı

Jupyter + pandas: CSV'leri okuyun, temizleyin ve ilce, sicaklik_farki, pm25, yesil_alan_kisi tablosunu oluşturun. Her değişkeni 0–100 arasına ölçekleyip ağırlıklı risk skorunu hesaplayın.
matplotlib: En az 2 grafik çizin: ilçe risk sıralaması ve zaman serisi.
SVG boyama: SVG'deki her ilçe <path> öğesinin bir id'si ilçe adı olmalı. Python'un xml.etree.ElementTree modülüyle her path'in fill rengini skora göre değiştirin (yeşilden kırmızıya).
Streamlit: Boyanmış SVG'yi st.components.v1.html ile gösterin. Yanına ilçe seçimi, mod seçimi (vatandaş/belediye) ve grafikleri koyun.

En kritik nokta şu: SVG'deki ilçe id'leri ile CSV'deki ilçe adları birebir eşleşmeli. Türkçe karakter farkları (ör. "Şişli" ve "Sisli") en sık hata kaynağı.

Görev Kartı açıklandıysa söyle, çalışan kodu kurup 3 kez test ettikten sonra sana teslim edeyim.

5. Önemli Prompt'umuz:
veri setlerini sadece istanbul ve ilçelerine bağlı olacak şekilde verebilir misin

Amaç:
Veri kaynaklarını İstanbul ile sınırlamak.
Cevabı:
Bu ortamdan İBB portalına doğrudan erişemedim. O yüzden tek tek dosya linki veremiyorum, ama yalnızca İstanbul ve ilçelerini kapsayan kaynakları şöyle bulabilirsin:

• Hava kalitesi (İstanbul istasyonları): İBB "hava" etiketli setler. İstasyon bilgileri setinde ilçe ya da koordinat bilgisi bulunuyor.
• Park ve yeşil alan (ilçe bazlı): İBB'de "park" araması ve Çevre grubu. İlçe sütunu olan seti seç. Bu setle ilçe bazlı analiz yapılmış örnek bir çalışma da var, hangi setin 
kullanılabileceğini görmek için bakabilirsin. Kodu ise kopyalamayın.
• İlçe nüfusu: data.tuik.gov.tr adresinde "Adrese Dayalı Nüfus Kayıt Sistemi" sonuçlarını aç. İl olarak İstanbul, düzey olarak ilçe seç ve CSV ya da Excel olarak indir.
• Sıcaklık ve ısı adası (39 ilçe): Bunu indirmene gerek yok. Kod, her ilçenin merkez koordinatıyla Open-Meteo'dan veriyi otomatik çekecek.

Haritada ilçe sınırları gerekirse İBB'nin GeoJSON setleri var, ama senin SVG'n zaten bu işi görüyor. İndirdikten sonra bak.py çıktısını buraya at.

6. Önemli Prompt'umuz:
bazı ilçeler için yok veri. onlara ne yapabiliriz?

Amaç:
Veri olmayan ilçelere sisteme yansıtabileceğimiz sayısal değer bulma yöntemi araştırması
Cevabı:
Bunun için üç yol var. Önerim 1. yol:

Model verisiyle doldurmak (önerilen): hava_indir.py 39 ilçenin tamamı için Open-Meteo/CAMS tahminini çekiyor. 
İstasyonu olan ilçelerde gerçek ölçümü kullanırız, olmayanlarda model verisini. Haritada bu ilçeler taralı ya da "tahmini" etiketli görünür. 
Ölçüm olan ilçelerde modeli ölçümle karşılaştırıp ne kadar tuttuğunu da gösterebiliriz, bu jüri için güçlü bir nokta olur.
En yakın istasyonu kullanmak: Basit bir yöntem ama uzak ilçelerde yanıltıcı olabilir. Bu da "tahmini" diye etiketlenmeli.
Gri bırakmak: Bu ilçeler "veri yok" olarak gösterilir. En dürüst yol bu, ancak harita eksik görünür.

Hangi yolu seçersek seçelim, kural gereği gerçek ölçüm ile tahmin haritada ve sunumda net şekilde ayrılmalı.
1. yol için python hava_indir.py komutunu çalıştırman yeterli.

7. Önemli Prompt'umuz:
14 adet(Veri kaynakları) dosya ve metin: bunlar veri dosyarı

Amaç:
Veri kaynaklarını sisteme tanıtmak.
Cevabı:
Veri dosyaları geldi. Şimdi bunları birleştirip ilçe haritası uygulamasını kuruyorum.

8. Önemli Prompt'umuz:
koda şöyle bişey ekle. olmayan şehirleri de
ekle ama onlarda tahmini skorlar olsun ve istasyon kurulması gerektiğini belirtsin

Amaç:
Veri kaynağı bulunamayan şehirleride kullanıma sokabilmek
Cevabı:
Ekleniyor. İstasyonu olmayan tüm ilçeler, haritada çizili olmayan 9 ilçe de dahil, uygulamada tahmini skorla görünecek. Her birinde "istasyon kurulması önerilir" uyarısı olacak. 
Haritada şekli olmayan ilçeleri ilçe seçiminde, sıralama grafiğinde ve ayrı bir öneri listesinde göstereceğim.
İstediğin özellik eklendi. İstasyonu olmayan her ilçe artık "TAHMİNİ" uyarısıyla ve "istasyon kurulması önerilir" notuyla görünüyor. 
Belediye modunda da istasyon önerilen 26 ilçenin skora göre sıralandığı bir liste var. Haritada şekli olmayan 9 ilçe, haritanın altında renkli kutucuklar olarak gösteriliyor.
Kullanmak için güncel app.py dosyasını eskisinin yerine koy. Sonra python veri_hazirla.py ve streamlit run app.py komutlarını çalıştır.
Ek: app.py 1

9. Önemli Prompt'umuz:
tamam şimdilik sadece sıcaklık ve have kirliliği olan uygulamayı çalıştırıp test edeceğim.
ne yapmalıyım?

Amaç:
sıcaklık ve hava kirliliği verilerini test etmek ve hataları bulmak
Cevabı:
VS Code terminalinde, .venv aktifken iklim_kalkani klasöründe sırasıyla şunları yap:
1. Son gönderdiğim app.py, veri_hazirla.py ve sicaklik_indir.py dosyalarını klasörün ana dizinine koy. 
SVG'nin assets/istanbul.svg adıyla durduğundan emin ol.
2. pip install openpyxl requests komutunu çalıştır.
3. python hava_indir.py komutunu çalıştır. Daha önce çalıştırdıysan bu adımı atlayabilirsin.
4. python sicaklik_indir.py komutunu çalıştır.
5. python veri_hazirla.py komutunu çalıştır.
6. streamlit run app.py komutunu çalıştır. Tarayıcıda uygulama kendiliğinden açılacak.
Nüfus ve yeşil alan dosyaları olmadığı için bu bileşenler atlanacak, bu normal.
Herhangi bir adımda hata çıkarsa hata mesajının tamamını buraya yapıştır.

10. Önemli Prompt'umuz:
bana bir grafik yapabilir misin peki yazılımı yazman bitince

Amaç: 
Hem Grafik verisi almak hemde yazılımın kalanını almak
Cevabı:
Olur. Uygulamadaki değişiklik bitince indirdiğin gerçek istasyon ölçümleriyle sunuma koyabileceğin bir grafik de hazırlayacağım. 
Grafikte ilçe bazında PM2.5 ortalamaları ve WHO sınırı, varsa sınırın aşıldığı gün sayısı yer alacak.
İkisi de hazır.
Uygulama: En üstte toplam iklim risk skoru var. Altında "Hava kirliliği" ve "Sıcaklık" ayrı bölümler halinde duruyor. 
Kenar çubuğundan haritayı toplam skora, sadece havaya ya da sadece sıcaklığa göre boyatabilirsin. 
Sıcaklık bölümü, python sicaklik_indir.py komutunu çalıştırdıktan sonra dolacak.
Grafik: Gerçek istasyon ölçümleriyle 13 ilçede WHO sınırının kaç günde aşıldığını gösteriyor.
NO₂ sınırı Bahçelievler'de 89 günün 89'unda aşılmış, Şile'de hiç aşılmamış.
Ek: Grafik 6, app.py 2

11. Önemli Prompt'umuz:
kişi başına düşen yeşil alanı nasıl yapalım

Amaç: 
Uygulamaya yeni işlevler katmak
Cevabı:
Kod hazır. Eksik olan tek şey, ilçe bazında toplam yeşil alanı veren bir dosya. 
Nüfus zaten elimizde, bölmeyi uygulama kendisi yapacak: kişi başı yeşil alan = yeşil alan (m²) ÷ nüfus.
Yapman gerekenler:
İBB Açık Veri sitesinde "park", "yeşil alan" ya da "aktif yeşil alan" diye ara. İçinde ilçe ve alan (m²) sütunları olan bir veri seti bul.
Bu dosyayı xlsx ya da csv olarak indir ve hiç değiştirmeden buraya at.
Ben onu data/yesil_alan_ilce.csv formatına (ilce,yesil_alan_m2) çevirip sana geri gönderirim.
Bunu da nüfusta yaptığımız gibi sen dosyayı koyduktan sonra çalıştıracağın tek bir komutla bitireceğiz.
İçinde ilçe başına tek tek park listesi olan bir dosya bulursan da sorun yok, onu ilçe bazında toplarız.
Uygun bir dosya bulamazsan söyle, yeşil alanı atlarız. Uygulama onsuz da çalışıyor.

12. Önemli Prompt'umuz:
İklime dirençli bir şehir için geliştireceğimiz uygulamanın amacı, hedef kitlesi, ve üç kullanıcı hikayesi ektedir.
İstanbul şehri için yapacağımız bu uygulama için amacını ve hizmetini yansıtan, vektörel formatta şık bir logo oluşturabilir misin?

Amaç: 
Logoyu oluşturmak
Cevabı:
Bu tasarımda:
- Yeşil çatılar: Binaların çatılarını da sürdürülebilir şehir alanlarına dönüştürme.
- Ağaçlandırma: Yeşil alanların ve doğal gölgeliklerin artırılması.
- Gölge yolu: Yayalar için daha serin ve konforlu güzergâhlar oluşturulması.
- Konum işareti: İklim verileriyle sorunlu bölgelerin tespit edilmesi.
- Kalkan: İstanbul'u iklim değişikliğinin etkilerine karşı daha dirençli hâle getirme.
Bence bu seçenek ilk logoya göre uygulamanızın işlevini daha iyi anlatıyor. 
Özellikle yeşil çatı ve gölge yolu gibi somut çözüm önerilerinin görünür olması, logoyu yalnızca çevre temalı değil, 
aynı zamanda çözüm odaklı bir teknoloji uygulamasının kimliğine yaklaştırıyor.
Ek: Logo


