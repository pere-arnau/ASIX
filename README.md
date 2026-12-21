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
- La tipografia (Merriweather als títols i Montserrat al text) és a `web/assets/fonts/` i `web/assets/stylesheets/tipografia.css` de `main`, i `construeix_tot.sh` l'aplica a totes les branques. Per canviar-la n'hi ha prou de tocar `main`.
- Cada branca té el flux `avisa-portada.yml`: quan canvia, comprova que compila i demana a `main` que torni a publicar.

## Flux del PR2 (M06 i C038): automàtic

1. **Mentre es prepara:** els apunts del PR2 es fan on sempre, a la carpeta `PR2/` del repositori d'apunts (M06-AdministracioSO-apunts o C038-hackingEthic-apunts). A la portada, el botó PR2 surt deshabilitat.
2. **El 18 de gener de 2027 a les 00:01:** el flux `sincronitza-pr2.yml` crea sol la branca `m6-pr2` (i `c038-pr2`) a partir de la del PR1, hi copia només `PR2/RAn/` (sense les carpetes `arxiu/`) i torna a publicar la web. El botó PR2 s'activa en aquesta publicació.
3. **A partir d'aquí:** cada hora el mateix flux copia els canvis de `PR2/` a la branca i, si n'hi ha, torna a publicar. No cal copiar res a mà.

Detalls:
- Les branques, els repositoris d'apunts i els noms són a `pr2.txt`. La data és la del botó (`data-obre` a `web/index.md`): abans d'aquell dia el flux no fa res.
- Si el 18 de gener un repositori encara no té la carpeta `PR2/` (ara passa amb C038), la branca no es crea i el botó continua deshabilitat. Es crea sola a la primera hora en què la carpeta hi sigui.
- La conversió PR1 → PR2 (configuració, portada, menú, enllaços al PR1) la fa `scripts/prepara_branca_pr2.py`. Els enllaços dels apunts a `../../PR1/…` porten a la web del PR1.
- Per llançar-ho abans d'hora sense pujar res: `SENSE_PUSH=1 AVUI=2027-01-18 bash scripts/sincronitza_pr2.sh`.

Per a un projecte sense data d'obertura ni sincronització: crea la branca, afegeix-la a `branques.txt` i, a `web/index.md`, canvia el botó deshabilitat per un enllaç a `<branca>/`.

## Botons amb data d'obertura

Un botó deshabilitat de `web/index.md` amb `data-branca`, `data-obre` (AAAA-MM-DD) i `data-etiqueta` es converteix sol en enllaç quan arriba la data (hora de Barcelona), si la branca existeix i s'ha construït (`scripts/activa_botons.py`). Si la branca no hi és, el botó continua deshabilitat i la construcció ho avisa. `pages.yml` té una execució programada el 18 de gener a les 00:05 per obrir els PR2, i `sincronitza-pr2.yml` també torna a publicar quan crea o actualitza una branca.

## Provar-ho en local

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install --require-hashes --no-deps -r requirements.txt
for b in $(grep -Ev '^\s*(#|$)' branques.txt); do git worktree add branques/$b $b; done
bash scripts/construeix_tot.sh && python -m http.server -d site
# Per veure la portada com un altre dia: AVUI=2027-01-18 bash scripts/construeix_tot.sh
```
