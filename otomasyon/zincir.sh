#!/bin/bash
# Mesh + 3 Fluent cozumu zinciri
cd /d/Odev/Kanat/mesh_fm
./run_exp2.sh kaba > kaba_summary.txt 2>&1
echo "[$(date +%H:%M)] kaba mesh bitti" >> /d/Odev/Kanat/zincir_log.txt; cat kaba_summary.txt >> /d/Odev/Kanat/zincir_log.txt
cd /d/Odev/Kanat/cfd
for M in ince orta; do
  ./run_cfd.sh $M 500 >> /d/Odev/Kanat/zincir_log.txt 2>&1
  echo "[$(date +%H:%M)] $M cozum bitti" >> /d/Odev/Kanat/zincir_log.txt
done
Q=$(grep "Minimum Orthogonal" /d/Odev/Kanat/mesh_fm/kaba_diag_tr.txt | head -1 | awk '{print $5}')
if python -c "import sys; sys.exit(0 if float('$Q')>=0.1 else 1)"; then
  ./run_cfd.sh kaba 500 >> /d/Odev/Kanat/zincir_log.txt 2>&1
  echo "[$(date +%H:%M)] kaba cozum bitti" >> /d/Odev/Kanat/zincir_log.txt
else
  echo "[$(date +%H:%M)] kaba mesh OQ=$Q < 0.1, kaba cozum atlandi" >> /d/Odev/Kanat/zincir_log.txt
fi
echo ZINCIR BITTI >> /d/Odev/Kanat/zincir_log.txt
