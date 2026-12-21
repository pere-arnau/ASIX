#!/usr/bin/env bash
# Construeix la web ASIX sencera: la portada (main) a site/ i cada branca de
# branques.txt a site/<branca>/. Cal tenir les branques baixades a branques/<branca>/.
# Ús (des de l'arrel de main): bash scripts/construeix_tot.sh
set -euo pipefail
ARREL=$(pwd)
python -m zensical build --clean
grep -Ev '^\s*(#|$)' branques.txt | while read -r b; do
  dir="branques/$b"
  if [ ! -d "$dir" ]; then echo "AVÍS: la branca $b no existeix; el botó no tindrà destinació"; continue; fi
  echo "== $b"
  # La tipografia és la de main per a totes les branques (també per a les del PR2 quan es creïn).
  mkdir -p "$dir/web/assets/fonts"
  cp web/assets/fonts/* "$dir/web/assets/fonts/"
  cp web/assets/stylesheets/tipografia.css "$dir/web/assets/stylesheets/"
  grep -q 'stylesheets/tipografia.css' "$dir/zensical.toml" ||
    sed -i 's#^extra_css = \[#&"assets/stylesheets/tipografia.css", #' "$dir/zensical.toml"
  ( cd "$dir"
    [ -f scripts/prepara_web.py ] && python scripts/prepara_web.py
    python -m zensical build --clean )
  rm -rf "site/$b"; cp -r "$dir/site" "site/$b"
done
python scripts/activa_botons.py site
python scripts/comprova_externs.py site
