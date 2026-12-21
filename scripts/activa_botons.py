#!/usr/bin/env python3
"""Activa els botons de la portada que tenen data d'obertura.

A web/index.md, un botó deshabilitat amb `data-branca` i `data-obre` (AAAA-MM-DD)
es converteix en un enllaç a <branca>/ quan arriba aquella data (hora de Barcelona),
sempre que la branca s'hagi construït (existeix site/<branca>/index.html).
Si la data ha arribat però la branca no existeix, el botó es queda deshabilitat i
s'avisa al registre de la construcció.
Ús (després de construir): python3 scripts/activa_botons.py site
Per provar-ho en local amb una altra data: AVUI=2027-01-18 bash scripts/construeix_tot.sh
"""
import datetime, html, os, pathlib, re, sys
from zoneinfo import ZoneInfo

arrel = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "site")
avui = (datetime.date.fromisoformat(os.environ["AVUI"]) if os.environ.get("AVUI")
        else datetime.datetime.now(ZoneInfo("Europe/Madrid")).date())
portada = arrel / "index.html"
text = portada.read_text(encoding="utf-8")

BOTO = re.compile(r'<span class="boto-projecte deshabilitat"(?P<attrs>[^>]*)>(?P<cos>.*?)</span>\s*</span>', re.S)


def attr(attrs, nom):
    m = re.search(r'%s="([^"]*)"' % nom, attrs)
    return html.unescape(m.group(1)) if m else None


def substitueix(m):
    attrs = m.group("attrs")
    branca, obre, etiqueta = attr(attrs, "data-branca"), attr(attrs, "data-obre"), attr(attrs, "data-etiqueta")
    if not (branca and obre):
        return m.group(0)
    if avui < datetime.date.fromisoformat(obre):
        print("%s: s'obrirà el %s" % (branca, obre))
        return m.group(0)
    if not (arrel / branca / "index.html").exists():
        print("AVÍS: %s s'havia d'obrir el %s però la branca no s'ha construït; el botó continua deshabilitat" % (branca, obre))
        return m.group(0)
    cos = re.sub(r"<span>.*?$", "", m.group("cos"), flags=re.S)
    print("%s: botó activat" % branca)
    return '<a class="boto-projecte" href="%s/">%s<span>%s</span>\n  </a>' % (
        html.escape(branca), cos, html.escape(etiqueta or ""))


nou = BOTO.sub(substitueix, text)
if nou != text:
    portada.write_text(nou, encoding="utf-8")
