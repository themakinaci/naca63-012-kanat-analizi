# mesh_fm – hangi dosya ne?

Mesh'ler `mesh_wt.py` ile, Fluent Meshing watertight iş akışında üretildi. Her denemenin parametreleri `p_<ad>.py` dosyasında. `run_exp2.sh <ad>` scripti iki aşamalı çalışır: önce yüzey mesh'i oluşturur, sonra kanat ucunu ve firar kenarını ayırıp hacim mesh'ini kurar.

| Kullanılan mesh | Üreten deneme | Parametreler | Log | Hücre / min. OQ (çözücü) |
|---|---|---|---|---|
| orta | `e6` | `p_e6.py` (= `p_orta.py`) | `loglar/e6_tr.txt`, `loglar/e6_wt_log.txt`, `loglar/e6_diag_tr.txt` | 688.387 / 0,1084 |
| ince | `ince` | `p_ince.py` | `loglar/ince_tr.txt`, `loglar/ince_wt_log.txt`, `loglar/ince_diag_tr.txt` | 801.005 / 0,1079 |
| kaba | `kaba_g127` | `p_kaba.py` + büyüme 1,27, improve limiti 0,12 | Üretim logunun üzerine sonraki denemeler yazıldı; kalite `loglar/imp_tr.txt` ve `../cfd/loglar/kaba_tr.txt` içinde | 459.705 / 0,0970 |

Dikkat edilmesi gereken dosyalar:

- **`loglar/orta_tr.txt`, `loglar/orta_wt_log.txt`:** Kullanılan orta mesh'e ait değil. Bunlar 1.140.523 hücre çıkan ve Student sınırını aştığı için kullanılamayan erken bir denemenin logları.
- **`loglar/kaba_tr.txt`, `loglar/kaba_wt_log.txt`, `loglar/kaba_summary.txt`, güncel `p_kaba.py`:** Kaba mesh'i 0,10'un üzerine çıkarmak için yapılan son, başarısız denemeye ait (improve adımı takıldı, mesh yazılamadı).
- **`loglar/imp_tr.txt`:** Çözücüdeki `improve-quality` komutunun kaba mesh'e etkisi; minimum OQ değişmedi.

## Denemelerin özeti

| Deneme | Hücre | Min. OQ | Değişen ayar |
|---|---|---|---|
| e1 | 713.379 | 0,049 | Başlangıç: 20 katman × 1,25, uç ayrı (uç boyutu 10 mm), firar kenarında da sınır tabakası var, improve yok |
| e2 | 600.559 | 0,048 | 15 katman × 1,1 (ince sınır tabakası) |
| e3 | 700.094 | 0,049 | 20 katman × 1,3 |
| e4 | 486.620 | 0,028 | 20 × 1,25; firar kenarı ayrı duvar, sınır tabakası yalnız kanat yüzeyinde (firar kenarı ve uçta yok) |
| e5 | 528.309 | 0,063 | e4 + uçta sınır tabakası + improve (OQ limiti 0,12) |
| **e6** | **688.387** | **0,108** | e5 + uç yüzü boyutu 10 → 4 mm |
| e7 | 873.145 | 0,079 | e6 + firar kenarına da sınır tabakası (yeniden kötüleşti) |

Hücre ve OQ değerleri `loglar/<deneme>_tr.txt` ve `loglar/<deneme>_diag_tr.txt` dosyalarından alındı. Kötü hücrelerin yerleri `loglar/<deneme>_summary.txt` dosyalarında.
