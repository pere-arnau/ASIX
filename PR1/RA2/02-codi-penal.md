[C038 · Ciberseguretat i hacking ètic](../../README.md) > [Projecte 1 (PR1)](../../README.md#projecte-1-pr1) > [RA2 · Anàlisi de la seguretat](README.md)

[← 2.1 · Introducció al hacking ètic](01-hacking-etic.md) · [Índex de la RA2](README.md) · [2.2.2 · Protecció de dades (RGPD i LOPDGDD) →](03-proteccio-dades.md)

---

# 2.2 · Normativa vigent

Un auditor ha de conèixer tres lleis: el **Codi Penal**, que diu què és delicte; la normativa de **protecció de dades**, que diu com s'han de tractar les dades personals que trobi; i la **LSSI-CE**, que regula els serveis d'Internet que audita. Aquesta pàgina tracta la primera, i les dues següents tracten les altres.

# 2.2.1 · Codi Penal

## Per què li importa a un auditor

El Codi Penal espanyol (Llei orgànica 10/1995) castiga diverses conductes informàtiques. Moltes són exactament el que fa un auditor: entrar en un sistema, capturar trànsit o provar contrasenyes. L'única diferència entre una auditoria i un delicte és **l'autorització del propietari**. Per això cal saber quins articles hi ha i on és la línia.

## Els delictes que has de conèixer

**Descobriment i revelació de secrets (art. 197).** Castiga qui s'apodera de missatges, documents o dades personals d'una altra persona, o n'intercepta les comunicacions. Llegir el correu d'un company sense permís hi encaixaria.

**Accés il·legal a un sistema (art. 197 bis.1).** Castiga qui entra en un sistema informàtic, o hi deixa entrar algú, saltant-se les mesures de seguretat i sense autorització. També castiga qui s'hi queda contra la voluntat del titular. Entrar per SSH a la màquina d'un altre grup en seria un exemple.

**Interceptació de dades (art. 197 bis.2).** Castiga qui intercepta transmissions de dades que no són públiques, per exemple capturant el trànsit de la xarxa de l'aula amb Wireshark.

**Eines per cometre aquests delictes (art. 197 ter).** Castiga qui produeix, aconsegueix o facilita programes o contrasenyes **amb la finalitat** de cometre els delictes anteriors. La clau és la finalitat: tenir Nmap o Metasploit per auditar no és delicte.

**Responsabilitat de les empreses (art. 197 quinquies).** Una empresa també pot ser responsable penalment d'aquests delictes, per exemple si encarrega una prova il·legal.

**Danys informàtics (art. 264).** Castiga qui esborra, danya, altera o fa inaccessibles dades o programes d'altri sense autorització, quan el resultat és greu. Esborrar la zona DNS d'un altre grup en seria un cas.

**Obstaculitzar un sistema (art. 264 bis).** Castiga qui interromp o entorpeix greument el funcionament d'un sistema aliè. Una denegació de servei, o un escaneig tan agressiu que faci caure un servidor, hi poden encaixar.

**Eines per causar danys (art. 264 ter).** És l'equivalent del 197 ter per als delictes de danys.

**Estafa informàtica (art. 249).** Castiga qui manipula un sistema informàtic per aconseguir una transferència de diners no consentida. La reforma de la LO 14/2022 la va reordenar.

## On és la línia

```mermaid
flowchart TD
    A[Vull provar un sistema] --> B{Tinc autorització<br/>per escrit?}
    B -- No --> X[Delicte: art. 197 bis, 264...]
    B -- Sí --> C{És dins de<br/>l'abast pactat?}
    C -- No --> X
    C -- Sí --> D[Auditoria legal]
```

Fins i tot amb contracte, si surts de l'abast pactat tornes a estar exposat al Codi Penal. Al PR1, l'abast és la teva xarxa Host-Only: escanejar la interfície Bridge de US1 o el portàtil d'un company ja en quedaria fora.

---

[← 2.1 · Introducció al hacking ètic](01-hacking-etic.md) · [Índex de la RA2](README.md) · [2.2.2 · Protecció de dades (RGPD i LOPDGDD) →](03-proteccio-dades.md)
