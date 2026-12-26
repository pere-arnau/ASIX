# Minidiari conjunt M06 + C038 · PR2 (16 setmanes)

Versió del 26/12/2026

## Com està pensat

Dels 80 dies de classe del PR2, 24 (el 30 %) queden lliures perquè els grups treballin en el projecte: tots els dilluns i 8 dimarts. El dimarts 19 de gener hi ha l’examen. Les 78 h restants es reparteixen en 40 h de M06 i 38 h de C038, i cada dia és d’una sola assignatura, en trams de dies seguits.

Cada RA porta davant l’assignatura (M06 RA1, C038 RA1), perquè M06 i C038 numeren les RA per separat.

### Ús de cada franja

| Dia | Hores | Ús |
| --- | --- | --- |
| Dilluns | 1 h, última | **Treball lliure** de projecte, cada setmana. Hi passo pels grups i reviso la planificació setmanal. |
| Dimarts | 2 h, després del pati | Setmanes parells (S2 a S14): demo pràctica o taller, gravada. Setmanes senars i la S16: **treball lliure**. La S1 és l’examen. |
| Dimecres | 1 h, primera | Teoria amb diapositives. |
| Dijous | 2 h, primeres | Demo principal, que l’alumnat reprodueix. |
| Divendres | 1 h, primera | Demo curta, segona teoria o test del Moodle. |

Primer la teoria i després les demos. Tres excepcions, marcades com a **demo avançada**: Vagrant (S1), el túnel `ssh -L` (S3) i la sessió zero de PowerShell (S12), perquè el projecte les necessita abans.

### Lab de les demos

Les demos en directe dels dos mòduls es fan en un lab petit a VirtualBox, descrit a CONFIGURACIO\_XARXA\_DEMO\_PR2 (al repositori privat de C038, carpeta PR2): xarxa interna `lab-clients` 10.10.50.0/24 com a zona verda, `lab-hacklab` 10.10.66.0/24 per al Hack Lab, tallafoc IPFire, win-srv (DC de `lab.local`), win-client, kali, srv-linux i la Vagrant `sqli`. A classe es mostra la tècnica al lab i cada grup l’aplica a la seva zona. Tres excepcions: el Cisco va a GNS3, l’alta disponibilitat de M06 es mostra amb captures i la còpia de C038 RA1 e8 la fa la kali des de srv-linux, en lloc d’un TrueNAS. Les demos de C038 parteixen sempre de la instantània c038-base, amb l’adaptador 1 del tallafoc desconnectat (lab sense Internet), i ataquen només 10.10.50.0/24 i 10.10.66.0/24.

### Calendari

| Setm. | Dilluns | Fita | Dies lliures | M06 (h) | C038 (h) |
| --- | --- | --- | --- | --- | --- |
| 1 | 18 gen | 1 | Dl (Dm examen) | 3 | 1 |
| 2 | 25 gen | 1 | Dl | 1 | 5 |
| 3 | 1 feb | 1 | Dl, Dm | 4 | 0 |
| 4 | 8 feb | 1 | Dl | 2 | 4 |
| 5 | 15 feb | 1 | Dl, Dm | 4 | 0 |
| 6 | 22 feb | 2 | Dl | 2 | 4 |
| 7 | 1 març | 2 | Dl, Dm | 0 | 4 |
| 8 | 8 març | 2 | Dl | 4 | 2 |
| 9 | 15 març | 2 | Dl, Dm | 4 | 0 |
| 10 | 22 març | 2 | Dl | 2 | 4 |
| 11 | 29 març | 2 | Dl, Dm | 1 | 3 |
| 12 | 5 abr | 3 | Dl | 5 | 1 |
| 13 | 12 abr | 3 | Dl, Dm | 4 | 0 |
| 14 | 19 abr | 3 | Dl | 0 | 6 |
| 15 | 26 abr | 3 | Dl, Dm | 3 | 1 |
| 16 | 3 maig | 3 | Dl, Dm | 1 | 3 |
| Total |  |  | 24 dies | 40 | 38 |

Les dates són 16 setmanes seguides des del 18 de gener. Setmana Santa (final de març) i els festius les desplaçaran: quan tinguis el calendari 2026-27, cada setmana es mou sencera.

### Què es fa una sola vegada per als dos mòduls

| Contingut | Es fa a | Serveix també per a |
| --- | --- | --- |
| Vagrant nova per a la injecció SQL | M06, S1 dijous (M06 RA2 d.1, M06 RA7 g.2) | C038 RA2 b2, b4 (Demo 02) |
| Ètica i regla de l’abast | C038, S6 dimecres | M06, normes del laboratori d’atacs |
| Hack Lab i reconeixement amb `nmap -sV` | C038 RA2 Demo 07 i 03 (S6, S7) | M06 RA2 d.5 i i.3 |
| Ports i xifratge de Telnet, SSH, VNC, RDP | M06 RA4, S8 dimecres | C038 RA2 c8 |
| Sessió zero de PowerShell | M06, S12 dimarts | C038 |
| Windows Forms | M06 RA7, S13 dimecres | C038 RA2 Demo 10 part 3 (d2) |
| Detector del canvi de MAC amb `Get-NetNeighbor` | C038 RA2 Demo 10, S14 dimarts | M06 RA7 e.2 |
| Programar el detector amb `Register-ScheduledTask` | M06 RA7, S15 dijous | C038 RA2 d1 |
| Alta disponibilitat al Proxmox | M06 RA2, S15 dijous | C038 RA1, contingència, RTO i RPO (S15 divendres) |

Cal confirmar que les rúbriques accepten una mateixa evidència per a les dues files.

## Fita 1 · setmanes 1–5 · AD, impressió i injecció SQL

M06 hi té 14 h i C038 10 h. C038 concentra la injecció SQL a la setmana 2 i tanca amb el PTES i la sessió zero de Kali a la setmana 4.

### Setmana 1 · 18 de gener · Arrencada

| Dia | Mòdul | Què explicar | Material |
| --- | --- | --- | --- |
| Dl | Lliure | Treball de projecte: formar grups i obrir l’eina de planificació. | Esquema PR2.1 |
| Dm | — | Examen (19 de gener). |  |
| Dc | M06 | 15 min: presentació del PR2 i de la fita 1. Teoria M06 RA1: GPO, ordre d’aplicació (local, lloc, domini, UO), herència i per què un canvi no arriba a l’instant (a.1). | PR2\_M06\_RA1\_Presentacio\_resum |
| Dj | M06 | Hora 1: demo M06 RA1, UO, grups i usuaris del PR2 i una GPO enllaçada; `gpupdate /force` i `gpresult /r` (b.1, i.1). Hora 2: **demo avançada** de Vagrant, la màquina `sqli` del lab (10.10.50.30) per a la injecció SQL i `vagrant up sqli > vagrant1.txt 2>&1` (M06 RA2 d.1, M06 RA7 g.2). | Guia M06 RA1, i.1; demos 03 i 04 de M06 RA2 del PR1 |
| Dv | C038 | Presentació de C038 al PR2: rúbrica, fites, regla de l’abast. Teoria C038 RA2: atacs a aplicacions web i injecció SQL a la capa 7. | PR2\_C038\_RA2\_Presentacio\_resum |

### Setmana 2 · 25 de gener · Injecció SQL

| Dia | Mòdul | Què explicar | Material |
| --- | --- | --- | --- |
| Dl | Lliure | Treball de projecte. Revisar que tothom té WebGoat a UD1 i la Vagrant nova. |  |
| Dm | C038 | C038 RA2 Demo 01 · Injecció SQL a WebGoat, al Docker de srv-linux, amb túnel SSH des de kali i navegant a localhost:8080 (b1). Els grups ho fan alhora al WebGoat de UD1. | PR2\_C038\_RA2\_Demo\_01 |
| Dc | C038 | Teoria C038 RA2: com arriba una entrada del formulari a la BBDD, registres del servidor web i de MariaDB, i la defensa (consultes preparades, validació, mínims privilegis). | PR2\_C038\_RA2\_Presentacio\_resum |
| Dj | C038 | C038 RA2 Demo 02 sencera: formulari login.php vulnerable a la màquina sqli (10.10.50.30), navegant des de win-client o kali, i efecte a la BBDD botiga (b2), rastre als registres amb `> fitxer.txt 2>&1` (b4) i formulari de sqli corregit amb les mateixes proves fallant (b3). Els grups ho repeteixen a la Vagrant nova del portàtil. | PR2\_C038\_RA2\_Demo\_02 |
| Dv | M06 | Teoria M06 RA5 S1 i S2: aparell ≠ cua ≠ compartida ≠ publicada ≠ protegida; per què un servidor d’impressió; CUPS (a.1, e.1). | PR2\_M06\_RA5\_Presentacio\_resum, blocs 1 i 2 |

### Setmana 3 · 1 de febrer · Impressió a Windows

| Dia | Mòdul | Què explicar | Material |
| --- | --- | --- | --- |
| Dl, Dm | Lliure | Treball de projecte: acabar les evidències de C038 RA2 b1 a b4. |  |
| Dc | M06 | Teoria M06 RA5 S3 i S4: IPP, SMB, LPD, eines gràfiques; ports 9100, 515, 631 i 445 (h.1, h.2, c.1, b.1). | PR2\_M06\_RA5\_Presentacio\_resum, blocs 3 i 4 |
| Dj | M06 | Demo M06 RA5 S1: WS1 servidor d’impressió, cua protegida amb grup, PDF compartida i publicada a l’AD (e.1, e.2), i desplegada per GPO (M06 RA1 d.2, e.1). | M06 RA5 Demo 1 i 2; guia M06 RA5, apartat 14 |
| Dv | M06 | **Demo avançada** M06 RA4: `ssh -L` cap a la BBDD (activitat 13). Només el com; el perquè arriba a la S8. | Demo 03 de M06 RA4 del PR1 |

### Setmana 4 · 8 de febrer · CUPS i pentest

| Dia | Mòdul | Què explicar | Material |
| --- | --- | --- | --- |
| Dl | Lliure | Treball de projecte. |  |
| Dm | M06 | Demo M06 RA5: CUPS a US1 i client Linux (d.1, a.2), compartició creuada Linux ↔ Windows i gestió de cues (h.1, h.2, g.1). | M06 RA5 Demo 3, 4 i 5 |
| Dc | C038 | Teoria C038 RA2, bloc general: fases del pentest (PTES) i mapa d’atacs per capa OSI (introdueix la taula c7). | PR2\_C038\_RA2\_Presentacio\_resum |
| Dj | C038 | Sessió zero de Linux/Kali (guió de 2 h), sobre la kali del lab. | Guió sessió zero Kali |
| Dv | C038 | Com es documenta una evidència (captura, diff abans/després, registre amb hora i origen) i què ha de tenir el lliurament de la fita 1. |  |

### Setmana 5 · 15 de febrer · Tancament de la fita 1

| Dia | Mòdul | Què explicar | Material |
| --- | --- | --- | --- |
| Dl, Dm | Lliure | Treball de projecte: memòria de la fita 1. |  |
| Dc | M06 | Teoria curta M06 RA6: connectivitat per capes (cable, IP, ruta, ACL, tallafocs) i per què el ping pot fallar (c.1). | PR2\_M06\_RA6\_Presentacio\_resum |
| Dj | M06 | Hora 1: connectivitat entre grups amb `ping`, `traceroute` i `Test-NetConnection` com a evidència (M06 RA6 c.1). Hora 2: documentar CUPS i les 3 configuracions de Windows (M06 RA5 i.1, i.2; M06 RA1 j.1; M06 RA6 h.1). | M06 RA5 Demo 6 |
| Dv | M06 | Test M06 RA5 al Moodle. Lliurament de la fita 1. | Test M06 RA5 (GIFT) |

## Fita 2 · setmanes 6–11 · Atacs a la xarxa, accés remot, processos i forense

C038 hi té 17 h i M06 13 h. Hi ha tres trams llargs: C038 de la S6 al dimarts de la S8 (atacs a la xarxa), M06 del dimecres de la S8 al dimarts de la S10 (accés remot i processos) i C038 al final (forense). Els grups munten les zones del pfSense en el treball lliure de la S6, abans de la C038 RA2 Demo 03.

### Setmana 6 · 22 de febrer · Explotació

| Dia | Mòdul | Què explicar | Material |
| --- | --- | --- | --- |
| Dl | Lliure | Treball de projecte: document d’abast actualitzat amb les zones del PR2 i zones del pfSense. | Esquema PR2.2 |
| Dm | M06 | Presentació de la fita 2 (pfSense, zones verda, taronja i blava). Demo curta: instal·lar servidors SSH on no n’hi ha (M06 RA4 d.2) i serveis de xarxa en VM al núvol, a Isard (M06 RA2 d.4). | Demo 11 de M06 RA2 del PR1 |
| Dc | C038 | Teoria C038 RA2: explotació (vulnerabilitat, exploit, payload, Metasploit), CVE i CVSS, reconeixement. Ètica i regla de l’abast: només víctimes pròpies, sense Internet ni NAT. | PR2\_C038\_RA2\_Presentacio\_resum |
| Dj | C038 | C038 RA2 Demo 07 · Hack Lab: kali contra msf2 (10.10.66.81), sola a lab-hacklab (c6); Metasploitable 3 i els Windows antics els afegeix cada grup al seu Hack Lab. Classificar una vulnerabilitat de msf2 amb CVE i CVSS (c2). Compta per a M06 RA2 d.5. | PR2\_C038\_RA2\_Demo\_07 |
| Dv | C038 | Teoria C038 RA2, capa 2: ARP, home al mig, port security, inspecció ARP; atacs a switches i routers. | PR2\_C038\_RA2\_Presentacio\_resum |

### Setmana 7 · 1 de març · Reconeixement i Cisco

| Dia | Mòdul | Què explicar | Material |
| --- | --- | --- | --- |
| Dl, Dm | Lliure | Treball de projecte: Hack Lab i Kali-Verda creada amb instantània. |  |
| Dc | C038 | Teoria C038 RA2, DNS: com resol un client, falsificació, DNSSEC i DoT. | PR2\_C038\_RA2\_Presentacio\_resum |
| Dj | C038 | C038 RA2 Demo 03 · Reconeixement de lab-clients des de kali, amb srv-linux d’objectiu i `nmap -sV`, inventari contrastat amb l’esquema (c1, c2). Els grups ho fan a la seva zona verda. Serveix per a M06 RA2 i.3. | PR2\_C038\_RA2\_Demo\_03 |
| Dv | C038 | C038 RA2 Demo 06 · Cisco de GNS3 (10.10.50.253) sense protecció i amb protecció, atacat des de kali (c5); els grups ho fan amb el seu Cisco 2960. | PR2\_C038\_RA2\_Demo\_06 |

### Setmana 8 · 8 de març · Capa 2 i accés remot

| Dia | Mòdul | Què explicar | Material |
| --- | --- | --- | --- |
| Dl | Lliure | Treball de projecte. |  |
| Dm | C038 | C038 RA2 Demo 04 · Enverinament ARP de kali contra srv-linux suplantant el tallafoc 10.10.50.254, i defensa (c3). Abans, ip -br a a kali i srv-linux (la targeta del lab és eth1). Última mitja hora: C038 RA2 Demo 08, protocols en clar al `.pcap` capturat (c8). | PR2\_C038\_RA2\_Demo\_04 i 08 |
| Dc | M06 | Teoria M06 RA4: SSH, VNC i RDP; ports, què comparteix cadascun, quins van xifrats i per què cal obrir ports al tallafocs (a.1, h.1). | PR2\_M06\_RA4\_Presentacio\_resum |
| Dj | M06 | Demo M06 RA4: SSH des del Windows físic a l’Ubuntu Desktop del Proxmox, amb contrasenya i amb clau (a.2, a.3); comptes per a l’accés remot i administradors addicionals (f.1, f.2). | Demos 01, 02 i 07 de M06 RA4 del PR1 |
| Dv | M06 | Teoria M06 RA2: procés, fil, estats, prioritats, dimonis, arrencada amb systemd; com `/proc`, `/etc/passwd`, SUID i els logs delaten el sistema (e.1); què és una tasca programada. | PR2\_M06\_RA2\_Presentacio\_resum |

### Setmana 9 · 15 de març · Processos i recursos compartits

| Dia | Mòdul | Què explicar | Material |
| --- | --- | --- | --- |
| Dl, Dm | Lliure | Treball de projecte: atacs de capa 2 i `.pcap` desats (C038 RA2). |  |
| Dc | M06 | Demo curta M06 RA3: programar tasques amb `cron`. | Demo 01 de M06 RA3 del PR1 |
| Dj | M06 | Demo M06 RA2: `ps`, `top`, `kill`, `nice`, `systemctl`, `systemd-analyze` i l’equivalent a Windows; arrencar i comprovar serveis a Vagrant i al Proxmox (d.1, d.2, g.1, g.2) i documentar la relació entre serveis (i.1, i.2). | Demos 01, 02 i 09 de M06 RA2 del PR1 |
| Dv | M06 | Teoria curta M06 RA6 (SMB, NFS, iSCSI només teoria) i demo: carpeta compartida Windows ↔ Linux (d.1, f.1). L’NFS del TrueNAS el fan els grups amb la demo del PR1. | Demo 01 de M06 RA6 del PR1 |

### Setmana 10 · 22 de març · Escriptori remot i forense

| Dia | Mòdul | Què explicar | Material |
| --- | --- | --- | --- |
| Dl | Lliure | Treball de projecte. |  |
| Dm | M06 | Demo M06 RA4: port forward al pfSense, escriptori de l’Ubuntu Desktop (vino) i xrdp; connexió des de Windows amb VNC i RDP (c.1, d.1, e.1, g.1). |  |
| Dc | C038 | Teoria C038 RA1, bloc 1: resposta a incidents, evidències, hash, cadena de custòdia, anàlisi forense, línia temporal. | PR2\_C038\_RA1\_Presentacio\_resum |
| Dj | C038 | C038 RA1 Demo 01 i 02 · Evidències amb cadena de custòdia i anàlisi forense amb línia temporal (e1, e2, e3): repeteixo l’atac de C038 RA2 c3 contra srv-linux i hi entro des de kali amb l’usuari profe. Tancament amb l’origen de l’atac, la kali 10.10.50.5, i el cas fictici de ciberassetjament (C038 RA1 Demo 03, e4). Als grups, un membre ataca i un altre investiga. | PR2\_C038\_RA1\_Demo\_01, 02 i 03 |
| Dv | C038 | C038 RA2 Demo 05 · Falsificació DNS contra win-client, que durant la demo fa servir srv-linux (10.10.50.10) com a DNS en lloc de win-srv; en acabar es torna a posar (c4). | PR2\_C038\_RA2\_Demo\_05 |

### Setmana 11 · 29 de març · Ciberintel·ligència i tancament de la fita 2

| Dia | Mòdul | Què explicar | Material |
| --- | --- | --- | --- |
| Dl, Dm | Lliure | Treball de projecte: memòria de la fita 2, mapa d’atacs per capa (C038 RA2 c7) i carpeta d’evidències amb hashes. |  |
| Dc | C038 | Teoria C038 RA1, bloc 2: ciberintel·ligència, indicadors de compromís, fonts obertes; web no indexada (només teoria, entra al test). | PR2\_C038\_RA1\_Presentacio\_resum |
| Dj | C038 | C038 RA1 Demo 04 · Ciberintel·ligència (e5, e6), 1 h. C038 RA2 Demo 09 · Informe PTES (c9) i C038 RA1 Demo 05 · Informe de l’incident (e7), 1 h junts. | Demos corresponents |
| Dv | M06 | 15 min de repàs de M06 RA4 i RA2, i tests de M06 RA4, RA2 i RA6 al Moodle. Lliurament de la fita 2. | Tests M06 RA4, RA2 i RA6 |

## Fita 3 · setmanes 12–16 · PowerShell, detecció, retest i contingència

M06 hi té 13 h i C038 11 h. M06 ensenya PowerShell i Windows Forms una sola vegada (S12 i S13) i C038 els fa servir tota la S14 per al detector, el retest i el frontend. Els guions propis de M06 RA7 (e.5, i.1) es fan en el treball lliure.

### Setmana 12 · 5 d’abril · PowerShell des de zero

| Dia | Mòdul | Què explicar | Material |
| --- | --- | --- | --- |
| Dl | Lliure | Treball de projecte. | Esquema PR2.3 |
| Dm | M06 | Presentació de la fita 3 i de les eines PowerShell de M06 i C038. **Demo avançada**: sessió zero de PowerShell (ExecutionPolicy, editor, PowerShell 7, primers cmdlets). | Guió sessió zero PowerShell; xuletes del PR1 de M06 |
| Dc | M06 | Teoria M06 RA7: per què PowerShell, objectes i no text, cmdlets verb-substantiu, àlies, `Get-Help` i `Get-Command` (h.1). | PR2\_M06\_RA7\_Presentacio\_resum |
| Dj | M06 | Demo M06 RA7: variables, `if`, `foreach`, funcions i pipeline amb un script petit, citant la documentació oficial (a.1). Última mitja hora: llegir un script de la PowerShell Gallery (c.1). |  |
| Dv | C038 | Teoria C038 RA2: detecció (IDS/IPS, Snort, monitoratge) i com es detecta l’ARP spoofing, la MAC del gateway que canvia. | PR2\_C038\_RA2\_Presentacio\_resum |

### Setmana 13 · 12 d’abril · Windows Forms i Active Directory

| Dia | Mòdul | Què explicar | Material |
| --- | --- | --- | --- |
| Dl, Dm | Lliure | Treball de projecte: laboratori PowerShell al Windows client i defenses de cada grup. |  |
| Dc | M06 | Teoria M06 RA7: Windows Forms (formulari, controls, esdeveniments), separar lògica i interfície; el mòdul ActiveDirectory i la delegació d’una UO. | PR2\_M06\_RA7\_Presentacio\_resum |
| Dj | M06 | Demo M06 RA7: frontend a un script de consola (d.1), eina per passar la xarxa de pública a privada amb `Set-NetConnectionProfile` (e.1) i finestra amb barres de desplaçament amb dades del sistema (e.4). |  |
| Dv | M06 | Demo M06 RA7: alta d’usuaris a l’AD amb una finestra de Windows Forms, executada per un usuari delegat (e.3). |  |

### Setmana 14 · 19 d’abril · Detector i retest (C038 tota la setmana)

| Dia | Mòdul | Què explicar | Material |
| --- | --- | --- | --- |
| Dl | Lliure | Treball de projecte. |  |
| Dm | C038 | C038 RA2 Demo 10, part 1 · Detector PowerShell del canvi de MAC del gateway, a win-client, amb `Get-NetNeighbor` (d1). Compta per a M06 RA7 e.2. | PR2\_C038\_RA2\_Demo\_10 |
| Dc | C038 | Teoria C038 RA2: metodologia del retest (mateixa prova, mateixa ubicació, taula abans/després) i repàs de les defenses (pfSense, IPFire, ACL, VLAN, Snort). | PR2\_C038\_RA2\_Presentacio\_resum |
| Dj | C038 | C038 RA2 Demo 11 · Retest de b2 (formulari corregit de sqli) i c3 (srv-linux i win-client amb ARP estàtica), amb el detector en marxa: l’atac de c3 s’apunta a win-client perquè el detector només veu la seva taula ARP (Demo 10, part 2, d1; d3). Si queda temps, c4 (DNS fixat) i c5 (Cisco de GNS3 amb port security i SSH); els grups els fan en treball lliure. | PR2\_C038\_RA2\_Demo\_11 |
| Dv | C038 | C038 RA2 Demo 10, part 3 · Frontend d’escaneig amb Windows Forms i `dades_asix2_GrupX.txt`, contrastat amb l’inventari de c1 (d2). | PR2\_C038\_RA2\_Demo\_10 |

### Setmana 15 · 26 d’abril · Automatitzar i alta disponibilitat

| Dia | Mòdul | Què explicar | Material |
| --- | --- | --- | --- |
| Dl, Dm | Lliure | Treball de projecte: retest de C038 RA2 c4 i c5, guió propi de M06 RA7 (e.5). |  |
| Dc | M06 | Teoria M06 RA7 i RA3: versió no interactiva d’un script, Programador de tasques (f.1), implantar guions a Linux i Windows (g.1) i com es documenta un guió (i.1). | PR2\_M06\_RA7\_Presentacio\_resum; Demo 02 de M06 RA3 del PR1 |
| Dj | M06 | Hora 1: programar el detector de C038 amb `Register-ScheduledTask` i implantar un guió a Linux (M06 RA7 f.1, g.1). Hora 2: alta disponibilitat al Proxmox amb captures (a VirtualBox no es pot), migrar una VM i veure que el servei continua (M06 RA2 d.3, g.3). |  |
| Dv | C038 | Teoria C038 RA1, bloc 3: pla de contingència, resiliència, RTO i RPO, regla 3-2-1-1-0, a partir de la migració vista a M06. | PR2\_C038\_RA1\_Presentacio\_resum |

### Setmana 16 · 3 de maig · Tests i tancament

| Dia | Mòdul | Què explicar | Material |
| --- | --- | --- | --- |
| Dl, Dm | Lliure | Treball de projecte: pla de contingència, memòria final i guions propis. |  |
| Dc | C038 | Test de C038 RA2 (30 preguntes, Moodle). | Test C038 RA2 |
| Dj | C038 | C038 RA1 Demo 06 · Pla de contingència: kali fa una còpia immutable de srv-linux (model pull, chattr +i), s’esborra una dada i es restaura dins del RTO (e8). Als grups, aquest paper el fa el TrueNAS. 1 h. Test de C038 RA1, 1 h. | PR2\_C038\_RA1\_Demo\_06; test C038 RA1 |
| Dv | M06 | Test M06 RA7 al Moodle. Tancament del PR2. | Test M06 RA7 |

## Què s’ha tret i supòsits

- **Dies lliures.** Tots els dilluns (16) i els dimarts de les setmanes 3, 5, 7, 9, 11, 13, 15 i 16 (8): 24 de 80 dies, el 30 %. Els dimarts lliures cauen just abans dels tancaments de fita i de les setmanes amb més pràctica.
- **Controls.** Ja no tenen hora pròpia: la revisió de la planificació i de les evidències es fa mentre els grups treballen el dilluns.
- **Què passa al treball lliure.** Laboratoris de repàs, retest de C038 RA2 c4 i c5, NFS del TrueNAS, guions propis de M06 RA7 i redacció de memòries i informes. Cal que cada demo tingui el PDF a `demos/` per poder-la seguir sols.
- **Què s’ha ajuntat.** Les tres parts de la C038 RA2 Demo 02 en un sol dijous, les C038 RA1 Demo 01, 02 i 03 en un altre, la teoria de Windows Forms amb la del mòdul AD (M06 RA7), i la teoria d’automatització amb la de documentar guions.
- **Fronteres de fita 5 + 6 + 5**, igual que al minidiari de M06.
- **Sense setmana de reserva.** Si cau un festiu, el primer que es pot convertir en hora de classe és el dimarts lliure més proper.
- **Calendari.** Les dates suposen 16 setmanes seguides des del 18 de gener; Setmana Santa i els festius 2026-27 encara no hi són.
- **Rúbriques.** Pendent decidir si la M06 RA3 té files pròpies al PR2, i confirmar que les demos compartides valen per a les dues rúbriques.

* **Material de C038.** Les 17 demos (v1.2) i les dues presentacions resum ja són al repositori privat de C038.
* **Capçaleres de les demos de C038.** La RA2 Demo 01 diu «setmana 2, dimarts», la RA1 Demo 04 «setmanes 10 i 11» i la RA1 Demo 06 «setmana 15–16». Mana aquest diari.

### Abans de la setmana 1: preparar i assajar el lab de C038

- [ ] Instantània c038-base a totes les màquines: srv-linux i sqli amb porta d’enllaç 10.10.50.254 i sense NAT, usuari profe a srv-linux, msf2 amb 10.10.66.81 a mà.
- [ ] Comprovar que `ip route | grep default` dona una sola línia, via 10.10.50.254.
- [ ] login.php i la taula usuaris de la BBDD botiga a sqli (Demos 02 i 11).
- [ ] Imatge webgoat/webgoat descarregada a srv-linux (Demo 01).
- [ ] Zona DNS de srv-linux al BIND9 (Demo 05).
- [ ] Cisco IOSv o IOU a GNS3 enllaçat a lab-clients (Demos 06 i 11).
- [ ] Assajar cada demo de punta a punta abans de la seva setmana.
