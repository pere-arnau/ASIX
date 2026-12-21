# ASIX · Web de material d'ajuda

Portada de la web https://pere-arnau.github.io/ASIX/ amb les assignatures del CFGS ASIX.

**Cada botó de la portada és una branca d'aquest repositori**, amb una web completa i només el contingut d'aquell projecte:

| Botó | Branca | Adreça |
|---|---|---|
| M06 · PR1 | [`m6-pr1`](../../tree/m6-pr1) | https://pere-arnau.github.io/ASIX/m6-pr1/ |
| M06 · PR2 | `m6-pr2` (encara no) | — |
| C038 · PR1 | [`c038-pr1`](../../tree/c038-pr1) | https://pere-arnau.github.io/ASIX/c038-pr1/ |
| C038 · PR2 | `c038-pr2` (encara no) | — |

## Com funciona

- `main` només té la portada (`web/index.md`), els estils i el flux de publicació.
- `branques.txt` diu quines branques es publiquen.
- El flux `pages.yml` de `main` construeix la portada i cada branca a la seva subcarpeta, i ho publica tot junt.
- Cada branca té el flux `avisa-portada.yml`: quan canvia, comprova que compila i demana a `main` que torni a publicar.

## Afegir un projecte nou (per exemple, M06 PR2)

1. Crea la branca `m6-pr2` a partir de `m6-pr1` i deixa-hi només el contingut del PR2. Canvia `site_name`, `site_url` i la branca de `avisa-portada.yml`.
2. Afegeix `m6-pr2` a `branques.txt`.
3. A `web/index.md`, canvia el botó PR2 deshabilitat per un enllaç a `m6-pr2/`.

## Provar-ho en local

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install --require-hashes --no-deps -r requirements.txt
for b in $(grep -Ev '^\s*(#|$)' branques.txt); do git worktree add branques/$b $b; done
bash scripts/construeix_tot.sh && python -m http.server -d site
```
