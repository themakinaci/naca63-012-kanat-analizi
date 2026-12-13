# yapisal – hangi dosya ne?

| Dosya | İçerik |
|---|---|
| `sc_kanat.py`, `loglar/sc_log.txt`, `kanat_kabuk.scdocx` | SpaceClaim kabuk geometrisi ve logu |
| `wb_yapisal.wbjn`, `mech.py`, `loglar/wb_log.txt` | Workbench + Mechanical, ilk çalıştırma: kaba 20 mm, 12 mm, 8 mm |
| `sonuc/mech_sonuc_kaba_orta.txt` (= `sonuc/mech_sonuc.txt`) | İlk çalıştırmanın sonuçları. 20 mm ve 12 mm çözüldü; 8 mm (96.896 eleman) Student eleman sınırına takıldı, satır yarım kaldı |
| `sonuc/mech_sonuc_ince.txt` | 8 mm mesh'in tek başına denenmesi: "version size limits (ELEMENTS)" hatası, çözüm yok |
| `wb_ince.wbjn`, `mech_ince.py`, `sonuc/mech_sonuc_orta_ince.txt`, `loglar/wb_log_ince.txt` | Raporlanan orta (14,5 mm) ve ince (10,5 mm) mesh'lerin çözümü |
| `gorseller/kaba_*.png` | 20 mm mesh |
| `gorseller/orta_*.png`, `gorseller/ince_*.png` | 14,5 mm ve 10,5 mm mesh'ler |
| `sc_test.py` | SpaceClaim komut satırı denemesi (sonuç üretmedi) |
