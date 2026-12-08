---
name: "underlag"
description: "Samlar och bockar av kundens material mot kundkortet, flaggar dåliga bilder och skriver påminnelsemejl tills underlaget räcker för att bygga. Använd vid /underlag, \"kunden har skickat bilder\", \"är materialet klart\" eller \"påminn kunden\"."
---

Version 2026-12-06. Enda källan: ~/Hemsida/skills/underlag/SKILL.md. Ändra här och ladda upp till claude.ai.

# Underlag

Kedjan: /leads, ring, /efter-samtal, **/underlag**, /startprompt, bygg i Lovable, /frontendgranskning, demo (efter-samtal läge B), /leverans, /agaroverforing, /forbattra.

## Kundmappen (samma i alla hemsideskills)
Alla kunder står i ~/Hemsida/kunder/kunder.md. En kund har en mapp ~/Hemsida/kunder/<Firma>/. Läs i den här ordningen innan du gör något: kundkort.md (allt vi vet, med källa och datum), logg.md (vad som hänt och var du fortsätter), fragor.md (obesvarade frågor till kunden) och kundens Gmail-tråd (search_threads from:<adress> OR to:<adress>, get_thread). Fråga aldrig om sådant som redan står där eller i tråden.
- Nytt från kunden (svar, fakta, beslut): in i kundkortet med källa och datum, frågan bort ur fragor.md, en rad i logg.md.
- Ny fråga till kunden: in i fragor.md (fråga | varför | hindrar | ställd). Ställs den i ett mejl: skriv datum och mejlfil som ställd.
- Ändras status, kontaktperson, telefon, mejl eller antal öppna frågor: uppdatera också kundens rad i kunder.md.
- Uppgifter om en kund skrivs bara i den kundens mapp, aldrig i skills, regler eller en annan kunds mapp.
- Skapas eller uppdateras en kundmapp: leta först efter frågelistor och mejl som redan skickats till kunden (projekttrådar, uppladdningar i _uppladdning/, Gmail-utkast och skickade mejl) och för in varje fråga i fragor.md. Hittas ingen: fråga Linus om det finns en innan fragor.md kallas komplett. fragor.md har alla frågor till kunden, inte bara granskningsfynd.

## Först
Kundmapp: ~/Hemsida/kunder/<Firma>/. Saknas åtkomst, kör request_cowork_directory. Läs kundkort.md först. Fråga aldrig om något som redan står där. Bara logg.md är logg, kundkortet håller bara aktuell status: varje körning slutar med en rad i logg.md (`ÅÅÅÅ-MM-DD | underlag | status | vad som väntar`).

## Etapper
- **Etapp 1:** inventera Gmail-tråden och underlag/. Behövs bildmått och det inte finns någon underlag/bildkoll.json: be Linus köra bildkollen (se Steg 1) och stanna.
- **Etapp 2:** efter att bildkoll.json finns (eller Linus sagt att den inte behövs): bilder, bocka av, kundkort, eventuellt påminnelseutkast, status.

## Steg 1: inventera
- Sök kundens tråd i Gmail först (search_threads med from:<kundens adress> OR to:<kundens adress>, läs med get_thread). Bilagor och svar räknas med som material.
- Lista underlag/.
- Bilder: bildkollen körs av Linus på hans Mac, skriptet nås inte från agentens sandlåda. Be Linus köra
  `python3 ~/Hemsida/_verktyg/bildkoll.py ~/Hemsida/kunder/<Firma>/underlag --json > ~/Hemsida/kunder/<Firma>/underlag/bildkoll.json` (kräver Pillow, `pip3 install pillow`) och stanna (etapp 1). Agenten läser bara bildkoll.json. Finns ingen json: skriv i rapporten att måtten saknas, och sätt [SAKNAS: bildmått] på bilderna.
  Den ger per bild: format, bredd x höjd, filstorlek och flaggor (för låg upplösning, suddig, mörk eller överexponerad, ovanligt format som HEIC och TIFF, fil över 5 MB, stående där liggande behövs). Gränsvärdena står överst i skriptet.
  Läs json i stället för att öppna bilderna. Räkna bilder och notera filnamn därifrån.
  Titta bara på en bild om (a) skriptet flaggat den och du behöver avgöra om flaggan stämmer, (b) skriptet inte kunnat läsa den, (c) du måste veta vad den föreställer för att bocka av mot kundkortet och filnamnet inte säger det, eller (d) den kan ha kant, se nedan.
  En flagga är en signal, inte ett slutligt nej: en avsiktligt mörk stämningsbild, en logga på vit botten eller en stående porträttbild kan vara rätt.
- **Bilder i kundkortet:** skriv i avsnittet Bilder per bild: fil, bredd x höjd, förhållande (bredd delat med höjd), flaggor, kant (ja eller nej), innehåll (vanlig, text, logga, produkt, affisch eller porträtt med namn) och föreslagen alt-text (utan tankstreck). Skriv ingen visning (cover eller contain): den avgörs per rad av /startprompt enligt Bildvisning i _byggregler.md, eftersom raden inte är känd förrän sidorna är planerade. Är en bild nära en gräns (1,2 eller 1,6), skriv det i rapporten så att gränserna kan kalibreras.
- **Kant:** bilder som kan ha svart eller vit kant i själva filen (skärmdumpar, scannade bilder, skyltar, bilder med ram) ska du titta på och skriva "kant: ja" om kanten finns. Startprompt visar dem aldrig med contain.
- **Grafisk manual och logga:** leta bland bilagor och filer efter grafisk manual eller profil (filnamn som manual, profil, riktlinjer, brand, grafisk, styleguide, ofta PDF) och efter loggan.
  - Finns en manual: öppna den (pdf-skillen eller Read med pages) och för in i kundkortets Design: färger med hex (står bara CMYK eller Pantone: skriv värdet som det står och en omräknad hex märkt "omräknad, ej ur manualen"), typsnitt (namn och vikter), loggavarianter (ljus, mörk, symbol), frizon och minsta storlek, och regler (förbjudna användningar, gradienter, bildstil). Skriv källa (filnamn och sida) per rad och sätt Grafisk manual: fil <filnamn>. Hitta inte på det som manualen inte säger.
  - Loggan: kolla att originalfilen är SVG, AI, EPS eller PDF med vektor. Finns bara PNG eller JPG: notera [SAKNAS: logga i originalfil, helst SVG] och be om originalfilen i påminnelsen (förklara varför: den behövs för skarp logga och favicon).
  - Finns ingen manual: sätt Grafisk manual: finns inte. Färger tas ur loggan och den gamla sajten (kundkortet, Linus har hämtat, med källa). Ta dem inte på gissning.
- Text och mejlsvar: för in fakta i kundkortet med källa och datum, i rätt fält (Tjänster, Huvudmål, Adress, Öppettider, Vad vi vet).

## Steg 1b: komprimera stora bilder
Stora bilder gör sidan långsam. Efter bildkollen: finns en bild över 500 KB eller med längsta sidan över 2000 px, säg vilka och komprimera. Kan agenten köra på Macen gör den det själv, annars får Linus kommandot:
`python3 ~/Hemsida/_verktyg/komprimera.py ~/Hemsida/kunder/<Firma>/underlag`
- Kopiorna hamnar i underlag-komprimerad/. Originalen ändras och raderas aldrig.
- Visa före och efter i KB. Titta på kopior märkta FORTFARANDE STOR och säg vad som återstår.
- Skriv kopians filnamn och storlek per bild under Bilder i kundkortet. Det är kopiorna som laddas upp till Lovable.
- Skickar Linus bilder i chatten och de inte finns som filer: be honom lägga originalen i underlag/.

## Steg 2: bocka av
Bocka av mot fragor.md i kundmappen. Besvarad fråga: svaret in i kundkortet med källa och datum, frågan bort ur fragor.md, rad i logg.md. Nya luckor läggs till där. (Äldre kundkort med listan Vad som saknas: flytta de öppna punkterna till fragor.md och ta bort listan.) Minimikrav för att börja bygga:
- vad de gör
- tjänster
- kontaktuppgifter
- paket 1 besvarat, eller Linus beslut (kör ändå) per fråga som är obesvarad. Har kunden en grafisk manual räknas fråga 1 (logga, färger, typsnitt) och bildstil som besvarade när manualen är inläst och färgerna står som hex i kundkortet.
- Grafisk manual: finns / finns inte / fil, ifyllt i kundkortet. Finns den: inläst enligt ovan. Finns den inte: loggan i bästa format är mottagen, eller Linus beslut att ta den ur gamla sajten.
- "Linus har hämtat" ifyllt i kundkortet (gamla sajten, Allabolag, Google Maps, MX). Är det tomt, hämta det nu enligt steg 3b i efter-samtal innan du ber kunden om något, och bara det som inte redan står under Företag, Tjänster, Adress, Öppettider eller Vad vi vet.
- minst 10 egna bilder ELLER Linus beslut att börja med platshållarbilder

Saknas något: skriv ett kort påminnelsemejl som listar bara de öppna paket 1-frågorna i fragor.md (inte allt), och uppdatera deras ställd-datum, enkelt språk och numrerat. Har kunden manual: fråga inte om logga (annat än originalfil), färger, typsnitt eller bildstil. Skapa det som Gmail-utkast (create_draft, to = kontaktpersonens mejl ur kundkortet, ren text, includeSignature: false, aldrig skickat) och spara samma text i mejl/ÅÅÅÅ-MM-DD-paminnelse.md som logg. Saknas mejl i kundkortet: skapa utkastet utan to och skriv det överst i rapporten. Visa texten och viewUrl för Linus.

Har det gått mer än 7 dagar sedan efter-samtal-mejlet skickades utan svar: säg det rakt ut till Linus och föreslå en sista påminnelse, inte fler. Skickdatum: sök tråden med search_threads och ta datum för det skickade meddelandet (utkast räknas inte, och logg.md har inget skickdatum). Varför: den som inte svarar efter en påminnelse hade ändå inte köpt, och gratisarbetet ska inte dra ut.

## Steg 3: klart för bygge
När minimikraven är uppfyllda: sätt Status underlag-klart i kundkortet, lägg en rad i logg.md, och säg att nästa steg är /startprompt. Skriv ingen prompt här.
Linus kan säga "kör ändå". Då sätts Status underlag-klart, och varje obesvarad punkt loggas som [SAKNAS: ...] i logg.md så att /startprompt vet vad som ska döljas.

## Regler
- Du skapar bara Gmail-utkast och loggfil, aldrig skickat. Linus skickar själv.
- Möte: föreslås enligt Mötesbokning i efter-samtal.
- Fakta får aldrig gissas.
- Begär aldrig en ny bild av kunden enbart för att bildkollen flaggat den. Titta först på bilden och bekräfta problemet, och skriv i mejlet vad som är fel och vad som behövs (t.ex. "originalfilen i full storlek").
- Uppdatera kundkortet sist: Status, nya fakta med källa och datum. Uppdatera fragor.md (besvarade bort). Skriv sedan raden i logg.md.

## Klart när
- Stora bilder har en komprimerad kopia i underlag-komprimerad/.
- Kundkortet är uppdaterat (inklusive Grafisk manual, Bilder med mått, flaggor, kant och innehåll, Linus har hämtat) och en rad står i logg.md.
- fragor.md har bara obesvarade frågor, stämt mot underlag/ och Gmail-tråden.
- Status är underlag-klart, eller påminnelsemejlet ligger som Gmail-utkast och i mejl/.

## Nästa steg
/startprompt.

## Avslut
Sist i rapporten, under rubriken LÄRDOMAR: 0 till 3 verifierade saker som hade sparat tid nästa gång. Ta dem vidare med /forbattra.

