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
  ( cd "$dir"
    [ -f scripts/prepara_web.py ] && python scripts/prepara_web.py
    python -m zensical build --clean )
  rm -rf "site/$b"; cp -r "$dir/site" "site/$b"
done
python scripts/activa_botons.py site
python scripts/comprova_externs.py site
