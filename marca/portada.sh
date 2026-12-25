#!/bin/bash
# uso: portada.sh IMG "kick" "LINEA1" "LINEA2" "PRECIO" CODIGO "posición-css" salida.png
D=$(cd "$(dirname "$0")" && pwd)
sed -e "s#__IMG__#$1#g" -e "s#__KICK__#$2#" -e "s#__L1__#$3#" -e "s#__L2__#$4#" -e "s#__PRICE__#$5#" -e "s#__CODE__#$6#" -e "s#__POS__#$7#" "$D/portada.html" > "$D/_p.html"
node /tmp/claude-0/s/817587010651/scratchpad/vids/shot.js "$D/_p.html" "$8"
