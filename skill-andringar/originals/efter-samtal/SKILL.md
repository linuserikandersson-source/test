---
name: "efter-samtal"
description: "Uppdaterar kundkortet efter ett säljsamtal och skriver mejlutkastet till kunden (eller demomejlet när demon är klar)."
---

Version 2026-12-06. Enda källan: ~/Hemsida/skills/efter-samtal/SKILL.md. Ändra här och ladda upp till claude.ai.

# Efter samtal

Kedjan: /leads, Linus ringer, **/efter-samtal**, /underlag, /startprompt, bygg i Lovable, /frontendgranskning, demo (**/efter-samtal läge B**), /leverans, /agaroverforing, /forbattra.

## Kundmappen (samma i alla hemsideskills)
Alla kunder står i ~/Hemsida/kunder/kunder.md. En kund har en mapp ~/Hemsida/kunder/<Firma>/. Läs i den här ordningen innan du gör något: kundkort.md (allt vi vet, med källa och datum), logg.md (vad som hänt och var du fortsätter), fragor.md (obesvarade frågor till kunden) och kundens Gmail-tråd (search_threads from:<adress> OR to:<adress>, get_thread). Fråga aldrig om sådant som redan står där eller i tråden.
- Nytt från kunden (svar, fakta, beslut): in i kundkortet med källa och datum, frågan bort ur fragor.md, en rad i logg.md.
- Ny fråga till kunden: in i fragor.md (fråga | varför | hindrar | ställd). Ställs den i ett mejl: skriv datum och mejlfil som ställd.
- Ändras status, kontaktperson, telefon, mejl eller antal öppna frågor: uppdatera också kundens rad i kunder.md.
- Uppgifter om en kund skrivs bara i den kundens mapp, aldrig i skills, regler eller en annan kunds mapp.
- Skapas eller uppdateras en kundmapp: leta först efter frågelistor och mejl som redan skickats till kunden (projekttrådar, uppladdningar i _uppladdning/, Gmail-utkast och skickade mejl) och för in varje fråga i fragor.md. Hittas ingen: fråga Linus om det finns en innan fragor.md kallas komplett. fragor.md har alla frågor till kunden, inte bara granskningsfynd.

## Först
1. Kundmapp: ~/Hemsida/kunder/<Firma>/. Saknas åtkomst, kör request_cowork_directory.
2. Finns mappen redan: läs kundkort.md. Finns den inte och svaret är ja eller kanske: skapa mappen med kundkort.md och fragor.md (mallarna längst ner), logg.md och mejl/, för över allt ringlistan (~/Hemsida/leads/ringlista.md) har om firman med källa och datum, och lägg en rad i ~/Hemsida/kunder/kunder.md. Är svaret nej: skapa ingen mapp.
3. Fråga aldrig om något som redan står i kundkortet.
4. Priset är 6 000 kr. Det är inklusive moms, men moms skrivs aldrig ut i kundkort eller mejl, och du frågar aldrig om den.

## Logg
Bara logg.md i kundmappen är logg. Kundkortet håller bara aktuell status. Varje steg slutar med en rad i logg.md: `ÅÅÅÅ-MM-DD | steg | status | vad som väntar`.

## Mejlkonto
Jobbmejlet är linuserikandersson09@gmail.com. Kundmejl läggs som Gmail-utkast med create_draft: to = kontaktpersonens mejl ur kundkortet, subject, body som ren text (ingen markdown), includeSignature: false. Saknas mejl i kundkortet: skapa utkastet utan to och skriv det överst i rapporten. Skicka ALDRIG (ingen send_message, reply eller forward). Linus säger själv "skicka". Samma text sparas alltid också i mejl/ÅÅÅÅ-MM-DD-<typ>.md som logg. Visa texten och viewUrl för Linus.

## Följ upp
Innan du skriver något till en kund som redan fått mejl: search_threads med from:<kundens adress> OR to:<kundens adress>, läs med get_thread, och skriv en kort lägesrad (datum, vad kunden svarade, vad som väntar) i logg.md. Fråga inte Linus om sådant tråden redan besvarar.

## Mötesbokning
Gäller alla skills som föreslår möte eller demo. Föreslår mejlet möte: läs Linus primära kalender med list_events de närmaste 14 dagarna och föreslå 2 till 3 lediga tider (30 min, vardagar) i utkastet. Kalendern innehåller redan återkommande "Skola + hemresa" (skoltid plus 1 h hemresa) och "Träning" mån/ons/tor 19 till 21. Regler:
- (a) Bara tider som är lediga i kalendern. Aldrig håltimmar eller lunch under skoldagen.
- (b) 30 min buffert före och efter varje händelse, så inget överlappar 18:30 till 21:30 mån/ons/tor.
- (c) Senast slut 18:30 de dagarna, andra vardagar senast slut 19:00.
- (d) Inga tider i det förflutna.
- (e) Inga helger om Linus inte säger det.
Kalenderinbjudan (create_event med kundens mejl som attendee) skapas först efter Linus ja på en tid.

## Etapper
- **Läge A, etapp 1:** steg 1 (kundkort, status, logg.md) och steg 3b (hämta).
- **Läge A, etapp 2:** mejlutkastet (Gmail och mejl/). Kör direkt efter etapp 1.
- **Läge B:** hela läget i en etapp, men bara om status är granskad (se Läge B).

## Läge A: direkt efter samtalet
Indata: Linus anteckningar, ofta dikterade och slarviga. Tolka dem, men gissa aldrig fakta.

1. Ja eller kanske: för in nytt i kundkortet (Vad vi vet med källa "samtal" och datum, kontaktuppgifter, domän). Skriv frågorna i mejlet till fragor.md (mall nedan, ställd = datum och mejlfil). Sätt Status (ja, kanske eller nej) och lägg en rad i logg.md. Nämner anteckningarna en grafisk manual eller grafisk profil: fyll Design, Grafisk manual (finns, finns inte eller fil).
2. **Nej:** ingen kundmapp. Skriv "Nej, <datum>, <orsak>" på firmans post i ringlistan, inget mejl. Klart.
3. **Ja eller kanske:** Status ja eller kanske. Gör steg 3b innan mejlet skrivs. Skriv sedan mejlet från Linus till kontaktpersonen som utkast i Gmail OCH som samma text i mejl/ (t.ex. mejl/ÅÅÅÅ-MM-DD-efter-samtal.md). Visa texten och viewUrl för Linus. Mejlet är bekräftelsen efter kundens ja.

### Steg 3b: hämta det Linus kan hämta innan mejlet
Kunden ska bekräfta, inte besvara, sådant som går att hitta. Hämta bara det som inte redan står i kundkortet (Företag, Tjänster, Adress, Öppettider, Vad vi vet): det hitta-leads redan hämtat hämtas inte om, utan flyttas till "Linus har hämtat" med sin ursprungliga källa. Skriv under "Linus har hämtat" i kundkortet, en rad per uppgift med källa och datum, och för in tjänster, adress och öppettider också i fälten Tjänster, Adress och Öppettider:
- Gamla sajten (fetch_website eller web_fetch): vad de gör, tjänster, logga, färger (hex ur CSS eller loggan), bilder, kontaktuppgifter.
- Allabolag.se: juridiskt namn, org.nr, bolagsform, antal anställda, adresser.
- Google Maps eller Google Business: adress, telefon, öppettider.
- MX-poster: web_fetch https://dns.google/resolve?name=<domän>&type=MX (dig fungerar inte i sandlådan). Ger mejlleverantör.
- Telefon och mejl i visningsformat (telefon som 070-123 45 67: riktnummer, bindestreck och grupper med mellanslag; mejl med gemener; inga tankstreck) under Fakta i visningsformat.
Går något inte att hämta (ingen åtkomst, sidan finns inte): skriv [SAKNAS: ej hämtat, vad] och fråga kunden bara om det som Linus verkligen inte kan hitta. Gissa aldrig.

### Mejlets innehåll, i ordning
- Tack för samtalet och en mening om vad ni pratade om. Bara det som står i anteckningarna.
- Hur det går till: de skickar material, Linus bygger ett gratis förslag, de tittar och säger vad som ska ändras, sajten publiceras på deras domän, och de får sajten på sitt eget Lovable-konto.
- Pris och villkor, kort och tydligt:
  - 6 000 kr engångspris. Skriv aldrig moms.
  - Faktura skickas när sajten är publicerad på er domän.
  - Kunden betalar själv Lovable, cirka 250 kr/mån, efter överlämning.
  - Inget ansvar efter överlämning.
  - Ändringar efter överlämning: 350 kr/h, minst en halvtimme per ärende.
  - Inget avtal. Detta mejl är bekräftelsen efter kundens ja och ersätter avtal. Villkoren står bara här och upprepas inte i senare mejl.
- Vad Linus har hämtat: en eller två meningar, "Jag har hämtat uppgifter ur er sajt och Allabolag, säg till om något är fel." Räkna inte upp allt.
- Vad Linus behöver, paket 1: BARA det som saknas i kundkortet, högst 8 frågor, enkelt språk, numrerade. Fråga 1 ställs först i listan och är alltid frågan om grafisk manual. Mallen nedan.
- Be om svar inom en vecka. Varför: ett gratis förslag byggs bara åt den som visar intresse genom att skicka material. Den som inte svarar hade ändå inte köpt.

### Paket 1: de åtta frågorna (ersätter den gamla standardlistan)
Skriv dem som vanlig svenska till en liten firma (industri, bygg och hantverk eller billackering och bilverkstad). Använd inte ord som "grafisk manual" utan att förklara dem.
1. **Grafisk profil eller manual.** "Har ni en grafisk profil eller manual (ett dokument från en reklambyrå eller tryckeri med logga, färger och typsnitt)? Skicka den då med loggan som originalfil (.svg, .ai, .eps eller pdf). Har ni ingen: skicka loggan i bästa format, så tar jag färgerna därifrån. Har ni en manual slipper ni färger och typsnitt."
2. Vad gör ni, vilka tjänster och maskiner har ni, och vad ska besökaren göra (till exempel begära offert)?
3. Era 3 till 6 bästa referensprojekt, med bilder och en mening var. Får vi nämna kundens namn och ort?
4. Minst 10 egna bilder (arbeten, lokal, personal) som originalfiler.
5. Vilka personer ska synas: namn, titel, direkt telefon, mejl och gärna porträtt?
6. Vart ska offertförfrågningarna mejlas, och vem har inloggningen till domänen?
7. Bara svenska eller även engelska?
8. Märken ni vill visa (UC, certifikat) och, utan manual, en sajt ni gillar.

**Regler för frågorna:**
- Har kunden en grafisk manual (kundkortet: Grafisk manual finns, eller kunden sa det): fråga inte om logga (annat än originalfilen om den saknas), färger, typsnitt eller bildstil, alltså inte heller "sajt ni gillar" i fråga 8. Mejlet blir kortare. Linus hämtar färger, typsnitt, loggavarianter, frizon och regler ur manualen (se underlag).
- Står i kundkortet att de inte har någon manual: be bara om loggan i bästa format, och skriv att färgerna tas från loggan och den gamla sajten.
- Är det okänt: ställ fråga 1 först, precis som den står. Den sista meningen i fråga 1 och "utan manual" i fråga 8 säger redan vad som kan hoppas över.
- Hoppa över varje fråga som kundkortet redan besvarar (Fråga aldrig om något som redan står där). Numrera om.
- Är domän och inloggning okända: fråga 6 är obligatorisk. Varför: domäninloggningen är det som stoppar lanseringen om den frågas för sent.

### Ton
Kort och personligt, som en ung företagare som just ringt. Inte säljigt. Max 250 ord inklusive frågelistan, räkna dem (en full lista med åtta frågor ligger på ca 250 med hälsning). Blir det över: stryk först frågor som kundkortet eller "Linus har hämtat" redan besvarar och korta sedan. Fråga 1 stryks aldrig och står alltid först. Inga AI-fraser: "Jag hoppas detta mejl finner dig väl", "sömlöst", "skräddarsydd lösning", "i dagens digitala värld". Inga tankstreck. Telefon och mejl skrivs i visningsformat.

## Läge B: demon är klar
Indata: demolänk. Demon skickas efter frontendgranskningen. Kräver Status granskad i kundkortet. Är den inte det: stanna och säg det till Linus.
1. Kort mejl med länken, vad de ska titta på (första intrycket, texterna, att bilderna stämmer, kontaktuppgifterna), att ändringar ingår tills de är nöjda, och en påminnelse om det som fortfarande saknas. Upprepa inte pris och villkor, de står i bekräftelsemejlet.
2. **Paket 2**, i samma mejl som en enda lista (ingenting i den får hindra lansering, det som saknas visas som dolt eller [SAKNAS]): korrektur på texterna, öppettider, fler bilder, kundcitat, certifikat och diplom, extra sidor (karriär, nyheter), kontaktperson och fakturauppgifter (förs in under Faktura i kundkortet). Lägg paket 2-frågorna i fragor.md med hindrar: inget. Be dem skicka alla textändringar i ETT dokument eller ETT svar, inte flera mejl. Varför: Linus skickar dem som en enda omgång till Lovable, vilket sparar krediter.
3. Utkast i Gmail OCH samma text i mejl/, visa texten och viewUrl för Linus, sätt Status demo-klar, lägg en rad i logg.md.

## Regler
- Du skapar bara utkast (Gmail + mejl/), skickar aldrig.
- Okänt om kunden: [SAKNAS: vad]. Aldrig gissa.
- Fakturering sker via Linus föräldrars firma. Skriv aldrig fakturor här.

## Klart när
- Kundkortet är uppdaterat (Status, fakta med källa och datum, Linus har hämtat, Grafisk manual) och en rad står i logg.md.
- Utkastet ligger i Gmail och i mejl/ (inget utkast vid nej) och är visat för Linus.
- Mejlet har högst 8 frågor och frågan om grafisk manual står först (eller är redan besvarad i kundkortet).
- Ingen fråga ställdes som redan var besvarad.

## Nästa steg
Läge A (ja eller kanske): Linus skickar mejlet, sedan /underlag när kunden svarat. Läge B: Linus skickar demomejlet, sedan /leverans när kunden är nöjd.

## Mall för kundkort.md

Kundkortet håller bara aktuell status och fakta, ingen logg. Allt som händer loggas i logg.md i samma mapp: `ÅÅÅÅ-MM-DD | steg | status | vad som väntar`.

```
# Kundkort: <Firma>

Fyll bara i det som är verifierat. Saknas något: [SAKNAS: vad].

## Företag
- Namn på sajten:
- Juridiskt namn (bekräftat):
- Org.nr:
- Ort:
- Kundtyp: industri / bygg och hantverk / billackering och bilverkstad
- Antal anställda:
- Hemsida idag:
- Bedömning av hemsidan:

## Kontaktperson
- Namn:
- Roll:
- Telefon:
- Mejl:

## Status
Status: lead
Datum:
Statusvärden: lead, kanske, ja, nej, underlag-klart, brief-klar, startprompt-klar, byggd, granskad, demo-klar, lanserad, overlamnad

## Vad vi vet
Ett faktum per rad: faktum (källa, datum).
-

## Tjänster och mål
- Huvudmål:
- Målgrupp:
- Tjänster: tjänst, kort text, maskiner/kapacitet, bildfil (en per rad)
- Om oss: historia, lokal

## Funktioner och beslut
- Språk: svenska / svenska och engelska
- Admin eller CMS: nej (standard) / ja, för att:
- Offertformulärets mottagare (mejl):
- Övrigt som Linus har bestämt:

## Brief
Fylls av startprompt steg 0.
- Känsla:
- Färg och typsnitt:
- Sidor och ordning:
- Lyft på startsidan:
- Referenssajter:
- Formulär: ja / nej
- BRIEF-UNDANTAG: plats eller "inga"

## Design
- Grafisk manual: finns / finns inte / okänd (fil: <filnamn>, mottagen ÅÅÅÅ-MM-DD)
- Logga, originalfil: <filnamn och format> (helst SVG, AI, EPS eller PDF med vektor)
- Loggavarianter och frizon: (ur manualen, med sida)
- Färger (hex): primär, sekundär, accent, text, bakgrund (källa: manual sid X / loggan / gamla sajten, datum)
- Typsnitt: rubrik, brödtext (källa)
- Regler ur manualen: (minsta loggastorlek, förbjudna användningar, gradienter ja/nej, bildstil)
- Referenssajt: en de gillar / en de inte gillar (bara om ingen manual)

## Bilder
Fylls av /underlag. Tabell: fil, bredd x höjd, förhållande, flaggor, kant (ja/nej), innehåll (vanlig, text, logga, produkt, affisch, porträtt med namn), alt-text. Visning (cover eller contain) skrivs inte här, den avgörs per rad av /startprompt enligt Bildvisning i _byggregler.md.

## Referensprojekt
| Projekt | Bilder | Text (en mening) | Får kund, ort och namn nämnas (ja/nej) |
|---|---|---|---|

## Personer som ska synas
| Namn | Titel | Direkt telefon | Mejl | Porträtt (fil) |
|---|---|---|---|---|

## Trust
- UC-sigill:
- Certifikat och medlemskap:

## Fakta i visningsformat
- Telefon: 070-123 45 67 (riktnummer, bindestreck, grupper med mellanslag)
- Mejl: gemener
- Adress: en per ort
- Öppettider:
- Namn som ska stå i header och title:

## Linus har hämtat
Ett per rad: uppgift (källa, datum). Från gamla sajten, Allabolag, Google Maps, MX.
-

## Lovable
- Lovable-projekt-ID:
- Preview-URL:
- Publicerad URL:
- Mejlutskick: Lovable Emails (ingen Resend); avsändardomän: ; status:

## Frågor till kunden
Se fragor.md. Där står bara obesvarade frågor.

## Domän
- Domän:
- Registrar / DNS-värd:
- Vem har inloggning:
- Mejlleverantör:

## Faktura
- Fakturaadress:
- Referens:
- Fakturamejl:

## Pris
- Belopp: 6 000 kr engångspris (skriv aldrig moms)
- Betalning: faktura vid lansering
```

## Mall för fragor.md

Bara obesvarade frågor. Besvarad fråga: svaret in i kundkortet med källa och datum, rad i logg.md, frågan tas bort här. Läs mejltråden först så att redan besvarade stryks. Tom: "Inga öppna frågor".

```
# Frågor till <Firma>

Format: fråga | varför | hindrar (bygge, lansering, faktura, ägaröverföring eller inget) | ställd (datum och mejl, eller "ej ställd")

1. 
```

## Avslut
Sist i rapporten, under rubriken LÄRDOMAR: 0 till 3 verifierade saker som hade sparat tid nästa gång.