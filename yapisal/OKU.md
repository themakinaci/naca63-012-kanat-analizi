# yapisal – hangi dosya ne?

| Dosya | İçerik |
|---|---|
| `sc_kanat.py`, `sc_log.txt`, `kanat_kabuk.scdocx` | SpaceClaim kabuk geometrisi ve logu |
| `wb_yapisal.wbjn`, `mech.py`, `wb_log.txt` | Workbench + Mechanical, ilk çalıştırma: kaba 20 mm, 12 mm, 8 mm |
| `mech_sonuc_kaba_orta.txt` (= `mech_sonuc.txt`) | İlk çalıştırmanın sonuçları. 20 mm ve 12 mm çözüldü; 8 mm (96.896 eleman) Student eleman sınırına takıldı, satır yarım kaldı |
| `mech_sonuc_ince.txt` | 8 mm mesh'in tek başına denenmesi: "version size limits (ELEMENTS)" hatası, çözüm yok |
| `wb_ince.wbjn`, `mech_ince.py`, `mech_sonuc_orta_ince.txt`, `wb_log_ince.txt` | Raporlanan orta (14,5 mm) ve ince (10,5 mm) mesh'lerin çözümü |
| `kaba_*.png` | 20 mm mesh |
| `orta_*.png`, `ince_*.png` | 14,5 mm ve 10,5 mm mesh'ler |
| `sc_test.py` | SpaceClaim komut satırı denemesi (sonuç üretmedi) |
