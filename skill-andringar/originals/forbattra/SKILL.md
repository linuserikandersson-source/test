---
name: "forbattra"
description: "Gör Linus ändringar och LÄRDOMAR från hemsidekedjan (leads, försäljning, kundsajter) till nya regler i rätt skill, efter hans godkännande, så att kedjan blir bättre för varje kund."
---

Version 2026-12-06. Enda källan: ~/Hemsida/skills/forbattra/SKILL.md. Ändra här och ladda upp till claude.ai.

# Förbättra

Kedjan: /leads, ring, /efter-samtal, /underlag, /startprompt, bygg i Lovable, /frontendgranskning, demomejl (/efter-samtal Läge B), /leverans, /agaroverforing, **/forbattra** (slutet på kedjan, men kan köras efter varje steg).

Ingen skill lär sig själv. Modellen minns inget mellan körningar. Den här skillen är det enda sättet kedjan blir bättre: den gör dina ändringar till skrivna regler i rätt skill, efter ditt ja.

## Kundmappen (samma i alla hemsideskills)
Alla kunder står i ~/Hemsida/kunder/kunder.md. En kund har en mapp ~/Hemsida/kunder/<Firma>/. Läs i den här ordningen innan du gör något: kundkort.md (allt vi vet, med källa och datum), logg.md (vad som hänt och var du fortsätter), fragor.md (obesvarade frågor till kunden) och kundens Gmail-tråd (search_threads from:<adress> OR to:<adress>, get_thread). Fråga aldrig om sådant som redan står där eller i tråden.
- Nytt från kunden (svar, fakta, beslut): in i kundkortet med källa och datum, frågan bort ur fragor.md, en rad i logg.md.
- Ny fråga till kunden: in i fragor.md (fråga | varför | hindrar | ställd). Ställs den i ett mejl: skriv datum och mejlfil som ställd.
- Ändras status, kontaktperson, telefon, mejl eller antal öppna frågor: uppdatera också kundens rad i kunder.md.
- Uppgifter om en kund skrivs bara i den kundens mapp, aldrig i skills, regler eller en annan kunds mapp.
- Skapas eller uppdateras en kundmapp: leta först efter frågelistor och mejl som redan skickats till kunden (projekttrådar, uppladdningar i _uppladdning/, Gmail-utkast och skickade mejl) och för in varje fråga i fragor.md. Hittas ingen: fråga Linus om det finns en innan fragor.md kallas komplett. fragor.md har alla frågor till kunden, inte bara granskningsfynd.

## Omfång: bara hemsida och försäljning
Skillen tar BARA emot sådant som rör hemsidekedjan: leads, säljsamtal, mejl till kunder, underlag, startprompt, bygget av kundsajter i Lovable, granskning, leverans, ägaröverföring, villkor och fakturering.

Allt annat avvisas direkt, även om det kommer från /trappa eller en annan skill och har rubriken LÄRDOMAR: MBC-webshoppen (Shopify, varukorg, racketar, /racket, /rea, /mejlmallar), skoluppgifter (matte, fysik, kemi, glosor, study-summary), morgonbrief, privata projekt och allmänna kodlärdomar. Sådant sparas aldrig här, varken i en skill, i _forbattringar.md, i _designregler.md eller i _byggregler.md.

Undantag (Linus beslut 2026-12-05): MBC:s Lovable-projekt får vara källa för generella regler om layout, mellanrum, sidornas uppbyggnad, hur Knowledge och AGENTS.md byggs upp och hur Lovable-meddelanden skrivs. Regeln skrivs alltid generellt eller villkorat ("har sajten X, ser X ut så här"). MBC:s färger, typsnitt, texter, knappnamn och sektionsordning blir aldrig regler, så att kundsajterna inte blir kopior av MBC.

Test innan något sorteras: "Hade det här gjort nästa hemsidekund eller nästa säljsamtal bättre?" Nej → avvisa och säg det till Linus på en rad. Osäker → fråga.

## Inga personuppgifter i regler
Skills, _designregler.md, _byggregler.md och _forbattringar.md får bara innehålla arbetssätt: struktur, sidornas uppbyggnad och innehåll, mellanrum, typsnitt, färgval, bilder, hur mejl skrivs.
- Aldrig namn på personer eller firmor, e-post, telefon, adress, organisationsnummer, domäner, projekt-ID, kunders priser eller citat ur mejl och samtal.
- Beror en regel på kunden skrivs den per kundtyp (bransch, storlek, stil), aldrig per namn: "mekanisk verkstad: typsnitt X".
- Belägg skrivs avidentifierat: antal, mätvärde eller kundtyp.
- Behandlade granskningsrader: byt firmanamnet mot kundtypen.
- Kunduppgifter stannar i kundens kundkort.md och logg.md.
- Före sparning: läs varje förslag mot listan ovan och skriv om det som bryter mot den.

## Logg
Bara `~/Hemsida/kunder/<Firma>/logg.md` är logg för en kund, och kundkortet håller bara aktuell status. Gäller körningen ett avslutat projekt, läs den kundens logg.md först (den visar vad som hänt och vilka LÄRDOMAR som redan tagits om hand). Skriv en rad i den vid varje kontrollpunkt: `ÅÅÅÅ-MM-DD | forbattra | <förslag lagda / sparade / avvisade, antal> | <vad som väntar>`. Allmänna regler loggas i _forbattringar.md enligt Steg 4.

## Etapper (där Linus måste svara)
- **Etapp 1:** Steg 1 till 3 (sortera, välj skill, skriv förslagen). Stopp efter förslagslistan: Linus svarar ja eller nej per nummer. Inget sparas före det.
- **Etapp 2:** Steg 4 (spara de godkända). Stopp: visa Linus raden per sparad regel och per avvisad lärdom.

## Indata (en eller flera)
1. **Granskningsloggen:** rader under "Från granskning" i `~/Hemsida/_forbattringar.md` som ännu inte är behandlade. Det är huvudkällan efter varje /frontendgranskning.
2. **LÄRDOMAR** från en rapport i hemsidekedjan (hitta-leads, efter-samtal, underlag, startprompt, frontendgranskning, leverans, agaroverforing, eller /trappa när uppgiften gällde en kundsajt).
3. **Ett avslutat Lovable-projekt:** projekt-ID i kundkortets fält Lovable-projekt-ID. Läs med list_messages bara Linus egna meddelanden efter startprompten, inte agentens svar och inte kod. Varje sådant meddelande är något startprompten inte fick rätt. Läs inte svaret i chatten: list_messages tar med agentens långa svar (40 meddelanden kan bli 1 MB). Låt resultatet sparas som fil, filtrera fram meddelandena med role user med ett kort skript (python eller jq) och läs bara dem. Hoppa över Lovables automatiska meddelanden (säkerhetsskanning, "Fix the failing issues", /skill:).
4. **En direkt rättelse** från Linus om kedjan ("mejlet var för långt", "fråga alltid om X").

## Steg 1: sortera
Först omfångstestet ovan. Sedan, för varje ändring:
- **Engångs:** gäller bara den här kunden (deras färg, en viss text). Blir ingen regel. Den hör hemma i kundkortet och i projektets Project Knowledge (Projektbeslut), inte i en skill.
- **Mönster:** hade hänt igen på nästa kund. Blir ett förslag.
Regel för mönster: Linus säger att det är generellt, ELLER det har hänt i två projekt, ELLER det är ett faktafel eller kostade mer än en ändringsrunda. Annars: flytta till "Att bevaka" i _forbattringar.md och vänta på en andra förekomst.

Granskningsrader märkta **bygget missade regeln** betyder att regeln redan finns men inte höll. Föreslå inte en dubblett. Gör i stället den befintliga BYGGREGLER-raden (i _byggregler.md) mer konkret (exakt klass eller värde) eller flytta upp den. Har samma regel missats i två projekt, föreslå också en kontroll i matsidan.js om den är mätbar.

## Steg 2: rätt skill
Bara dessa skills och filer får ändras av /forbattra:
- Layout, design, Lovable-beteende → `_designregler.md` OCH `_byggregler.md` (BYGGREGLER-blocket), alltid båda i samma ändring. _designregler.md får regeln i klartext med regel-ID, BYGGREGLER samma regel översatt till Tailwind. Frontendgranskningen kontrollerar mot _designregler.md, så en regel som bara står i _byggregler.md granskas aldrig. Mallar, DEL-ramar, innehåll per sida, normalisering, bildvisning och design (steg 1 till 3) ligger också i _byggregler.md. Startprompt-skillens SKILL.md har bara processen (briefing, delar, skicka).
- Mejl, ton, villkor, vad som frågas → efter-samtal.
- Material, bilder, påminnelser → underlag.
- Hur granskningen arbetar (brus, mätning, rättningsflöde) → frontendgranskning.
- DNS, domän, mejlleverans → leverans.
- Lovable-flytt → agaroverforing. Fakturaunderlag → leverans.
- Vilka företag, ringkort → hitta-leads.
Passar en lärdom ingen av dessa är den troligen utanför omfånget. Avvisa eller fråga.

## Steg 3: förslag
Numrerad lista, en rad per förslag: skill eller fil, var (rubrik), ny regeltext ordagrant, vad den ersätter (om något), belägg (avidentifierat: antal, mätvärde eller kundtyp). Linus svarar ja/nej per nummer. Inget sparas utan ja. Stanna här tills han svarat.

## Steg 4: spara
1. Hämta skillens nuvarande text: `find / -name SKILL.md -path "*/<skill>/*" 2>/dev/null` i sandlådan, läs bara den filen.
2. Gör ändringen på rätt ställe. Ersätt motstridig regel hellre än att lägga till en ny bredvid.
3. Tak: BYGGREGLER-blocket i _byggregler.md högst 60 rader (mät från rubriken "## BYGGREGLER" till nästa "## ") och högst 7 000 tecken (mät med wc -m, inte rader: Lovables Knowledge och AGENTS.md räknas i tecken, och blocket ska rymmas utan att trycka ut annat), _designregler.md högst 110 rader, en skills SKILL.md högst ca 9 000 tecken (mät med wc -m, inte wc -c). Över taket: slå ihop eller föreslå vilken svagaste regel som stryks, och fråga.
4. save_skill med overwrite: true. Samma name och description, om inte triggern själv ska ändras. _designregler.md och _byggregler.md redigeras som vanliga filer.
5. I _forbattringar.md: markera behandlade granskningsrader med `[klar: ja/nej/bevaka]`, och skriv varje sparad regel under "Sparade regler": datum, skill eller fil, regel, belägg. Det är ångerlistan: vill Linus backa, ta bort raden ur skillen, _designregler.md och _byggregler.md igen.

## Regler
- Bara hemsida och försäljning (se Omfång). MBC-webshoppen, skola och annat avvisas. MBC:s generella layout och arbetssätt är undantagna (se Omfång).
- Ta aldrig bort en regel Linus själv lagt in utan att fråga.
- Skriv regler konkret och prövbart ("gap-3", "max 200 ord"), inte "gör snyggare".
- En regel per sak. Inga dubbletter mellan skills (_designregler.md och BYGGREGLER i _byggregler.md räknas som samma regel i två format, inte dubbletter).
- Ändra aldrig Lovables Workspace Knowledge: MBC delar arbetsplats.
- Inga personuppgifter i det som sparas (se Inga personuppgifter i regler).
- Svenska, utan tankstreck.

## Klart när
- Varje ändring har klarat omfångstestet eller avvisats.
- Varje godtagen ändring är sorterad som engångs, mönster eller att bevaka.
- Godkända förslag är sparade med save_skill (och i _designregler.md och _byggregler.md när det gäller design) och loggade i _forbattringar.md (och i kundens logg.md när körningen gällde ett projekt).
- Inga obehandlade rader finns kvar under "Från granskning".
- Linus har fått en rad per sparad regel och en rad per avvisad lärdom.

## Avslut
Sist i rapporten, under rubriken LÄRDOMAR: 0 till 3 verifierade saker som hade sparat tid nästa gång.

**Nästa steg:** inget mer i kedjan för den här kunden. Nästa kund börjar med /leads, eller /efter-samtal om ett samtal redan är taget.