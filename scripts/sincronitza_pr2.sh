#!/usr/bin/env bash
# Crea o actualitza cada branca de pr2.txt amb la carpeta PR2/ del seu repositori d'apunts,
# a partir del dia d'obertura del botó (data-obre a web/index.md, hora de Barcelona).
# Si hi ha canvis, els puja a la branca i demana a main que torni a publicar la web.
# Ús (des de l'arrel de main, a GitHub Actions): bash scripts/sincronitza_pr2.sh
# En local, sense pujar res:  SENSE_PUSH=1 AVUI=2027-01-18 bash scripts/sincronitza_pr2.sh
set -euo pipefail
REPO=${GITHUB_REPOSITORY:-pere-arnau/ASIX}
AVUI=${AVUI:-$(TZ=Europe/Madrid date +%F)}
ARREL=$(pwd); TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
AUTH=()
if [ -n "${GH_TOKEN:-}" ]; then
  AUTH=(-c "http.https://github.com/.extraheader=AUTHORIZATION: basic $(printf 'x-access-token:%s' "$GH_TOKEN" | base64 -w0)")
fi
publica=0
while read -r b pr1 apunts assignatura; do
  obre=$(grep -oP "data-branca=\"$b\" data-obre=\"\K[0-9-]+" web/index.md || true)
  if [ -n "$obre" ] && [[ "$AVUI" < "$obre" ]]; then echo "$b: no es copia fins al $obre"; continue; fi
  rm -rf "$TMP/apunts" "$TMP/branca"
  git clone --quiet --depth 1 "https://github.com/$apunts.git" "$TMP/apunts"
  if [ ! -d "$TMP/apunts/PR2" ]; then echo "AVÍS: $apunts encara no té la carpeta PR2/; $b no es crea"; continue; fi
  if git ls-remote --exit-code --heads "https://github.com/$REPO.git" "$b" >/dev/null; then
    git clone --quiet --branch "$b" "https://github.com/$REPO.git" "$TMP/branca"
  else
    echo "$b: es crea a partir de $pr1"
    git clone --quiet --branch "$pr1" "https://github.com/$REPO.git" "$TMP/branca"
    git -C "$TMP/branca" checkout --quiet -b "$b"
  fi
  python3 "$ARREL/scripts/prepara_branca_pr2.py" "$TMP/branca" "$TMP/apunts" "$b" "$assignatura"
  git -C "$TMP/branca" add -A
  if git -C "$TMP/branca" diff --cached --quiet; then echo "$b: sense canvis"; continue; fi
  git -C "$TMP/branca" -c user.name="github-actions[bot]" -c user.email="41898282+github-actions[bot]@users.noreply.github.com" \
    commit --quiet -m "$b: còpia de PR2/ de $apunts ($(git -C "$TMP/apunts" rev-parse --short HEAD))"
  if [ -n "${SENSE_PUSH:-}" ]; then
    echo "$b: canvis preparats (SENSE_PUSH: no es pugen)"; git -C "$TMP/branca" show --stat HEAD | tail -3
  else
    git -C "$TMP/branca" "${AUTH[@]}" push --quiet origin "HEAD:refs/heads/$b"
    echo "$b: actualitzada"; publica=1
  fi
done < <(grep -Ev '^\s*(#|$)' pr2.txt)
if [ "$publica" = 1 ]; then gh workflow run pages.yml --repo "$REPO" --ref main; echo "S'ha demanat que es torni a publicar la web"; fi
