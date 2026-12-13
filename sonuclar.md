# Kanat ödevi – sonuçlar

Bu dosyadaki her sayı bu bilgisayarda (Ansys Student 2026 R1, 4 çekirdek) yapılan analizlerin çıktı dosyalarından alınmıştır. Kaynak dosyalar her tablonun altında yazıyor.

## 1. Model özeti

- Kanat: NACA 63-012, veter c = 1 m, yarım açıklık 3 m (kökte simetri, z = 0).
- **Firar kenarı 2 mm küt** yapıldı (yarı kalınlığa +0,001·x eklendi). Sivri firar kenarı mesh hatası verdiği için yapıldı.
- Akış: Re = 5×10⁵, U = 7,30 m/s, α = 5° (Ux = 7,275, Uy = 0,636 m/s), ρ = 1,225 kg/m³, μ = 1,7897×10⁻⁵ Pa·s.
- Model: k-ω SST, giriş türbülans yoğunluğu %1, viskozite oranı 10. Basınç-hız eşleme: Coupled.
- Gradyan: Green-Gauss Node Based. Warped-face gradient correction ve high-order term relaxation açık.
- Referans değerler: alan 3 m², uzunluk 1 m, hız 7,3 m/s.
- Kuvvet yönleri: sürükleme (0,9962; 0,0872; 0), taşıma (−0,0872; 0,9962; 0). Moment orijine göre, x ekseni etrafında (kök eğilme momenti).

## 2. Fluent mesh'leri (Fluent Meshing, watertight, poly-hexcore)

| Mesh | Hücre | Min. orthogonal quality (çözücü) | Kanat yüzey boyutu | Büyüme | Eğrilik açısı |
|---|---|---|---|---|---|
| kaba | 459.705 | 0,0970 (hedef 0,10) | 0,08 m | 1,27 | 30° |
| orta | 688.387 | 0,1084 | 0,05 m | 1,25 | 24° |
| ince | 801.005 | 0,1079 | 0,04 m | 1,20 | 20° |

Üç mesh'te ortak ayarlar:
- Sınır tabakası 20 katman, ilk hücre 4,3×10⁻⁵ m, büyüme oranı 1,25. Uygulandığı yüzeyler: kanat yüzeyi ve kanat ucu.
- Uç yüzü 4 mm boyutlandırma. En küçük boyut 4 mm.
- Orthogonal kalite limiti 0,12 ile Improve Volume Mesh.

Notlar:
- **Firar kenarı yüzüne (2 mm × 3 m) sınır tabakası uygulanmadı.** Uygulandığında o kenar boyunca OQ ≈ 0,0006 olan bozuk hücreler oluşuyordu. Kötü hücrelerin %81'i firar kenarındaydı; bu değişiklikle sorun çözüldü.
- **Kaba mesh OQ = 0,097 ile 0,10 hedefinin biraz altında kaldı.** En kötü hücreler kanat ucu kenarında. Denenenler:
  - büyüme 1,35 / 1,30 / 1,25: OQ 0,065 / 0,098 / 0,095;
  - çözücüde `improve-quality` (3 kez): değişmedi;
  - meshing'de daha güçlü improve: mesh yazılamadan takıldı.
  
  0,10'u geçen bir kaba mesh (kaba_v1) 659.697 hücreydi; ortaya (688 bin) çok yakın olduğu için mesh çalışmasında kullanılmadı.
- Fluent Meshing dosyaları: `mesh_fm/` (`mesh_wt.py`, `p_kaba.py`, `p_orta.py`, `p_ince.py`, `loglar/*_diag_tr.txt`).

## 3. Fluent sonuçları (yarım model)

| | kaba | orta | ince | XFLR5 3B (VLM2) |
|---|---|---|---|---|
| İterasyon | 600 | 500 | 650 | – |
| CL | 0,37284 | 0,38218 | 0,38243 | 0,37186 |
| CD | 0,01994 | 0,02028 | 0,02032 | 0,01475 |
| L/D | 18,70 | 18,85 | 18,82 | 25,2 |
| Taşıma [N] | 36,51 | 37,42 | 37,45 | – |
| Sürükleme [N] | 1,952 | 1,986 | 1,990 | – |
| Dikey kuvvet (0,1,0), yalnız basınç [N] | 36,49 | 37,35 | 37,42 | – |
| Kök eğilme momenti Mx [N·m] | −49,61 | −50,80 | −50,83 | ≈ 44,4 (grafikten okundu, bkz. not) |
| Ortalama y⁺ (kanat yüzeyi) | 0,47 | 0,51 | 0,51 | – |
| Ortalama y⁺ (firar kenarı yüzü) | 6,4 | 6,6 | 6,4 | – |
| Maks. y⁺ (kanat yüzeyi / uç / firar kenarı) | 31,1 / 20,1 / 14,2 | 35,4 / 21,1 / 13,3 | 28,0 / 18,4 / 14,4 | – |

- CL, CD, taşıma, sürükleme ve Mx değerleri son 100 iterasyonun ortalamasıdır. Son 100 iterasyondaki değişim:
  - kaba: CL %0,15, CD %0,38;
  - orta: CL %1,7, CD %4,3 (küçük salınım; 25 iterasyonda bir alınan değerler CL 0,3818–0,3829 arasında);
  - ince: CL %0,02, CD %0,09.
- Dikey kuvvet ve y⁺ son iterasyondaki değerlerdir.
- Yalnız basınçtan gelen dikey kuvvet `wall-forces` çıktısındaki basınç sütunundan alındı. `cfd/<mesh>_report.out` dosyasındaki `fy_n` sütunu ise basınç + viskoz **toplam** kuvvettir (ince: 37,48 N). Aradaki 0,06 N fark, viskoz sürüklemenin y bileşeni (0,0872 × 0,856 ≈ 0,07 N) ile viskoz taşımanın (−0,014 N) toplamıdır.
- Orta mesh en az oturmuş çözümdür: son 100 iterasyonda CL'de %1,7 salınım var (ince mesh'te %0,02). Bu yüzden sonuçlar tek iterasyon yerine son 100 iterasyonun ortalamasıyla verildi.
- Üç mesh'in de son çözüm ayarları aynıdır (Coupled, Green-Gauss Node Based gradyan, warped-face düzeltmesi, high-order term relaxation). Yalnızca ince mesh'in ilk 500 iterasyonu varsayılan gradyan ayarıyla çalıştırıldı, ardından bu ayarlarla 150 iterasyon devam edildi (`cfd/loglar/fix_log.txt`, `cfd/fix_test.py`).

Kuvvet ayrımı (son iterasyon):

| | kaba | orta | ince |
|---|---|---|---|
| Sürükleme – basınç [N] | 1,186 | 1,145 | 1,134 |
| Sürükleme – viskoz [N] | 0,765 | 0,838 | 0,856 |
| Taşıma – basınç [N] | 36,53 | 37,39 | 37,46 |
| Taşıma – viskoz [N] | −0,007 | −0,012 | −0,014 |

Kaynak: `cfd/<mesh>_report.out`, `cfd/<mesh>_tr.txt`, `python cfd/ozet.py <mesh>`.

### Yakınsama grafikleri
- `cfd/gorseller/yakinsama_cl_cd.png`, `cfd/gorseller/yakinsama_residual.png` (`python kontrol/yakinsama.py`, transcript dosyalarından).
- CL ve CD üç mesh'te de düz çizgiye oturdu. k ve omega residual'ları kaba ve orta mesh'te 10⁻¹–10⁻² düzeyinde düzlük yaptı (son değerler: kaba k 2,7×10⁻¹, orta 2,4×10⁻¹, ince 3,1×10⁻²; continuity 4,3×10⁻³ / 4,6×10⁻³ / 3,3×10⁻⁴). Bu, firar kenarı köşesindeki hücrelerle uyumlu bir uyarı işareti. İnce mesh 200 iterasyon daha çözülünce residual'ları da bu düzeye çıktı (aşağıda).
- Maks. y⁺ değerleri yerel: y⁺ konturunda 5'in üzerindeki değerler yalnız firar kenarı çizgisi boyunca görünüyor.

### Kütle korunumu (kayıtlı çözümler, çözüme devam edilmeden)

| Mesh | Inlet [kg/s] | Outlet [kg/s] | Net [kg/s] | Net / inlet |
|---|---|---|---|---|
| kaba | 2317,0881 | −2317,0869 | 0,0012 | %0,00005 |
| orta | 2317,0889 | −2317,0867 | 0,0022 | %0,00009 |
| ince | 2317,0876 | −2317,0886 | −0,0010 | %0,00004 |

- `inlet` değeri, dört inlet yüzünün (ön, üst, alt, yan) toplam net debisi.
- Kontrol: 20 m × 13 m × 7,275 m/s × 1,225 kg/m³ = 2317,1 kg/s.

Kaynak: `cfd/kt_<mesh>_tr.txt` (`/report/fluxes/mass-flow`).

### Kanat yüzeylerinde statik basınç (ince mesh)

| Yüzey | Hücre/yüz değeri min [Pa] | max [Pa] | Düğüm değeri min [Pa] | max [Pa] |
|---|---|---|---|---|
| wing | −54,79 | 33,04 | −54,30 | 32,55 |
| te | −6,01 | 3,24 | −5,91 | 3,50 |
| tip | −92,35 | −1,57 | −79,59 | −1,78 |

- Hücre/yüz değerleri `facet-min/max`, düğüm değerleri `vertex-min/max` ile alındı.
- En düşük basınç uç yüzünde.
- Yüz değerindeki 33,04 Pa'lık maksimum, serbest akış toplam basıncının (½ρU² = 32,66 Pa, |U| = 7,303 m/s) %1 üzerinde. Bu fark, duvar yüzü değerinin hücreden dışa doğru tahmin edilmesinden (ekstrapolasyon) kaynaklanıyor; düğüm değeri 32,55 Pa.
- **p_kanat konturu:** `post.py` bu konturu Fluent'in varsayılan ayarıyla, yani global range açık olarak oluşturmuştu. Bu yüzden ilk `ince_p_kanat.png`'nin renk skalası bütün akış alanına göreydi (−90,2 ile 34,8 Pa). Global range kapatılıp görüntü aynı görünümle yeniden kaydedildi; yeni skala kanat yüzeylerinin düğüm değerlerine göre (−79,6 ile 32,5 Pa). Eski görüntü: `cfd/eski/ince_p_kanat_global_range.png`.

Kaynak: `cfd/loglar/kt_ince_tr.txt`, `cfd/loglar/kt_p_log.txt`.

### İnce mesh: 650 → 850 iterasyon devam

Ayarlar değiştirilmeden, aynı case'ten 200 iterasyon daha çözüldü. Sonuç ayrı dosyalara yazıldı; raporlanan 650. iterasyon sonuçları değişmedi.

| | 650. iterasyon | 850. iterasyon | Değişim |
|---|---|---|---|
| CL | 0,38244 | 0,38235 | −%0,025 |
| CD | 0,020318 | 0,020300 | −%0,091 |
| Mx [N·m] | −50,827 | −50,782 | −%0,088 |
| Residual: continuity | 3,3×10⁻⁴ | 6,8×10⁻³ | |
| Residual: k | 3,1×10⁻² | 2,8×10⁻¹ | |
| Residual: ω | 1,8×10⁻³ | 3,7×10⁻² | |

- **Ortalama kuvvetler değişmedi.** 751–850 aralığının ortalamasında CL 0,38236 (−%0,02), CD 0,020335 (+%0,08).
- **Anlık salınım arttı.** Bu aralıkta CL %0,57, CD %1,46 genişliğinde salındı. CD tek tek iterasyonlarda 0,02008'e kadar indi (650'deki değerden %1,2 düşük). 20 iterasyonda bir alınan değerlerde CL 0,38231–0,38251, CD 0,020300–0,020363 arasında.
- **Residual'lar durulmadı, yükseldi.** k, ω ve continuity 650. iterasyondaki düşük değerlerden kaba/orta mesh'teki 10⁻¹–10⁻² düzeyine döndü.
- **Yorum:** İnce mesh'in 650. iterasyondaki düşük residual'ları kalıcı değil. Üç mesh'te de k-ω residual'larının yüksek kalması, firar kenarı köşesindeki hücrelerle ilgili uyarıyı güçlendiriyor. Kuvvetlerin ortalaması ise %0,1 içinde sabit; bu yüzden raporlanan CL, CD ve Mx değerleri değiştirilmedi. Tek bir iterasyonun anlık değeri yerine ortalama kullanmak gerekiyor.

Kaynak: `cfd/veri/ince_devam_report.out`, `cfd/loglar/devam_tr.txt`, `cfd/devam.py`.

### XFLR5'e göre beklenen taşıma
- q = ½·1,225·7,3² = 32,64 Pa; L_tam = 0,37186·32,64·6 = 72,83 N; yarım model 36,41 N.
- Fluent dikey kuvveti (yalnız basınç) 37,42 N (+%2,8), Mechanical Fy tepkisi 37,50 N (+%3,0).

### Mesh bağımsızlığı
- Orta → ince: CL farkı %0,07, CD farkı %0,2, Mx farkı %0,06. Sonuç orta mesh'ten sonra mesh'e bağlı değil.
- Kaba → ince: CL farkı %2,5, Mx farkı %2,4.

### XFLR5 ile karşılaştırma
- **CL:** CFD 0,382, XFLR5 VLM2 0,372 (%2,8 fark).
- **CD:** CFD 0,0203, XFLR5 0,01475 (CDi 0,00726 + CDv 0,00749).
  - XFLR5'in viskoz sürüklemesi 2B XFOIL polarından geliyor. Bu polarda laminer→türbülans geçişi var: üst yüzeyde x/c = 0,096, alt yüzeyde 0,878.
  - k-ω SST ise sınır tabakasını baştan itibaren türbülanslı kabul eder (geçiş modeli yok), bu da daha fazla sürtünme demek.
  - Küt firar kenarının taban sürüklemesi de CFD'de var, XFLR5'te yok.
  - Bu yüzden CFD'nin CD değerinin daha yüksek çıkması beklenen bir durum.
- **Mx:** Taşımanın açıklık yönündeki etki noktası Mx / Fy = 50,83 / 37,42 = 1,36 m (yarım açıklığın %45'i).
  - XFLR5 tarafındaki ≈ 44,4 N·m değeri, eğilme momenti grafiğinden göz kararı okundu; XFLR5'ten sayısal açıklık dağılımı dışa aktarılmadı. Bu yüzden bu karşılaştırma yalnız yaklaşık kabul edilmelidir.
  - Kontrol için: eliptik taşıma dağılımında etki noktası yarım açıklığın 4/(3π) = %42'si, düzgün yayılı yükte %50'sidir. Dikdörtgen kanadın dağılımı bu ikisinin arasındadır; CFD'nin bulduğu %45 bu aralıkta.

### Bilinen sınırlamalar
- Küt firar kenarının köşesinde, birkaç hücrede hız fiziksel olmayan değerlere çıkıyor: ince mesh'te en yüksek hız 629 m/s, en yüksek türbülans viskozite oranı 113. Değerler dosyalardan alındı.
  - İlk 500 iterasyonda, standart gradyan ayarlarıyla bu değer ~1000 m/s idi.
  - Node-based gradyan ve warped-face düzeltmesiyle 150 iterasyon devam edildi. CL 0,3842 → 0,3824 oldu (−%0,5) ve salınım kayboldu.
  - Bu tek tek hücrelerde kalan bir mesh etkisidir. Kuvvetlerin mesh'ler arası tutarlılığı, toplam kuvvete etkisinin küçük olduğunu gösteriyor.
- Firar kenarı yüzünde sınır tabakası olmadığı için y⁺ ≈ 6 (alan payı %0,1).

### Görseller (`cfd/`)
- `<mesh>_p_kanat*.png`: kanat yüzey basıncı (izometrik, üst, alt).
- `<mesh>_p_orta.png`: z = 1,5 m kesitinde basınç.
- `<mesh>_v_orta.png`: z = 1,5 m kesitinde hız büyüklüğü (0–12 m/s).
- `<mesh>_yplus.png`: kanat yüzeyinde y⁺.

## 4. Yapısal analiz (Static Structural)

### Kurulum (hepsi scriptle)
- **Geometri:** SpaceClaim scripti (`yapisal/sc_kanat.py`). Aynı profil dosyasından katı kanat çıkarıldı (hacim 0,22967 m³); kök yüzü hariç 4 yüz kopyalanarak açık kabuk oluşturuldu (alan 6,1796 m²; CFD kanat alanı 6,1798 m²). Dosya: `kanat_kabuk.scdocx`.
- **Workbench** (`yapisal/wb_yapisal.wbjn`, `RunWB2 -B`): External Data (Fluent `cfd/veri/ince_wing_p.csv`, 63.255 düğüm, basınç Pa) → Static Structural Setup. Proje: `kanat_yapisal.wbpj`.
- **Mechanical scripti** (`yapisal/mech.py`):
  - kabuk kalınlığı 2 mm, Aluminum Alloy (Ansys General Materials);
  - kök kenarlarında (z = 0, 3 kenar) Fixed Support;
  - tüm yüzlere Imported Pressure;
  - yerçekimi ve iç basınç yok;
  - doğrusal eleman (Element Order = Linear).
- Moment tepkisi global orijine göre alındı (Fluent ile aynı).

### Mesh'ler ve sonuçlar

| Mesh | Eleman boyutu | Düğüm | Eleman | Maks. toplam deformasyon [mm] | Maks. eşdeğer gerilme [MPa] |
|---|---|---|---|---|---|
| kaba | 20 mm | 15.690 | 15.643 | 0,2357 | 0,812 |
| orta | 14,5 mm | 29.679 | 29.614 | 0,2344 | 0,841 |
| ince | 10,5 mm | 56.586 | 56.496 | 0,2340 | 0,866 |

- **Deformasyon:** En büyük değer kanat ucunda. Orta → ince değişim %0,15, yani mesh'e bağlı değil.
- **Gerilme:** En yüksek gerilme kökte, sabit mesnetin firar kenarı tarafındaki köşesinde. Mesh inceldikçe yavaşça artıyor (0,81 → 0,84 → 0,87 MPa). Bu, sabit mesnet köşesindeki **gerilme tekilliğinin** (singularity) tipik belirtisi: köşedeki değer mesh'e bağlı, kökten uzaktaki gerilme dağılımı değil.
- Gerilme seviyesi (< 1 MPa) alüminyum için çok düşük. 7,3 m/s'de 37 N'luk yük, 2 mm'lik alüminyum kabuk için küçük bir yük.

**Student sınırı notu:** İlk denemede ince mesh 8 mm (97.014 düğüm, 96.896 eleman) idi. Çözücü "The version size limits (ELEMENTS) have been exceeded" hatasıyla durdu. Sayılan eleman sayısına, basıncı taşıyan yüzey elemanları da ekleniyor (yaklaşık 2 katı). Bu yüzden ince mesh 10,5 mm'ye çekildi.

Aynı ilk denemede 12 mm'lik bir mesh de çözüldü (43.377 düğüm): deformasyon 0,2341 mm, gerilme 0,856 MPa, Fy 37,507 N, Mx 50,857 N·m (`yapisal/sonuc/mech_sonuc_kaba_orta.txt`).

### Denge kontrolü (Mechanical tepki ↔ Fluent yalnız basınç kuvveti, ince CFD mesh'i)

| | Fluent (basınç) | kaba | orta | ince | ince fark |
|---|---|---|---|---|---|
| Fx [N] | −2,137 | 2,338 | 2,211 | 2,153 | %0,7 |
| Fy [N] | 37,419 | −37,749 | −37,558 | −37,504 | %0,23 |
| Fz [N] | 0,535 | −0,534 | −0,533 | −0,532 | %0,6 |
| Mx [N·m] | −50,743 | 51,198 | 50,925 | 50,854 | %0,22 |

- Tepki kuvvetleri yükle ters işaretlidir. Büyüklükler %1'in altında örtüşüyor; mesh inceldikçe fark azalıyor (Fy farkı: %0,88 → %0,37 → %0,23).
- Kalan küçük fark, CFD yüzey mesh'inden yapısal mesh'e basınç aktarımından (interpolasyon) kaynaklanıyor.
- Fluent'in toplam Mx değeri (basınç + viskoz) −50,827 N·m.

Kaynak: `yapisal/sonuc/mech_sonuc_kaba_orta.txt` (kaba), `yapisal/sonuc/mech_sonuc_orta_ince.txt` (orta, ince). Görseller: `yapisal/gorseller/<mesh>_deformasyon.png`, `_gerilme.png`, `_basinc.png`.

## 5. Bağımsız el hesabı kontrolleri

Sonuçların mertebesini Ansys'ten bağımsız kontrol etmek için: `python kontrol/el_hesabi.py`.

| Kontrol | El hesabı | Ansys |
|---|---|---|
| Taşıma = CL·q·S (q = 32,64 Pa, S = 3 m²) | 37,45 N | 37,45 N (Fluent, ince) |
| Kanat yüzey basıncı aralığı | Durma noktasında en fazla q = 32,64 Pa olmalı | 32,5 Pa (Cp 1,00) ile −79,6 Pa (Cp −2,44) arası, 63.255 düğüm |
| Kordo yönünde basınç merkezi x_cp = Mz / Fy | 9,304 / 37,504 = 0,248 m | XFLR5 3B XCP 0,241 m |
| Açıklık yönünde etki noktası z_cp = Mx / Fy | 50,854 / 37,504 = 1,356 m (%45,2) | Eliptik %42 ile düzgün yayılı %50 arasında |
| Uç sehimi, ince cidarlı kiriş (I = 7,31×10⁻⁶ m⁴, E = 71 GPa) | 0,19 mm (eliptik yük) – 0,24 mm (düzgün yük) | 0,234 mm |
| Kökte eğilme gerilmesi, M·y/I | 0,42 MPa | 0,87 MPa (tekil kök köşesinde) |

- Basınç aralığı fiziksel: firar kenarı köşesindeki birkaç hücrede görülen yüksek hızlar, Mechanical'a aktarılan kanat basıncına yansımamış.
- Kiriş yaklaşımı kabuğun kesmesini ve burulmasını ihmal eder. Mechanical'ın sehimi bu iki sınır arasında ve üst sınıra yakın.
- Kök gerilmesinin Mechanical'da kiriş değerinin ~2 katı çıkması, ankastre köşedeki gerilme yığılmasıyla (tekillik) uyumlu. Kökten uzaktaki gerilmeler kiriş mertebesinde.

## 6. Özet

| Büyüklük | Değer (ince mesh) |
|---|---|
| CL / CD | 0,3824 / 0,02032 |
| Yarım kanat taşıması | 37,45 N |
| Kök eğilme momenti | 50,83 N·m |
| Uç deformasyonu (2 mm Al kabuk) | 0,234 mm |
| Maks. eşdeğer gerilme (kök köşesi) | 0,87 MPa |
| Denge hatası (Fy / Mx) | %0,23 / %0,22 |
