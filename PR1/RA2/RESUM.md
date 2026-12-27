[C038 · Ciberseguretat i hacking ètic](../../README.md) > [Projecte 1 (PR1)](../../README.md#projecte-1-pr1) > [RA2 · Anàlisi de la seguretat](README.md)

# Hacking ètic · RA2 — Resum

**Analitza la seguretat aplicant les tècniques d'una possible amenaça**

## Regla d'or

Sense autorització escrita no hi ha hacking ètic. Totes les proves es fan només sobre les màquines pròpies i per la xarxa Host-Only. No s'escaneja mai la interfície Bridge de US1, la xarxa de l'aula ni màquines alienes.

## Màquines

Totes les màquines del PR1 són objectiu: US1–US4, WS1 i WC1, i s'audita des de UD1. De manera opcional, es pot fer servir Kali Linux com a auditor i Metasploitable 2 com a objectiu de pràctiques. Metasploitable 2 ha d'estar només a la Host-Only, mai amb NAT ni Bridge.

## Conceptes clau per apartat

| Apartat | Conceptes clau |
|---|---|
| [2.1 Introducció al hacking ètic](01-hacking-etic.md) | Definició; perfils white, black i grey hat; tipus de prova; fases de l'auditoria; Cyber Kill Chain i MITRE ATT&CK |
| [2.2.1 Codi Penal](02-codi-penal.md) | Arts. 197, 197 bis, 197 ter, 264, 264 bis i 264 ter: accés il·legal, interceptació, danys i eines |
| [2.2.2 Protecció de dades](03-proteccio-dades.md) | Principis del RGPD, LOPDGDD, encarregat del tractament, bretxes en 72 h, dades sensibles |
| [2.2.3 LSSI-CE](04-lssi-ce.md) | Àmbit, avís legal, galetes, comunicacions comercials, responsabilitat i sancions |
| [2.3 Riscos i límits de les dades](05-riscos-i-limits-dades.md) | Contracte, autorització i RoE; risc del tractament; situacions límit |
| [2.4 Protocols i auditories](06-protocols-i-auditories.md) | Protocols insegurs i les seves alternatives; com es comproven; ISO 27001, ENS, CIS, NIST SP 800-115; ISO 27701, NIST SP 800-53, COBIT i ITIL; seguretat física i lògica, activa i passiva |
| [2.5 Recollida d'informació](07-recollida-informacio.md) | OSINT (passiu) i escaneig (actiu); tipus d'escaneig de Nmap; estat dels ports; enumeració; discreció; mapa i taula de serveis |
| [2.6 Anàlisi de vulnerabilitats](08-analisi-vulnerabilitats.md) | CVE, CWE, NVD, CVSS 4.0, KEV i EPSS; Nessus i OpenVAS; falsos positius; troballes sense CVE |
| [2.7 Explotació](09-explotacio.md) | Exploit, payload, escalada de privilegis, PoC controlada; parelles atac → mitigació |
| [2.8 Informe](10-informe.md) | Resum executiu i informe tècnic; fitxes de troballes; pla de remediació; proves que es poden repetir |

## Per aprofundir

| | Activitat |
|---|---|
| E1 | Retest: aplicar 2–3 mitigacions del 2.7 i tornar a escanejar per comprovar que la troballa ha desaparegut |
| E2 | Associar les troballes a tàctiques i tècniques de MITRE ATT&CK i a la Cyber Kill Chain |
| E3 | Auditoria de bastionat amb Lynis a US1 i pla de securització prioritzat |
