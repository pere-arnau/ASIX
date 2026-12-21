# ASIX · Web de material d'ajuda

Portada de la web https://pere-arnau.github.io/ASIX/ amb les assignatures del CFGS ASIX.

**Cada botó de la portada és una branca d'aquest repositori**, amb una web completa i només el contingut d'aquell projecte:

| Botó | Branca | Adreça |
|---|---|---|
| M06 · PR1 | [`m6-pr1`](../../tree/m6-pr1) | https://pere-arnau.github.io/ASIX/m6-pr1/ |
| M06 · PR2 | `m6-pr2` (s'obre el 18/01/2027) | https://pere-arnau.github.io/ASIX/m6-pr2/ |
| C038 · PR1 | [`c038-pr1`](../../tree/c038-pr1) | https://pere-arnau.github.io/ASIX/c038-pr1/ |
| C038 · PR2 | `c038-pr2` (s'obre el 18/01/2027) | https://pere-arnau.github.io/ASIX/c038-pr2/ |

## Com funciona

- `main` només té la portada (`web/index.md`), els estils i el flux de publicació.
- `branques.txt` diu quines branques es publiquen.
- El flux `pages.yml` de `main` construeix la portada i cada branca a la seva subcarpeta, i ho publica tot junt.
- Cada branca té el flux `avisa-portada.yml`: quan canvia, comprova que compila i demana a `main` que torni a publicar.

## Flux del PR2 (M06 i C038)

1. **Mentre es prepara:** els apunts del PR2 es fan on sempre, a la carpeta `PR2/` del repositori M06-AdministracioSO-apunts. A la portada, el botó PR2 de M06 surt deshabilitat.
2. **Quan és llest per a l'alumnat:** crea la branca `m6-pr2` a partir de `m6-pr1` i deixa-hi només el contingut del PR2. Canvia `site_name`, `site_url` i la branca de `avisa-portada.yml`. No cal tocar res més: `m6-pr2` ja és a `branques.txt` i el botó s'activa sol en la publicació següent (a partir del 18 de gener de 2027; si la branca es crea abans, s'obre aquell dia).
3. **A partir d'aquí:** cada canvi a `PR2/` de M06-AdministracioSO-apunts s'ha de copiar també a la branca `m6-pr2`. Cada push a `m6-pr2` torna a publicar la web sola.

El C038 PR2 segueix el mateix flux: els apunts es fan a la carpeta `PR2/` del repositori C038-hackingEthic-apunts, la branca és `c038-pr2` (creada a partir de `c038-pr1`) i el botó és el PR2 de C038.

Per a un projecte sense data d'obertura: afegeix la branca a `branques.txt` i, a `web/index.md`, canvia el botó deshabilitat per un enllaç a `<branca>/`.

## Botons amb data d'obertura

Un botó deshabilitat de `web/index.md` amb `data-branca`, `data-obre` (AAAA-MM-DD) i `data-etiqueta` es converteix sol en enllaç quan arriba la data (hora de Barcelona), si la branca existeix i s'ha construït (`scripts/activa_botons.py`). Si la branca no hi és, el botó continua deshabilitat i la construcció ho avisa. `pages.yml` té una execució programada el 18 de gener a les 00:05 per obrir els PR2; un push a qualsevol branca també torna a publicar.

## Provar-ho en local

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install --require-hashes --no-deps -r requirements.txt
for b in $(grep -Ev '^\s*(#|$)' branques.txt); do git worktree add branques/$b $b; done
bash scripts/construeix_tot.sh && python -m http.server -d site
# Per veure la portada com un altre dia: AVUI=2027-01-18 bash scripts/construeix_tot.sh
```
