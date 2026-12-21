# C038 · Ciberseguretat i hacking ètic — PR1

Branca `c038-pr1` del repositori ASIX: només els apunts del **Projecte 1 (PR1)** de C038.
Web: https://pere-arnau.github.io/ASIX/c038-pr1/ · En preparació.

- `PR1/RAn/`: apunts de cada RA, còpia de `PR1/` del repositori C038-hackingEthic-apunts (sense `pdf/arxiu/`).
- `web/`: pàgines pròpies de la web (portada, índex del PR1, estils, Mermaid).
- `scripts/prepara_web.py`: munta `docs/` a partir de `web/` i `PR1/`, i genera el menú de `zensical.toml`.

Per comprovar-ho en local:

```bash
python scripts/prepara_web.py && python -m zensical build --clean && python scripts/comprova_externs.py site
```
