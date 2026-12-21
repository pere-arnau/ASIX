#!/usr/bin/env python3
"""Munta (o actualitza) una branca de PR2 a partir de la del PR1 i de la carpeta PR2/ dels apunts.

Ús:  python3 scripts/prepara_branca_pr2.py <carpeta-branca> <carpeta-apunts> <branca> <titol-assignatura>
     p. ex.  python3 scripts/prepara_branca_pr2.py branca-m6-pr2 apunts-m06 m6-pr2 "M06 · Administració de sistemes operatius"

<carpeta-branca> ha de tenir els fitxers de la branca: si encara és la còpia del PR1
(hi ha PR1/ i no PR2/), primer la converteix en una web de PR2 (configuració, portada,
flux, script de preparació). Després, cada vegada:
- substitueix PR2/ per les carpetes PR2/RAn/ dels apunts (sense arxiu/ ni pdf/arxiu/),
- regenera web/PR2/index.md amb la llista de RA.
Ho fa servir el flux sincronitza-pr2.yml de main.
"""
import os, re, shutil, sys

branca_dir, apunts, branca, assignatura = sys.argv[1:5]
ORIGEN = os.path.join(apunts, "PR2")
codi = assignatura.split(" ")[0]


def llegeix(p):
    return open(p, encoding="utf-8").read()


def escriu(p, text):
    os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
    open(p, "w", encoding="utf-8").write(text)


def nom_ra(ra_dir, ra):
    """«RA1 · Administració del servei de directori», a partir del títol del README de la RA."""
    for l in llegeix(os.path.join(ra_dir, "README.md")).splitlines():
        if l.startswith("# "):
            t = l[2:].strip()
            t = t.split(" — ", 1)[1] if " — " in t else t
            return "RA%s · %s" % (ra, t)
    return "RA%s" % ra


# ------------------------------------------------------------ 1. conversió PR1 -> PR2 (només el primer cop)
if os.path.isdir(os.path.join(branca_dir, "PR1")):
    shutil.rmtree(os.path.join(branca_dir, "PR1"))
    shutil.rmtree(os.path.join(branca_dir, "web", "PR1"), ignore_errors=True)
    pr1 = branca.replace("pr2", "pr1")

    def canvia(rel, extra=()):
        p = os.path.join(branca_dir, rel)
        if not os.path.exists(p):
            return
        t = llegeix(p).replace(pr1, branca).replace("PR1", "PR2").replace("Projecte 1", "Projecte 2")
        for a, b in extra:
            t = re.sub(a, lambda m, b=b: b, t, flags=re.S | re.M)
        escriu(p, t)

    # .github/workflows/avisa-portada.yml es deixa tal com és: el GITHUB_TOKEN no pot canviar fluxos.
    # A aquesta branca la publicació la llança sincronitza-pr2.yml de main després de cada còpia.
    canvia("zensical.toml")
    # Els RA es detecten sols i el nom surt del títol del README de cada RA.
    canvia("scripts/prepara_web.py", [
        (r"^RAS = .*?\nNOMS = \{.*?\}\n",
         "# Els RA es detecten sols: cada carpeta PR2/RAn/ que hi hagi es publica.\n"
         "RAS = sorted((d[2:] for d in os.listdir(os.path.join(ARREL, \"PR2\"))\n"
         "              if re.fullmatch(r\"RA\\d+\", d)), key=int)\n\n"
         "def nom_ra(ra):\n"
         "    for l in open(os.path.join(ARREL, \"PR2\", \"RA%s\" % ra, \"README.md\"), encoding=\"utf-8\"):\n"
         "        if l.startswith(\"# \"):\n"
         "            t = l[2:].strip()\n"
         "            return \"RA%s · %s\" % (ra, t.split(\" — \", 1)[1] if \" — \" in t else t)\n"
         "    return \"RA%s\" % ra\n"
         "NOMS = {ra: nom_ra(ra) for ra in RAS}\n"),
        (r"q\(NOMS\[ra\]\)", "q(NOMS.get(ra, \"RA%s\" % ra))"),
        # Els enllaços al PR1 (../../PR1/…) apunten a la web del PR1, que és una altra branca.
        (r'^    return re\.sub\(r"\\n\{3,\}"',
         "    md = re.sub(r\"\\]\\((?:\\.\\./)+PR1/([^)#]*?)(README|RESUM)?\\.md(#[^)]*)?\\)\",\n"
         "                lambda m: \"](https://pere-arnau.github.io/ASIX/" + pr1 + "/PR1/%s/%s)\" % (\n"
         "                    (m.group(1) + {\"RESUM\": \"resum\"}.get(m.group(2), \"\")).rstrip(\"/\"), m.group(3) or \"\"), md)\n"
         "    return re.sub(r\"\\n{3,}\""),
        # Si el README d'una RA no té la línia «Versió …», no s'hi posen targetes (abans fallava).
        (r"    k = next\(i for i, l in enumerate\(lines\) if l.startswith\(\"Versió \"\)\)\n",
         "    k = next((i for i, l in enumerate(lines) if l.startswith(\"Versió \")), None)\n"
         "    if k is None:\n        return md\n"),
    ])
    url = "https://pere-arnau.github.io/ASIX/%s/" % branca
    escriu(os.path.join(branca_dir, "README.md"), """# %s — PR2

Branca `%s` del repositori ASIX: només els apunts del **Projecte 2 (PR2)** de %s.
Web: %s

- `PR2/RAn/`: apunts de cada RA. **No l'editis aquí:** és una còpia de `PR2/` del repositori d'apunts,
  i el flux `sincronitza-pr2.yml` de `main` la torna a copiar sola quan hi ha canvis.
- `web/`: pàgines pròpies de la web (portada, índex del PR2, estils). `web/index.md` es pot retocar aquí;
  la sincronització només hi actualitza les targetes de RA (entre `<!-- RA -->` i `<!-- FI RA -->`).
- `web/PR2/index.md` el regenera la sincronització: no l'editis aquí.
- `scripts/prepara_web.py`: munta `docs/` a partir de `web/` i `PR2/`, i genera el menú de `zensical.toml`.

Per comprovar-ho en local:

```bash
python scripts/prepara_web.py && python -m zensical build --clean && python scripts/comprova_externs.py site
```
""" % (assignatura, branca, codi, url))
    index = os.path.join(branca_dir, "web", "index.md")
    t = llegeix(index)
    # Portada: es manté la capçalera (portada i botons) i els avisos; les targetes del PR1 se substitueixen.
    cap = t.split("\n## ", 1)[0]
    cap = cap.replace(pr1, branca).replace("PR1", "PR2").replace("Projecte 1", "Projecte 2")
    escriu(index, cap.rstrip() + "\n\n## Projecte 2 (PR2)\n\n<!-- RA -->\n")

# ------------------------------------------------------------ 2. apunts: PR2/ <- apunts/PR2/RAn/
desti = os.path.join(branca_dir, "PR2")
shutil.rmtree(desti, ignore_errors=True)
ras = sorted((d[2:] for d in os.listdir(ORIGEN) if re.fullmatch(r"RA\d+", d)), key=int)
for ra in ras:
    shutil.copytree(os.path.join(ORIGEN, "RA%s" % ra), os.path.join(desti, "RA%s" % ra),
                    ignore=shutil.ignore_patterns("arxiu"))

# ------------------------------------------------------------ 3. índex del PR2 i targetes de la portada
noms = {ra: nom_ra(os.path.join(desti, "RA%s" % ra), ra) for ra in ras}
files = "\n".join("| %s | [Guia](RA%s/index.md) | [Resum](RA%s/resum.md) |" % (noms[ra], ra, ra) for ra in ras)
escriu(os.path.join(branca_dir, "web", "PR2", "index.md"),
       "# PR2 · Projecte 2\n\nGuies de consulta i resums del segon projecte, organitzats per resultats d'aprenentatge (RA).\n\n"
       "| RA | Guia | Resum |\n|---|---|---|\n%s\n" % files)
index = os.path.join(branca_dir, "web", "index.md")
t = llegeix(index)
targetes = ['<div class="grid cards" markdown>', ""]
for ra in ras:
    targetes += ["-   :lucide-book-open:{ .lg .middle } **%s**" % noms[ra], "", "    ---", "",
                 "    [Guia](PR2/RA%s/index.md) · [Resum](PR2/RA%s/resum.md)" % (ra, ra), ""]
targetes += ["</div>"]
t = re.sub(r"<!-- RA -->.*?(<!-- FI RA -->|\Z)", lambda m: "<!-- RA -->\n" + "\n".join(targetes) + "\n<!-- FI RA -->", t, flags=re.S)
escriu(index, t.rstrip() + "\n")
print("%s: %d RA (%s)" % (branca, len(ras), ", ".join("RA" + r for r in ras)))
