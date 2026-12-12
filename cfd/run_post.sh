#!/bin/bash
# Kaydedilmis case/data uzerinde sadece son islem: run_post.sh <cas_adi> <etiket>
CAS=$1; C=$2; cd /d/Odev/Kanat/cfd
FL="/c/Program Files/ANSYS Inc/v261/fluent/ntbin/win64/fluent.exe"
printf 'CASE = "%s"\n' $C > p_$C.py
{ printf '/file/start-transcript %s_tr.txt\n/file/read-case-data %s.cas.h5\n/file/read-journal p_%s.py post.py\n\n' $C $CAS $C; sed "s/CASE_/${C}_/g" post_tui.jou; printf '/file/stop-transcript\n/exit yes\n'; } > post_$C.jou
rm -f fluent-*.trn cleanup-*.bat ${C}_tr.txt
timeout 1200 "$FL" 3d -t4 -hidden -wait -i post_$C.jou > ${C}_post_launch.log 2>&1
echo "post rc=$?"
