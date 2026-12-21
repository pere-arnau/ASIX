#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Prepara la carpeta docs/ del lloc web a partir dels apunts del repositori.

Ús (des de l'arrel del repositori):  python3 scripts/prepara_web.py

- Les pàgines estàtiques del web (portada, com fer servir, estils…) són a web/.
- Els apunts de cada RA són a PR1/RAn/ (còpia de PR1/ del repositori C038-hackingEthic-apunts):
  es copien a docs/PR1/RAn/ i se'ls dona format web (caixes, etiquetes, targetes).
  README.md passa a index.md i RESUM.md a resum.md.
- També genera la navegació de zensical.toml (entre «# --- NAV» i «# --- FI NAV ---»).
docs/ és generada: no l'editis a mà (és al .gitignore).
"""
import os, re, shutil

ARREL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ARREL, "docs")
# Els RA es detecten sols: cada carpeta PR1/RAn/ que hi hagi es publica.
RAS = sorted((d[2:] for d in os.listdir(os.path.join(ARREL, "PR1"))
              if re.fullmatch(r"RA\d+", d)), key=int)
NOMS = {"1": "RA1 · Resposta a incidents i ciberatacs",
        "2": "RA2 · Anàlisi de la seguretat"}

def neteja(md):
    """Treu les línies de navegació de la wiki de GitHub (al web les fa el tema) i adapta els enllaços."""
    out = []
    for l in md.splitlines():
        s = l.strip()
        if (s.startswith("[C038 ·") or s.startswith("[←")
                or (s.startswith("[") and "[Índex de la RA" in s)):
            continue
        out.append(l)
    md = "\n".join(out)
    # Separadors «---» que quedaven entre la navegació i el text, a dalt i a baix.
    md = re.sub(r"^\s*---\s*\n", "", md.strip() + "\n")
    md = re.sub(r"\n---\s*$", "\n", md.rstrip() + "\n")
    md = md.replace("](../../README.md)", "](../../index.md)")
    md = re.sub(r"\]\((\.\./RA\d/)?README\.md", r"](\1index.md", md)
    md = re.sub(r"\]\((\.\./RA\d/)?RESUM\.md", r"](\1resum.md", md)
    md = md.replace("[`RESUM.md`](resum.md)", "[resum en una pàgina](resum.md)")
    return re.sub(r"\n{3,}", "\n\n", md).strip() + "\n"

# ---------------------------------------------------------------- presentació amable
# Cites amb títol en negreta («> **Títol:** text») -> caixes de color (admonitions).
TIPUS = [("regla d'or", "danger"), ("què has de saber", "abstract"), ("avís", "warning"), ("atenció", "warning"),
         ("compte", "warning"), ("apagada simulada", "warning"), ("recorda", "tip"),
         ("consell", "tip"), ("portàtil amb", "tip")]
CAP = re.compile(r"^\*\*(.+?)[:.]?\*\*[:.]?\s*(.*)$")

def a_caixes(md):
    lines, out, i, fence = md.split("\n"), [], 0, False
    while i < len(lines):
        l = lines[i]
        if l.lstrip().startswith("```"):
            fence = not fence
        if fence or not l.startswith(">"):
            out.append(l); i += 1; continue
        bloc = []
        while i < len(lines) and lines[i].startswith(">"):
            bloc.append(re.sub(r"^> ?", "", lines[i])); i += 1
        m = CAP.match(bloc[0])
        if not m:
            out += ["> " + b if b else ">" for b in bloc]; continue
        titol, resta = m.group(1).strip(), m.group(2)
        tipus = next((t for k, t in TIPUS if titol.lower().startswith(k)), "note")
        if resta:
            resta = resta[0].upper() + resta[1:]
        cos = ([resta] if resta else []) + bloc[1:]
        out.append('!!! %s "%s"' % (tipus, titol.replace('"', "'")))
        out += ["    " + c if c.strip() else "" for c in cos]
    return "\n".join(out)

# Etiquetes a l'inici de paràgraf de la guia -> «pastilles» de color.
ETIQ = [(r"\*\*On:\*\*", "maquina", "Màquina"),
        (r"\*\*(Què has de veure[^*]*?):\*\*", "veure", None),
        (r"\*\*(Si no surt[^*]*?):\*\*", "falla", None),
        (r"\*\*(Què fa[^*]*?):\*\*", "fa", None),
        (r"\*\*(Què demana la rúbrica):\*\*", "rubrica", None),
        (r"\*\*(Alternativa gràfica|Sense alternativa gràfica):\*\*", "grafic", None),
        (r"\*\*(Seguretat del laboratori|Seguretat):\*\*", "seguretat", None)]

def etiquetes(md):
    out, fence = [], False
    for l in md.split("\n"):
        if l.lstrip().startswith("```"):
            fence = not fence
        if not fence:
            for pat, cls, txt in ETIQ:
                m = re.match(r"^(\s*)" + pat, l)
                if m:
                    t = txt or m.group(2)
                    resta = l[m.end():].lstrip()
                    if resta[:1].islower():
                        resta = resta[0].upper() + resta[1:]
                    l = '%s<span class="etq etq-%s">%s</span> %s' % (m.group(1), cls, t, resta)
                    break
        out.append(l)
    return "\n".join(out)

def amable(md):
    return etiquetes(a_caixes(md))

def targetes_ra(md, ra, pdf):
    """Afegeix una graella de targetes a la portada de cada RA, just després de la línia de versió."""
    g = ['<div class="grid cards" markdown>', "",
         "-   :lucide-file-text:{ .lg .middle } **Resum**", "", "    ---", "",
         "    La idea del RA en una sola pàgina, amb els conceptes clau.", "",
         "    [:lucide-arrow-right: Llegeix el resum](resum.md)", "",
         "-   :lucide-map:{ .lg .middle } **Comença pel context**", "", "    ---", "",
         "    Quines màquines intervenen i com es connecten.", "",
         "    [:lucide-arrow-right: Context](00-context.md)", "",
]
    if pdf:
        g += ["-   :lucide-file-down:{ .lg .middle } **En PDF**", "", "    ---", "",
              "    Per imprimir o llegir sense connexió.", "",
              "    [:lucide-download: Guia](pdf/PR1_C038_RA%s_Guia.pdf) · [:lucide-download: Resum](pdf/PR1_C038_RA%s_Resum.pdf)" % (ra, ra), ""]
    g += ["</div>", ""]
    lines = md.split("\n")
    k = next(i for i, l in enumerate(lines) if l.startswith("Versió "))
    versio = re.match(r"(Versió [^·]+·[^·]+)", lines[k]).group(1).strip()
    lines[k] = "<small>%s · Contingut en revisió</small>" % versio
    return "\n".join(lines[:k + 1] + [""] + g + lines[k + 1:])


def q(t):
    return '"%s"' % t.replace('\\', '\\\\').replace('"', '\\"')

if os.path.isdir(DOCS):
    shutil.rmtree(DOCS)
shutil.copytree(os.path.join(ARREL, "web"), DOCS)

nav = ['nav = [', '  { "Inici" = "index.md" },', '  { "PR1 · Projecte 1" = [', '    "PR1/index.md",']
for ra in RAS:
    src = os.path.join(ARREL, "PR1", "RA%s" % ra)
    dst = os.path.join(DOCS, "PR1", "RA%s" % ra)
    os.makedirs(dst)
    for f in sorted(os.listdir(src)):
        if not f.endswith(".md"):
            continue
        nom = {"README.md": "index.md", "RESUM.md": "resum.md"}.get(f, f)
        md = amable(neteja(open(os.path.join(src, f), encoding="utf-8").read()))
        if nom == "index.md":
            md = targetes_ra(md, ra, os.path.isdir(os.path.join(src, "pdf")))
        open(os.path.join(dst, nom), "w", encoding="utf-8").write(md)
    if os.path.isdir(os.path.join(src, "pdf")):
        shutil.copytree(os.path.join(src, "pdf"), os.path.join(dst, "pdf"))

    nav += ['    { %s = [' % q(NOMS.get(ra, "RA%s" % ra)), '      "PR1/RA%s/index.md",' % ra, '      { "Resum" = "PR1/RA%s/resum.md" },' % ra]
    nav += ['      "PR1/RA%s/%s",' % (ra, f) for f in sorted(os.listdir(dst), key=lambda x: (x[:2], "teoria" not in x, x)) if re.match(r"\d\d[a-z]?-.*\.md$", f)]
    nav += ['    ] },']
nav += ['  ] },', ']']
CONF = os.path.join(ARREL, "zensical.toml")
s = open(CONF, encoding="utf-8").read()
s = re.sub(r"(# --- NAV[^\n]*\n).*?(# --- FI NAV ---)", lambda m: m.group(1) + "\n".join(nav) + "\n" + m.group(2), s, flags=re.S)
open(CONF, "w", encoding="utf-8").write(s)
print("docs/ preparada: %d RA" % len(RAS))
