# NACA 63-012 dikdörtgen kanat: CFD + yapısal analiz (Ansys Student 2026 R1)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25405086.svg)](https://doi.org/10.5281/zenodo.25405086)

Rectangular NACA 63-012 wing at Re = 5×10⁵, α = 5°: Fluent RANS (k-ω SST) with a three-mesh independence study, one-way FSI to a 2 mm aluminium shell in Mechanical, and a comparison with XFLR5. All runs are scripted; logs for every reported number are included. Documentation is in Turkish.

Bir dikdörtgen kanadın 3B akış analizi (Fluent, k-ω SST) ve bu akıştan gelen basınçla yapılan yapısal analizi (Mechanical, 2 mm alüminyum kabuk). Sonuçlar XFLR5 ile karşılaştırıldı. Mesh kurulumu, çözüm ve son işlem script/journal ile yapıldı. Her sayının kaynağı olan log ve transcript dosyaları depoda.

![Kanat yüzey basıncı](cfd/gorseller/ince_p_kanat.png)

## İş akışı

1. **Geometri** (`geometri/`): profil noktaları, DesignModeler'da kanat ve akış alanı.
2. **Mesh** (`mesh_fm/`): Fluent Meshing watertight, üç mesh (kaba, orta, ince).
3. **Akış** (`cfd/`): Fluent, k-ω SST, her mesh için çözüm ve son işlem.
4. **Yapı** (`yapisal/`): Fluent kanat basıncı Mechanical'a aktarılır, 2 mm kabuk çözülür.
5. **Karşılaştırma** (`xflr5/`, `kontrol/`): XFLR5 2B/3B ve Ansys'ten bağımsız el hesabı.

## Problem

| | |
|---|---|
| Profil | NACA 63-012, veter 1 m, firar kenarı 2 mm küt |
| Kanat | Açıklık 6 m → yarım model 3 m, kökte simetri |
| Akış | U = 7,30 m/s, Re = 5×10⁵, α = 5°, ρ = 1,225 kg/m³ |
| Akış alanı | Önde 10c, arkada 20c, üst/alt 10c, yanda 10c |
| Türbülans | k-ω SST, giriş türbülans yoğunluğu %1, viskozite oranı 10 |
| Yapı | 2 mm Aluminum Alloy kabuk, kökte ankastre, Fluent basıncı aktarıldı |

## Sonuçlar (yarım model)

| | Kaba | Orta | İnce | XFLR5 3B (VLM2) |
|---|---|---|---|---|
| Hücre sayısı | 459.705 | 688.387 | 801.005 | – |
| CL | 0,3728 | 0,3822 | 0,3824 | 0,3719 |
| CD | 0,01994 | 0,02028 | 0,02032 | 0,01475 |
| Taşıma [N] | 36,51 | 37,42 | 37,45 | – |
| Kök eğilme momenti [N·m] | 49,61 | 50,80 | 50,83 | – |
| Ortalama y⁺ (kanat yüzeyi) | 0,47 | 0,51 | 0,51 | – |

Orta ile ince mesh arasındaki fark CL için %0,07, moment için %0,06.

| Yapısal mesh | Eleman | Uç deformasyonu | Maks. eşdeğer gerilme |
|---|---|---|---|
| Kaba (20 mm) | 15.643 | 0,236 mm | 0,81 MPa |
| Orta (14,5 mm) | 29.614 | 0,234 mm | 0,84 MPa |
| İnce (10,5 mm) | 56.496 | 0,234 mm | 0,87 MPa |

Denge kontrolü: Mechanical'daki kök tepkileri, Fluent'in basınç kuvveti ve momentiyle %0,23 içinde örtüşüyor:

| | Fluent (basınç) | Mechanical (ince) |
|---|---|---|
| Fy [N] | 37,42 | 37,50 |
| Mx [N·m] | 50,74 | 50,85 |

Ansys'ten bağımsız el hesabı kontrolleri (`python kontrol/el_hesabi.py`): CL·q·S taşıması Fluent ile aynı (37,45 N); Mz/Fy ile bulunan basınç merkezi 0,248 m (XFLR5 XCP 0,241 m); ince cidarlı kiriş yaklaşımıyla uç sehimi 0,19–0,24 mm (Mechanical 0,234 mm).

Tüm tablolar, kuvvetlerin basınç/viskoz ayrımı ve açıklamalar: [sonuclar.md](sonuclar.md).

| Hız, z = 1,5 m kesiti | Kanat yüzeyinde y⁺ |
|---|---|
| ![hız](cfd/gorseller/ince_v_orta.png) | ![y+](cfd/gorseller/ince_yplus.png) |

| Toplam deformasyon | Eşdeğer gerilme |
|---|---|
| ![deformasyon](yapisal/gorseller/ince_deformasyon.png) | ![gerilme](yapisal/gorseller/ince_gerilme.png) |

## Mesh

Mesh'ler Fluent Meshing watertight iş akışıyla poly-hexcore olarak üretildi:
- Kanat çevresi polyhedral, uzak alan hexcore.
- Kanat yüzeyinde 20 sınır tabakası: ilk hücre 4,3×10⁻⁵ m, büyüme 1,25.
- Uç yüzünde 4 mm boyutlandırma.

Satırlar kaba, orta ve ince mesh. Sütunlar:
- z = 1,5 m kesitinde kanat çevresi ve iz bölgesine geçiş;
- hücum kenarında sınır tabakası katmanları;
- x = 0,3 m kesitinde kanat ucu.

| | Kanat çevresi ve iz | Hücum kenarı | Kanat ucu |
|---|---|---|---|
| Kaba | ![](cfd/gorseller/mesh_kaba_iz.png) | ![](cfd/gorseller/mesh_kaba_hucum.png) | ![](cfd/gorseller/mesh_kaba_uc.png) |
| Orta | ![](cfd/gorseller/mesh_orta_iz.png) | ![](cfd/gorseller/mesh_orta_hucum.png) | ![](cfd/gorseller/mesh_orta_uc.png) |
| İnce | ![](cfd/gorseller/mesh_ince_iz.png) | ![](cfd/gorseller/mesh_ince_hucum.png) | ![](cfd/gorseller/mesh_ince_uc.png) |

## Sınırlamalar

- **Kaba mesh kalitesi:** Minimum orthogonal quality 0,097, hedef olan 0,10'un biraz altında. Bozuk hücreler kanat ucu kenarında; yapılan denemeler [sonuclar.md](sonuclar.md)'de. Orta ve ince mesh'ler 0,108.
- **Firar kenarı:** Sivri firar kenarı mesh hatası verdiği için 2 mm küt yapıldı. Bu yüzeye sınır tabakası uygulanmadı, orada y⁺ ≈ 6.
- **Firar kenarı köşesindeki hücreler:** Birkaç hücrede hız fiziksel olmayan değerlere çıkıyor (en yüksek 629 m/s). İnce mesh'in ilk 500 iterasyonunda (varsayılan gradyan ayarı) bu değer ~1000 m/s idi; ince mesh sonuçları node-based gradyan ile 150 iterasyon devam ettirilerek alındı, ilk hali `cfd/eski/` klasöründe. Kaba ve orta mesh baştan bu ayarlarla çözüldü. Mechanical'a aktarılan kanat basıncı fiziksel aralıkta (−79,6 ile 32,5 Pa; durma noktası q = 32,64 Pa), yani bu hücreler yapısal yüke yansımadı.
- **Sürükleme farkı:** SST geçiş modellemediği için (tamamen türbülanslı sınır tabakası) CD, XFLR5'ten yüksek çıktı. XFLR5'te laminer→türbülans geçişi üst yüzeyde x/c = 0,096, alt yüzeyde 0,878'de.
- **Yapısal eleman sınırı:** Student lisansı basınç yüzey elemanlarını da saydığı için ince yapısal mesh 10,5 mm'de bırakıldı. 8 mm'lik mesh (96.896 eleman) "version size limits" hatası verdi.
- **Orta mesh yakınsaması:** Son 100 iterasyonda CL %1,7 salınıyor (ince mesh'te %0,02). Bu yüzden tablodaki değerler son 100 iterasyonun ortalaması.
- **k ve ω residual'ları:** Kaba ve orta mesh'te 10⁻¹–10⁻² düzeyinde kaldı:
  - kaba: k 2,7×10⁻¹, ω 4,0×10⁻²;
  - orta: k 2,4×10⁻¹, ω 2,9×10⁻²;
  - ince: k 3,1×10⁻², ω 1,8×10⁻³.
  
  Kuvvetler buna rağmen yakınsadı; CL ve CD geçmişi düz çizgiye oturdu (`cfd/gorseller/yakinsama_cl_cd.png`, `cfd/gorseller/yakinsama_residual.png`). Bu residual'lar, firar kenarı köşesindeki hücrelerle uyumlu bir uyarı işareti. İnce mesh 200 iterasyon daha çözülünce (650 → 850) residual'ları da aynı düzeye çıktı (k 2,8×10⁻¹, ω 3,7×10⁻²). CL ve CD'nin ortalaması %0,1 içinde kaldı, ama anlık salınım arttı (CD %1,5). Ayrıntılar [sonuclar.md](sonuclar.md)'de.
- **Maks. y⁺:** Kanat yüzeyinde maks. y⁺ kaba/orta/ince mesh'lerde 31,1 / 35,4 / 28,0. Bu değerler yerel: y⁺ konturunda 5'in üzerindeki değerler yalnız firar kenarı çizgisi boyunca görünüyor. Kanat yüzeyinin alan ortalaması 0,47–0,51.
- **XFLR5 kök momenti:** XFLR5 tarafındaki ≈ 44,4 N·m, eğilme momenti grafiğinden göz kararı okundu; sayısal veri dışa aktarılmadı. Moment karşılaştırması bu yüzden yaklaşık.
- **Kök gerilmesi:** Kökteki en yüksek gerilme, ankastre köşedeki tekillikten (singularity) dolayı mesh'e bağlı.

## Klasörler

Scriptler her adımın klasöründe durur. Çıktılar türlerine göre alt klasörlerdedir:

```
geometri/          profil noktaları (tamsayı µm), DesignModeler geometrisi
mesh_fm/           mesh_wt.py, mesh parametreleri (p_*.py), çalıştırma scriptleri
  loglar/          transcript, watertight logları, kalite özetleri
cfd/               solve.py, post.py, ozet.py, journal'lar, çalıştırma scriptleri
  gorseller/       konturlar, y⁺, mesh kesitleri, yakınsama grafikleri
  loglar/          Fluent transcript'leri ve çözüm logları
  veri/            kuvvet geçmişleri (*_report.out), kanat basıncı (*_wing_p.csv)
  eski/            ince mesh'in ilk 500 iterasyonu (varsayılan gradyan)
yapisal/           SpaceClaim, Workbench ve Mechanical scriptleri, kabuk geometrisi
  gorseller/       deformasyon, gerilme, aktarılan basınç
  loglar/          SpaceClaim ve Workbench logları
  sonuc/           Mechanical sonuç metinleri
xflr5/             XFLR5 projesi, 2B ve 3B polarlar, görseller
kontrol/           el hesabı (el_hesabi.py), yakınsama grafikleri (yakinsama.py)
otomasyon/         çalıştırmaları sıraya koyan bash scriptleri ve zaman logu
```

Hangi dosyanın hangi mesh'e ya da denemeye ait olduğu: [mesh_fm/OKU.md](mesh_fm/OKU.md), [yapisal/OKU.md](yapisal/OKU.md). Tüm tablolar ve açıklamalar: [sonuclar.md](sonuclar.md).

## Çalıştırma

Ansys Student 2026 R1, Windows, Git Bash. Lisans aynı anda tek oturuma izin verdiği için adımlar sırayla çalışır:

```bash
cd mesh_fm && ./run_exp2.sh orta        # p_orta.py ile mesh → orta.msh.h5
cd ../cfd  && ./run_cfd.sh orta 500     # çözüm + görseller + orta_wing_p.csv
python ozet.py orta                     # özet tablo
cd ../yapisal && ./run_yap.sh           # SpaceClaim → Workbench → Mechanical
```

Scriptlerdeki dosya yolları `D:\Odev\Kanat` klasörüne göre yazıldı. Scriptler çıktılarını çalıştıkları klasöre yazar; depodaki alt klasör düzeni sonradan yapıldı. `ozet.py` ve `kontrol/` scriptleri iki düzende de çalışır.

## Lisans

Kod [MIT](LICENSE), metinler, görseller, animasyonlar ve veriler [CC BY 4.0](LICENSE-CONTENT.md) lisanslıdır. Serbestçe kullanılabilir; tek koşul atıftır: *themakinaci, naca63-012-wing-cfd-fea, github.com/themakinaci/naca63-012-wing-cfd-fea*. Kapsam dışı kalanlar [LICENSE-CONTENT.md](LICENSE-CONTENT.md) içindedir.


---

**English.** Rectangular NACA 63-012 wing, Re = 5×10⁵, α = 5°: Fluent RANS (k-ω SST) with a 3-mesh independence study, one-way FSI to a 2 mm aluminium shell in Mechanical, compared with XFLR5. All runs were scripted on Ansys Student 2026 R1. Logs for every reported number are included. License: code MIT, all other content CC BY 4.0 (attribution: themakinaci, naca63-012-wing-cfd-fea).
