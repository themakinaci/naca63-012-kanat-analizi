#!/bin/bash
# Kullanim: run_cfd.sh <mesh_adi> <iterasyon> [etiket]
M=$1; IT=$2; C=${3:-$1}; cd /d/Odev/Kanat/cfd
FL="/c/Program Files/ANSYS Inc/v261/fluent/ntbin/win64/fluent.exe"
printf 'CASE = "%s"\nITER = %s\nMESH_DIR = r"D:\\Odev\\Kanat\\mesh_fm"\nMESH = "%s"\n' $C $IT $M > p_$C.py
sed -i "s/os.path.join(MESH_DIR, CASE + \".msh.h5\")/os.path.join(MESH_DIR, MESH + \".msh.h5\")/" solve.py
{ printf '/file/start-transcript %s_tr.txt\n/file/read-journal p_%s.py solve.py\n\n/file/read-journal post.py\n\n' $C $C; sed "s/CASE_/${C}_/g" post_tui.jou; printf '/file/stop-transcript\n/exit yes\n'; } > run_$C.jou
rm -f fluent-*.trn cleanup-*.bat ${C}_tr.txt
timeout 10800 "$FL" 3d -t4 -hidden -wait -i run_$C.jou > ${C}_launch.log 2>&1
echo "rc=$?"; grep -E "==>|FAILED|SOLVE DONE|Traceback" ${C}_solve_log.txt | head -30
