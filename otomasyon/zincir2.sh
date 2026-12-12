#!/bin/bash
# zincir.sh bittikten sonra: kaba mesh (g1.25) + kaba cozum
until grep -q "ZINCIR BITTI" /d/Odev/Kanat/zincir_log.txt; do sleep 20; done
cd /d/Odev/Kanat/mesh_fm
./run_exp2.sh kaba > kaba_summary.txt 2>&1
echo "[$(date +%H:%M)] kaba mesh (g1.25) bitti" >> /d/Odev/Kanat/zincir_log.txt; cat kaba_summary.txt >> /d/Odev/Kanat/zincir_log.txt
Q=$(grep "Minimum Orthogonal" kaba_diag_tr.txt | head -1 | awk '{print $5}')
if python -c "import sys; sys.exit(0 if float('$Q')>=0.1 else 1)"; then
  cd /d/Odev/Kanat/cfd && ./run_cfd.sh kaba 500 >> /d/Odev/Kanat/zincir_log.txt 2>&1
  echo "[$(date +%H:%M)] kaba cozum bitti" >> /d/Odev/Kanat/zincir_log.txt
else
  echo "[$(date +%H:%M)] kaba mesh OQ=$Q < 0.1" >> /d/Odev/Kanat/zincir_log.txt
fi
echo ZINCIR2 BITTI >> /d/Odev/Kanat/zincir_log.txt
