#!/bin/bash
# Mesh goruntuleri: run_mesh_gorsel.sh <mesh>
C=$1; CAS=${2:-$1}; cd /d/Odev/Kanat/cfd
FL="/c/Program Files/ANSYS Inc/v261/fluent/ntbin/win64/fluent.exe"
printf 'CASE = "%s"\n' $C > p_mg_$C.py
{ printf '/file/start-transcript mg_%s_tr.txt\n/file/read-case-data %s.cas.h5\n/file/read-journal p_mg_%s.py mesh_gorsel.py\n\n' $C $CAS $C; sed "s/CASE/${C}/g" mesh_gorsel_tui.jou; printf '/file/stop-transcript\n/exit yes\n'; } > mg_$C.jou
rm -f fluent-*.trn cleanup-*.bat mg_${C}_tr.txt mesh_${C}_*.png
timeout 900 "$FL" 3d -t4 -hidden -wait -i mg_$C.jou > mg_${C}_launch.log 2>&1
echo "$C rc=$?"
