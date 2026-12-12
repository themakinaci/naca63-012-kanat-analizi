#!/bin/bash
# Yapisal zincir: SpaceClaim kabuk geometrisi -> Workbench (External Data + Static Structural + Mechanical script)
cd /d/Odev/Kanat/yapisal
LOG=/d/Odev/Kanat/zincir_log.txt
SC="/c/Program Files/ANSYS Inc/v261/scdm/SpaceClaim.exe"
WB="/c/Program Files/ANSYS Inc/v261/Framework/bin/Win64/RunWB2.exe"
if [ ! -f kanat_kabuk.scdocx ]; then
  rm -f sc_log.txt
  timeout 900 "$SC" /RunScript="D:\\Odev\\Kanat\\yapisal\\sc_kanat.py" /Headless=True /Splash=False /Welcome=False /ExitAfterScript=True > sc_launch.log 2>&1
  echo "[$(date +%H:%M)] spaceclaim rc=$?" >> $LOG; cat sc_log.txt >> $LOG
fi
[ -f kanat_kabuk.scdocx ] || { echo "[$(date +%H:%M)] YAPISAL: geometri yok, durdu" >> $LOG; exit 1; }
rm -f wb_log.txt mech_sonuc.txt
timeout 3600 "$WB" -B -R "D:\\Odev\\Kanat\\yapisal\\wb_yapisal.wbjn" > wb_launch.log 2>&1
echo "[$(date +%H:%M)] workbench rc=$?" >> $LOG
cat wb_log.txt mech_sonuc.txt >> $LOG 2>/dev/null
echo "YAPISAL BITTI" >> $LOG
