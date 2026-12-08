---
name: "frontendgranskning"
description: "Granskar en sajt mot Linus designregler (_designregler.md) och rättar alla fel direkt i Lovable i ett enda meddelande."
---

Version 2026-12-06. Enda källan: ~/Hemsida/skills/frontendgranskning/SKILL.md. Ändra här och ladda upp till claude.ai.

# Frontendgranskning

Kedjan: /leads, ring, /efter-samtal, /underlag, /startprompt, bygg i Lovable, **/frontendgranskning**, demomejl (/efter-samtal Läge B, efter granskningen), /leverans, /agaroverforing, /forbattra.

Sista kontrollen innan en sajt visas för kunden och lanseras. Den mäter, rättar allt i ett Lovable-meddelande, mäter igen, skriver in projektets viktiga beslut i Lovables Project Knowledge och loggar vad som var fel så att felet inte kommer tillbaka på nästa kund.

## Kundmappen (samma i alla hemsideskills)
Alla kunder står i ~/Hemsida/kunder/kunder.md. En kund har en mapp ~/Hemsida/kunder/<Firma>/. Läs i den här ordningen innan du gör något: kundkort.md (allt vi vet, med källa och datum), logg.md (vad som hänt och var du fortsätter), fragor.md (obesvarade frågor till kunden) och kundens Gmail-tråd (search_threads from:<adress> OR to:<adress>, get_thread). Fråga aldrig om sådant som redan står där eller i tråden.
- Nytt från kunden (svar, fakta, beslut): in i kundkortet med källa och datum, frågan bort ur fragor.md, en rad i logg.md.
- Ny fråga till kunden: in i fragor.md (fråga | varför | hindrar | ställd). Ställs den i ett mejl: skriv datum och mejlfil som ställd.
- Ändras status, kontaktperson, telefon, mejl eller antal öppna frågor: uppdatera också kundens rad i kunder.md.
- Uppgifter om en kund skrivs bara i den kundens mapp, aldrig i skills, regler eller en annan kunds mapp.
- Skapas eller uppdateras en kundmapp: leta först efter frågelistor och mejl som redan skickats till kunden (projekttrådar, uppladdningar i _uppladdning/, Gmail-utkast och skickade mejl) och för in varje fråga i fragor.md. Hittas ingen: fråga Linus om det finns en innan fragor.md kallas komplett. fragor.md har alla frågor till kunden, inte bara granskningsfynd.

## Källor (läs innan du börjar)

- **Regler:** `~/Hemsida/_designregler.md`. Den enda källan för hur en sajt ska se ut, och det är Linus smak. Granska aldrig mot dina egna åsikter, bara mot den filen och kundkortet (inklusive avsnittet "Brief", där Linus godkända undantag står).
- **Mätskript:** `~/Hemsida/_verktyg/matsidan.js` (det som mat.py kör i sidan). Skriv inte ett nytt. Det returnerar bara fynd med regel-ID, aldrig rådata. Ändra det aldrig så att det returnerar mätvärden för alla element.
- **Körbara skript (mät och faktakoll):** `~/Hemsida/_verktyg/mat.py` kör mätskriptet i en riktig webbläsare utan fönster, och `~/Hemsida/_verktyg/faktakoll.py` jämför sajtens text med kundkortet. Båda skriver en kort fellista som JSON och några rader sammanfattning. Engångsinstallation på Linus dator: `pip3 install playwright && python3 -m playwright install chromium`. Se `~/Hemsida/_verktyg/README.md`.
- **Kundsajt:** `~/Hemsida/kunder/<Firma>/kundkort.md` (fält: Status, Tjänster, Huvudmål, Adress, Öppettider, Brief, Lovable-projekt-ID, Mejlutskick, Faktura; läs dem därifrån i stället för att söka eller fråga igen, plus palett, typsnitt och sidor) och `logg.md`.
- **Logg:** bara `logg.md` är logg. Läs den först: den visar vilken etapp som redan är gjord. Kundkortet håller bara aktuell status. Skriv en rad i logg.md vid varje kontrollpunkt: `ÅÅÅÅ-MM-DD | frontendgranskning | <etapp och resultat> | <vad som väntar>`.
- **Lärdomar:** Lovable-lärdomarna i minnet, om de finns.

Koppla mapparna med request_cowork_directory innan någon agent startas, annars nekas agenterna läsning.

## Modell och upplägg

Allt körs som Agent-uppdrag med `model: "sonnet"`. Huvudsessionen (Dispatch) är chef och startar etapperna. Agenter kan inte prata med varandra, så de lämnar över via filer i `~/Hemsida/kunder/<Firma>/granskning/`.

Etappgränser där Linus måste svara: efter etapp 1 ("klart" när han kört skripten), efter etapp 2 (Linus lista, om den inte är tom) och efter etapp 3 (kör han om skripten för ytterligare en omgång eller godkänner). Skriv en rad i logg.md vid varje gräns och stanna.

### Etapp 1: Mät (Linus kör skripten, annars agent 1 med reservvägen)
Skripten kräver Chromium och kan bara köras på Linus Mac, inte i agentens sandlåda (där blockeras både nedladdningen och sajterna). Därför: huvudsessionen hämtar adressen och ger Linus de två färdiga kommandona nedan med ifyllda sökvägar, att klistra in i Terminal. Han svarar "klart", och då går man direkt till etapp 2. Agent 1 startas bara om Linus inte kan köra dem, och då med reservvägen.
- Hämta den publicerade adressen eller preview-adressen från Lovable-projektet (projekt-ID står i kundkortets Lovable-projekt-ID). get_project ger bara preview-adressen, som kräver Lovable-inloggning (mätskriptet hamnar då på lovable.dev/login och mäter fel sida, utan VARNING). Publicerad adress står i projektets README: läs den. Är sajten opublicerad: be Linus om en delningslänk (Share preview) och mät med den (visas i en ram, mät i ramen). Kontrollera alltid efter körningen att sidtiteln är kundens och inte "Login" innan något analyseras.
- Kör mätningen med skriptet, inte med webbläsarverktyg och inte med skärmdumpar:
  `python3 ~/Hemsida/_verktyg/mat.py <url> --alla-sidor --ut ~/Hemsida/kunder/<Firma>/granskning/mat-fore.json`
  Det mäter varje sida i 390, 1024 och 1440 px (1024 gäller bland annat menyn, M2) och sparar en kort fellista med regel, selektor, mått och bredd. Flaggor: `--sidor /kontakt /om-oss` för sidor som inte nås från menyn, `--bredder 390 1440` för färre bredder. Inga skärmdumpar tas om du inte lägger till `--skarmdump`.
- På kundsajter, kör också faktakollen:
  `python3 ~/Hemsida/_verktyg/faktakoll.py <url> --kundkort ~/Hemsida/kunder/<Firma>/kundkort.md --alla-sidor --spara-text ~/Hemsida/kunder/<Firma>/granskning --ut ~/Hemsida/kunder/<Firma>/granskning/faktakoll-fore.json`
  Den jämför telefon, mejl, org.nr, adress, företagsnamn och öppettider mot kundkortet (FINNS, AVVIKER, SAKNAS, DELVIS), letar platshållartext och AI-stuk, och sparar varje sidas text som `<sida>-text.txt`.
- Misslyckas ett skript (saknar Playwright eller Chromium, sajten nås inte) gäller reservvägen, det gamla sättet:
  - Mätning: kör `matsidan.js` med webbläsarverktygets javascript-funktion efter `resize_window` med både bredd och höjd (annars är `innerWidth` 0 och skriptet mäter ingenting). Kör varje sida i 1440 och 390 px, och i 1024 px för menyn (M2). Spara svaret direkt som `<sida>-<bredd>.json` i `granskning/`.
  - Faktakoll på kundsajter: spara varje sidas text (get_page_text) som `<sida>-text.txt` och Grep i filerna enligt etapp 2, punkt 2 (gamla sättet). Går bara faktakoll.py att köra utan webbläsare finns `--utan-webblasare` eller `--fil sida.html`, men det fungerar inte på Lovable-sajter som ritas med JavaScript.
  - Säg i rapporten att skripten inte kunde köras och varför. Efter-mätningen i etapp 3 görs på samma sätt och sparas som `<sida>-<bredd>-efter.json`.
- Analysera inte och läs inte tillbaka filerna. Svara bara med filnamn, antal fynd per regel och eventuella VARNING- eller FEL-rader från skripten.
- Utskriften från mat.py ska vara deduplicerad (en rad per fynd: regel|sida|bredder|selektor|mått), annars blir mat-fore.json för stor och kräver en andra körning. Finns inget kundkort (egen sajt) hoppas faktakollen över, och skriptet ska säga det tydligt i stället för att kräva ett tomt kort.
- Stopp: skriv i logg.md "etapp 1 klar" och vänta på Linus "klart" innan etapp 2 startas.

### Etapp 2: Analysera och rätta (agent 2)
Agenten har inte sett sajten. Den läser json-filerna från skripten, reglerna och kundkortet. Den läser skriptens utdata och öppnar inte skärmdumpar eller sajten för sådant som skripten redan mätt.

1. **Sålla bort brus.** De flesta råfynd är brus, i första körningen var 82 av 93 falska. Släng sådant som är avsiktligt: centrerade element med olika överkant, CSS `order`, dolda skip-länkar, menylänkar under 44 px på dator när de har gott om luft.
2. **Faktakoll (kundsajter).** Kördes reservvägen i etapp 1 gör du faktakollen som förut: Grep i textfilerna (läs dem inte hela) efter `[SAKNAS`, lorem, ipsum, placeholder, exempel@, example, 070-000, 000-000, XXX, TODO och AI-stuk (lista T5), och jämför telefon, mejl, adress, org.nr och öppettider (K2 i json) mot kundkortet. Annars: läs `faktakoll-fore.json`, inte sidtexterna i sin helhet. Raden för varje uppgift säger redan FINNS, AVVIKER, SAKNAS eller DELVIS mot kundkortet (K2), och json innehåller även platshållarträffar (Lorem, "Your company", example.com, 555-, [placeholder], "Företagsnamn", [SAKNAS) och träffar på AI-stuk och tankstreck (T5, T2). Mätskriptets egna K2-rad (kontaktuppgifter) i `mat-fore.json` jämförs fortfarande mot kundkortet. Verifiera bara träffarna: ett AVVIKER eller SAKNAS kan bero på att sajten skriver uppgiften på ett annat sätt än skriptet förväntar sig, så kolla utdraget i textfilen med Grep innan du kallar det fel. Skriptet matchar bara `example.com` och `exempel@`: Grep även efter `example` och `placeholder` i textfilerna. Det skriptet inte kan bedöma gör du i textfilerna med Grep: påhittade siffror och löften, dubbletter (T6), löpande text (T4) och stavning (K3).
3. **Klassa varje bekräftat fel:**
   - **rätta**: bryter mot en regel i `_designregler.md` och rättelsen är entydig.
   - **fakta-saknas**: uppgiften finns inte i kundkortet. Rätta aldrig med en gissning. Byt den påhittade uppgiften mot `[SAKNAS: vad]` och lägg den på Linus lista.
   - **fråga**: ingen regel täcker felet, eller rättelsen kräver en smakbedömning som inte finns i filen. Rätta inte, lägg den på Linus lista.
   **Bilder och skärmdumpar:** titta på en skärmdump bara när ett fynd inte går att avgöra av siffrorna, eller för regler märkta B som kräver ögat (L9, F4, B3, R1, M4) samt B4 och S1 tills matsidan.js mäter bildhöjder per rad. Ta då en enstaka bild (start-sidan mäts alltid med, ignorera den) med `python3 ~/Hemsida/_verktyg/mat.py <url> --sidor <sökväg> --bredder <bredd> --skarmdump ~/Hemsida/kunder/<Firma>/granskning/bilder` (kräver Linus Mac; annars en enstaka skärmdump med webbläsarverktyget), inte en bild per sida och bredd som standard.
   **B1 (bildvisning):** mät mot dagens B1 i `_designregler.md`, inte mot gamla "beskärs aldrig". Cover i delade rader (B4) är tillåtet om motivet hålls i bild. Contain gäller för text, logga, produkt, affisch och porträtt med namn. Flagga B1 bara när (a) något av de fem visas med cover och beskärs, eller (b) motivet i en cover-rad klipps så att det inte hålls i bild. Flagga inte cover i en rad med samma aspect bara för att bilden beskärs. Bildlistan i kundkortet och startprompt.md visar vilken visning varje rad ska ha.
   **B4 och S1 (rutnät och stil):** bilder i samma rad ska ha samma bildförhållande och höjd och linjera i över- och underkant. Överlapp, rotate, förskjutning eller avsiktligt oordnad placering är fel (rätta), UTOM på en plats som står som undantag i kundkortets "Brief" (högst 1 till 2 ställen). Ett undantag som inte står i briefen är alltid fel. Saknar kundkortet "Brief" (äldre kund) gäller rutnätet utan undantag.
   **F2 (knappar):** heron ska ha "Begär offert" bara om briefen säger formulär (länk /kontakt#offert). Utan formulär ska den heta "Kontakta oss" och leda till /kontakt. Fel knappnamn är "rätta".
   **Telefon (T3):** formatet är fast riktnummer, bindestreck och grupper med mellanslag (070-123 45 67) på alla sajter, med +46-format i JSON-LD och tel:. Normalisera aldrig mot kundens eget format och rätta aldrig tillbaka till mellanslag utan bindestreck.
   **Rutnät (C2):** jämför antal kolumner mot antal barn per brytpunkt. Flagga tom cell (containerns bakgrund lyser igenom) och ensamt sista kort. Rättelsen är att kortet centreras i samma storlek, aldrig nytt innehåll (L1), och att rutnätsbehållaren inte har egen bakgrundsfärg.
   **Sidhuvud (M2):** kontrollera loggan (minst 180 px bred) och menyn på 1024 px, och att sent tillagda sektioner ligger i samma container (C1). Mät också innehåll som laddas senare (reserverad höjd), fast rad i nederkant som täcker sidfot och dubbel luft eller container i container.
   **Filer som inte är beställda:** list_files i projektet. En fil eller funktion som BESLUT I FÖRVÄG eller Knowledge förbjuder (roadmap.md, planfiler, MCP, admin, databastabeller utan formulär) läggs på Linus lista. Ta aldrig bort den utan hans ja.
4. **Skriv ETT Lovable-meddelande** med alla punkter märkta "rätta" och "fakta-saknas", grupperade per komponent och inte per sida (samma fel på flera sidor är nästan alltid en gemensam komponent). Per punkt: var, vad som är fel, uppmätt värde, exakt vad det ska bli (med regelns värde, t.ex. 0,75 rem, och klassen före och efter när den är känd). Lägg till:
   - Börja med "Allt nedan ingår i uppdraget, bygg direkt utan följdfrågor." Annars ställer Lovable frågor och bygget stannar i awaiting_input.
   - "Rör inte: <lista>" med det som Projektbeslut skyddar och som rättningen inte gäller (t.ex. formulär, språkväxling, sidor som inte nämns).
   - "Ändra inte datorvyn när du rättar mobilen, och tvärtom."
   - "Uppdatera AGENTS.md med reglerna nedan om de saknas där, men bara genom att lägga till dem. Ta inte bort eller korta något som redan står där, och lägg inte till egna avsnitt utöver reglerna nedan." (bara reglerna som bröts). Kontrollera efteråt med read_file att AGENTS.md inte blivit kortare och inte fått nya avsnitt (Lovable har både kortat och lagt till egna regler utan att bli ombedd) och återställ vid behov.
   - Avsluta med "Ändra inget annat."
5. Spara meddelandet som `lovable-meddelande.md`, skicka det med Lovable `send_message` och vänta tills det är klart med get_message. `awaiting_input` betyder att Lovable väntar på svar och inte att det är klart. Svara då i enlighet med reglerna, eller lägg frågan på listan.
6. Svara huvudsessionen med antal rättelser och sökvägen till filen. Skriv i logg.md "etapp 2 klar: <antal> rättelser, <antal> på Linus lista". Stopp: finns punkter på Linus lista, vänta på hans svar innan etapp 3.

### Etapp 3: Mät igen och uppdatera Knowledge (agent 3, ny agent)
- Linus kör samma skript som i etapp 1 (huvudsessionen ger honom kommandona) på de sidor som ändrades, med `--sidor` för just de sidorna, och sparar som `mat-efter.json` och `faktakoll-efter.json` i `granskning/`.
- Jämför med före-filerna: vilka fel försvann, vilka finns kvar och vilka nya som uppstått.
- Finns det kvarvarande eller nya fel av typen "rätta"? Då får det bli **högst en** ny rättningsomgång (samma regler som i etapp 2), och sedan stopp. Rättar man i loop bränner man krediter.
- Uppdatera därefter Project Knowledge enligt avsnittet nedan.

## Project Knowledge (så att Lovable minns bygget)

Görs sist, när rättningen är klar, och bara på **projektnivå** med `set_project_knowledge`. Aldrig `set_workspace_knowledge`, eftersom MBC och andra kunder ligger i samma arbetsplats. Gränsen är 10 000 tecken per fält (https://docs.lovable.dev/features/knowledge). BYGGREGLER ligger i AGENTS.md i projektroten, inte i Knowledge: Knowledge har bara raden "Följ AGENTS.md i projektroten, där byggreglerna står." och avsnittet `## Projektbeslut`.

1. **Läs först** med `get_project_knowledge` och spara en kopia som `granskning/knowledge-fore.md`. `set_project_knowledge` skriver över allt, så det som finns måste följa med.
2. **Rör inte befintliga delar** (raden om AGENTS.md, arbetsreglerna, Linus egna texter), utom enligt punkt 2b. Saknas raden om AGENTS.md eller arbetsreglerna ur Mall: Knowledge i `_byggregler.md` (äldre projekt), lägg till dem först. Ändra bara avsnittet `## Projektbeslut`, eller lägg till det sist om det saknas. Hittar du äldre projekt där BYGGREGLER-blocket ligger i Knowledge: lämna det, men räkna tecknen (se punkt 3).
2b. **Rensa föråldrade regler.** Sök i Knowledge och AGENTS.md efter rader som säger emot dagens `_designregler.md` (t.ex. ett gammalt telefonformat), annars rättar Lovable tillbaka till den gamla regeln. Byt bara de raderna mot den gällande regeln: i Knowledge med set_project_knowledge, i AGENTS.md genom en punkt i rättningsmeddelandet. Lista varje utbytt rad i rapporten.
3. **Projektbeslut** är högst 25 rader och hela Knowledge högst 9 000 tecken (mät med wc -m på den text du skickar). Bara sådant som gäller just det här projektet och som Lovable annars skulle göra fel på nästa gång:
   - Sidor och sektionsordning per sida
   - Knappar och länkar: namn och mål (t.ex. "Begär offert" → /kontakt#offert)
   - Palett med hex, typsnitt och logga
   - Fasta fakta med en källa: telefon, mejl, adress, org.nr, öppettider exakt som i kundkortet
   - Uttryckliga val och bortval från Linus eller kunden (t.ex. "inget nyhetsflöde", "referenssidan dold tills bilder finns", godkända undantag ur briefen med plats)
   - Komponenter som rättats i den här granskningen och vad som gäller nu, en rad var
   - Öppna `[SAKNAS]`-punkter
   Allmänna regler som redan står i BYGGREGLER eller AGENTS.md ska inte upprepas här. Inga loggar, datum eller historik, bara hur det ska vara nu. Finns det motsägelser gäller det senaste beslutet, och den gamla raden stryks.
4. **Kontrollera** efteråt med `get_project_knowledge` att raden om AGENTS.md finns kvar oförändrad och att Projektbeslut kom med (och att eventuell äldre BYGGREGLER-text i Knowledge är oförändrad). Kontrollera också med read_file att AGENTS.md fortfarande har BYGGREGLER. Saknas något, återställ från `knowledge-fore.md` och rapportera. Granskningen är inte klar förrän Knowledge har raden om AGENTS.md, arbetsreglerna och Projektbeslut, aldrig tom.

## Loggning (det som gör att felet inte återkommer)

Lägg för varje rättat fel till en rad i `~/Hemsida/_forbattringar.md`:

`ÅÅÅÅ-MM-DD | <Firma> | <regel-ID eller NY> | vad som var fel | märkning`

Märkningen är en av dessa:
- **bygget missade regeln**: regeln finns i `_designregler.md` men startprompten fick inte bygget att följa den.
- **ny regel?**: felet täcks inte av någon regel. Formulera ett förslag på regel och lägg det sist på raden efter ` | förslag: `.

Granskningen ändrar aldrig `_designregler.md`, `_byggregler.md` eller startprompten själv. Huvudsessionen visar loggen för Linus och kör /forbattra på de rader han säger ja till.

## Slutrapport till Linus (kort)

1. Vad som rättades: antal per regel och de 3 viktigaste i klartext.
2. Mätningen efteråt: vad som är kvar.
3. Project Knowledge: hur många rader Projektbeslut har, hur många tecken Knowledge är och vad som är nytt.
4. **Linus lista:** fakta som saknas och frågor. Varje punkt säger vad, var och vad som behövs.
5. Förslag till /forbattra: rader märkta "ny regel?" och regler som bygget missat mer än en gång.
6. Sätt Status `granskad` i kundkortet och skriv i `logg.md` när listan är tom eller Linus har godkänt den.

Spara rapporten som `granskning/rapport.md` innan du svarar.

## Regler

- Ta aldrig bort fakta utan ersättning. Platshållaren `[SAKNAS: ...]` är ersättningen.
- Flytta aldrig om sektioner och lägg aldrig till nytt innehåll för att fylla ett hål (L1, L10). Ändra layouten i stället.
- MBC-specifika val, som racketsidan och "Boka bana", gäller inte andra kunder.
- Är sidan bra, säg det. Fyll inte på listan.
- Skriv på svenska utan tankstreck.

## Kostnad

Mätningen och Knowledge-uppdateringen drar inga Lovable-krediter. Skripten ger en kort fellista i stället för att agenterna läser skärmdumpar och sidtext, vilket sparar mycket kontext (tokens). Skärmdumpar tas bara när ett fynd är oklart. Rättelsen kostar ett meddelande, högst två med omgången efter mätningen.

## Avslut

Sist i varje agents rapport, under rubriken LÄRDOMAR: 0 till 3 verifierade saker som hade sparat tid. Agenten sparar inget själv, huvudsessionen granskar först.

**Nästa steg:** när Status är granskad: skriv demomejlet till kunden med /efter-samtal Läge B (Status demo-klar). Demon visas alltså först efter granskningen. När kunden sagt ja till demon: /leverans.