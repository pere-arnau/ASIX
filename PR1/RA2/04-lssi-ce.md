[C038 · Ciberseguretat i hacking ètic](../../README.md) > [Projecte 1 (PR1)](../../README.md#projecte-1-pr1) > [RA2 · Anàlisi de la seguretat](README.md)

[← 2.2.2 · Protecció de dades (RGPD i LOPDGDD)](03-proteccio-dades.md) · [Índex de la RA2](README.md) · [2.3 · Riscos i límits de la utilització de dades →](05-riscos-i-limits-dades.md)

---

# 2.2.3 · LSSI-CE

## Què és

La **Llei 34/2002 de serveis de la societat de la informació i de comerç electrònic (LSSI-CE)** regula les activitats econòmiques que es fan per Internet. S'aplica als **prestadors de serveis de la societat de la informació**: qualsevol servei que es presta a distància, per mitjans electrònics i normalment a canvi de diners. Hi entren les botigues en línia, els serveis d'allotjament i les webs amb publicitat. Una web personal sense cap activitat econòmica en queda fora.

No és una llei de ciberseguretat, però quan audites una web convé saber quines obligacions té, perquè una fallada de seguretat les pot fer incomplir.

## Les obligacions principals

**Informació del titular (art. 10).** La web ha de mostrar en tot moment qui hi ha al darrere: nom o raó social, domicili, correu electrònic, NIF i, si escau, les dades del registre mercantil. Normalment ho trobaràs a l'**avís legal**.

**Responsabilitat dels intermediaris (arts. 13–17).** Els serveis que allotgen o enllacen continguts d'altres persones no en són responsables mentre no sàpiguen que són il·lícits. Quan ho saben, els han de retirar ràpidament.

**Comunicacions comercials (arts. 19–22).** No es pot enviar publicitat per correu electrònic a qui no ho ha demanat o autoritzat abans (art. 21). Per això els formularis no poden tenir la casella de «vull rebre ofertes» marcada per defecte, i donar-se de baixa ha de ser fàcil.

**Galetes (art. 22.2).** Abans d'instal·lar galetes que no són imprescindibles per al funcionament de la web (les de publicitat o d'analítica), cal informar l'usuari i obtenir-ne el consentiment. D'aquí venen els avisos de galetes.

**Contractació electrònica (arts. 23–29).** Els contractes fets per Internet són vàlids. La web ha d'explicar els passos del procés de compra i confirmar-la després.

**Sancions (arts. 38–40).** Les infraccions es classifiquen en lleus, greus i molt greus. Les molt greus es poden castigar amb fins a 600.000 euros.

## La relació amb la seguretat

Imagina que un atacant entra a la web d'una botiga i hi injecta publicitat, o fa servir el servidor per enviar correu brossa. Qui en respon davant la llei és el titular de la web. Si un formulari envia les dades sense xifrar i algú les intercepta, a més, també s'incompleix el RGPD. Per això, revisar la seguretat d'una web també protegeix el compliment legal.

## Al PR1

Pots revisar les webs del projecte (l'Apache d'US1, la web del domini de tercer nivell o la de l'EC2) com si fossin d'una empresa. Comprova si tenen avís legal, política de galetes i un formulari de contacte correcte.

---

[← 2.2.2 · Protecció de dades (RGPD i LOPDGDD)](03-proteccio-dades.md) · [Índex de la RA2](README.md) · [2.3 · Riscos i límits de la utilització de dades →](05-riscos-i-limits-dades.md)
