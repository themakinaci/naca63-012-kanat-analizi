#!/bin/bash
LOG=/d/Odev/Kanat/zincir_log.txt
echo "[$(date +%H:%M)] zincir3 basladi" >> $LOG
cd /d/Odev/Kanat/cfd && ./run_post.sh ince_fix ince >> $LOG 2>&1
echo "[$(date +%H:%M)] ince son islem bitti" >> $LOG
cd /d/Odev/Kanat/cfd && ./run_cfd.sh orta 500 >> $LOG 2>&1
echo "[$(date +%H:%M)] orta cozum bitti" >> $LOG
cd /d/Odev/Kanat/mesh_fm && ./run_exp2.sh kaba > kaba_summary.txt 2>&1
echo "[$(date +%H:%M)] kaba mesh bitti" >> $LOG; cat kaba_summary.txt >> $LOG
Q=$(grep "Minimum Orthogonal" kaba_diag_tr.txt | head -1 | awk '{print $5}')
if python -c "import sys; sys.exit(0 if float('$Q')>=0.1 else 1)"; then
  cd /d/Odev/Kanat/cfd && ./run_cfd.sh kaba 500 >> $LOG 2>&1
  echo "[$(date +%H:%M)] kaba cozum bitti" >> $LOG
else
  echo "[$(date +%H:%M)] kaba mesh OQ=$Q < 0.1, kaba cozum yapilmadi" >> $LOG
fi
echo ZINCIR3 BITTI >> $LOG
