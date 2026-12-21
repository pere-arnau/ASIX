[C038 · Ciberseguretat i hacking ètic](../../README.md) > [Projecte 1 (PR1)](../../README.md#projecte-1-pr1) > [RA2 · Anàlisi de la seguretat](README.md)

[← 2.8 · Informe i proposta de millora](10-informe.md) · [Índex de la RA2](README.md) · [Bibliografia →](12-bibliografia.md)

---

# Activitats opcionals

Propostes per aprofundir més enllà dels apartats anteriors.

## E1. Retest

Un **retest** és tornar a fer la prova després d'aplicar una correcció per comprovar que realment funciona. Tria dues o tres mitigacions de la taula del [2.7](09-explotacio.md), aplica-les i torna a escanejar amb la mateixa eina. Compara l'abans i el després, i comprova que el servei continua funcionant.

## E2. MITRE ATT&CK

**MITRE ATT&CK** és un catàleg de tàctiques (l'objectiu de l'atacant, com «accés a credencials») i tècniques (com ho fa, per exemple T1110 *Brute Force*). Associa cada troballa i la teva PoC a una tàctica i una tècnica, amb el seu identificador, i situa-les a la fase corresponent de la Cyber Kill Chain.

## E3. Auditoria de bastionat amb Lynis

El **bastionat** (*hardening*) és reduir la superfície d'atac d'un sistema. **Lynis** és una eina que revisa la configuració d'un Linux i dona un **índex d'enduriment** de 0 a 100. Executa `sudo lynis audit system` a US1, interpreta els avisos i suggeriments, aplica'n una part i torna a passar Lynis per veure com millora l'índex.

```mermaid
flowchart LR
    A[Lynis: índex inicial] --> B[Pla de securització<br/>prioritzat]
    B --> C[Aplicar canvis]
    C --> D[Lynis: índex final]
```

---

[← 2.8 · Informe i proposta de millora](10-informe.md) · [Índex de la RA2](README.md) · [Bibliografia →](12-bibliografia.md)
