#!/bin/bash
# Kullanim: run_exp.sh <ad>   (p_<ad>.py parametre dosyasi olmali)
# Mesh uretir, cozucude kaliteyi olcer, kotu hucrelerin dagilimini yazar.
N=$1; cd /d/Odev/Kanat/mesh_fm
FL="/c/Program Files/ANSYS Inc/v261/fluent/ntbin/win64/fluent.exe"
rm -rf fluent-*.trn cleanup-*.bat FM_DESKTOP-* *_workflow_files ${N}_tr.txt ${N}_wt_log.txt ${N}.msh.h5 ${N}_oq.txt ${N}_diag_tr.txt
printf "/file/start-transcript %s_tr.txt\n/file/read-journal p_%s.py ph1.py mesh_wt.py\n\n/boundary/separate/sep-face-zone-by-angle wing () 45 yes\n/boundary/manage/list\n/file/read-journal ph2.py mesh_wt.py\n\n/file/write-mesh %s.msh.h5\n/file/stop-transcript\n/exit yes\n" $N $N $N > run_${N}.jou
timeout 1500 "$FL" 3d -meshing -t4 -hidden -wait -i run_${N}.jou > ${N}_launch.log 2>&1
grep -E "FAIL|Illegitimate|not valid" ${N}_wt_log.txt ${N}_tr.txt | sort -u | head -5
grep -E "Overall Summary|student" ${N}_tr.txt | head -2
[ -f ${N}.msh.h5 ] || { echo "MESH YAZILAMADI"; exit 1; }
rm -rf fluent-*.trn cleanup-*.bat
printf '/file/start-transcript %s_diag_tr.txt\n/file/read-case %s.msh.h5\n/mesh/quality\n/solve/initialize/initialize-flow\n/surface/iso-surface orthogonal-quality oq01 () () 0.1 ()\n/file/export/ascii %s_oq.txt oq01 () yes orthogonal-quality () no\n/file/stop-transcript\n/exit yes\n' $N $N $N > diag_${N}.jou
timeout 600 "$FL" 3d -t4 -hidden -wait -i diag_${N}.jou > ${N}_diag_launch.log 2>&1
grep -A2 "Minimum Orthogonal" ${N}_diag_tr.txt | head -2
python - ${N}_oq.txt <<'PY'
import numpy as np,sys,os
f=sys.argv[1]
if not os.path.exists(f) or os.path.getsize(f)<200: print("iso-yuzey yok (OQ>=0.1 olabilir)"); sys.exit()
d=np.loadtxt(f,delimiter=",",skiprows=1); x,y,z=d[:,1],d[:,2],d[:,3]
print("kotu bolge nokta:",len(x)," TE(x>0.98):",int((x>0.98).sum())," uc(z>2.95):",int((z>2.95).sum())," kok(z<0.05):",int((z<0.05).sum())," diger:",int(((x<=0.98)&(z<=2.95)&(z>=0.05)).sum()))
PY
