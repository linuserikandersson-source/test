---
name: "startprompt"
description: "Skriver den färdiga startprompten till Lovable för en ny kundsajt utifrån kundkortet och underlaget, med Linus byggregler inbakade."
---

Version 2026-12-06. Enda källan: ~/Hemsida/skills/startprompt/SKILL.md. Ändra här och ladda upp till claude.ai.

# Startprompt

Kedjan: /leads, ring, /efter-samtal, /underlag, **/startprompt**, bygg i Lovable, /frontendgranskning, demomejl (/efter-samtal Läge B, efter granskningen), /leverans, /agaroverforing, /forbattra.
Varför: varje Lovable-meddelande kostar krediter, och de dyraste rundorna kunde ha stått i första prompten (tomma hål, avstånd, Lovable som gjorde mer än begärt). Därför briefas känslan först, datan görs rätt före prompten och bygget delas i delar.

## Kundmappen (samma i alla hemsideskills)
Alla kunder står i ~/Hemsida/kunder/kunder.md. En kund har en mapp ~/Hemsida/kunder/<Firma>/. Läs i den här ordningen innan du gör något: kundkort.md (allt vi vet, med källa och datum), logg.md (vad som hänt och var du fortsätter), fragor.md (obesvarade frågor till kunden) och kundens Gmail-tråd (search_threads from:<adress> OR to:<adress>, get_thread). Fråga aldrig om sådant som redan står där eller i tråden.
- Nytt från kunden (svar, fakta, beslut): in i kundkortet med källa och datum, frågan bort ur fragor.md, en rad i logg.md.
- Ny fråga till kunden: in i fragor.md (fråga | varför | hindrar | ställd). Ställs den i ett mejl: skriv datum och mejlfil som ställd.
- Ändras status, kontaktperson, telefon, mejl eller antal öppna frågor: uppdatera också kundens rad i kunder.md.
- Uppgifter om en kund skrivs bara i den kundens mapp, aldrig i skills, regler eller en annan kunds mapp.
- Skapas eller uppdateras en kundmapp: leta först efter frågelistor och mejl som redan skickats till kunden (projekttrådar, uppladdningar i _uppladdning/, Gmail-utkast och skickade mejl) och för in varje fråga i fragor.md. Hittas ingen: fråga Linus om det finns en innan fragor.md kallas komplett. fragor.md har alla frågor till kunden, inte bara granskningsfynd.

## Regelkällor
`~/Hemsida/_designregler.md` är designreglerna i klartext med regel-ID (frontendgranskningen mäter mot den). `~/Hemsida/_byggregler.md` har BYGGREGLER (samma regler i Tailwind), DEL-ramar, mallarna (BESLUT I FÖRVÄG, komponentrecept, SEO och trust, INNAN DU SVARAR) och detaljreglerna för steg 1, 1b, 2 och 3. Läs båda först. Saknas en regel från _designregler.md i BYGGREGLER, ta med den i prompten och nämn det för Linus så att /forbattra för in den. Saknas en BYGGREGLER-regel i _designregler.md, nämn det också och föreslå den för /forbattra. Säger de emot varandra gäller BYGGREGLER i prompten, och du nämner motsägelsen.

## Logg och status
Bara `~/Hemsida/kunder/<Firma>/logg.md` är logg. Kundkortet håller bara aktuell status och fälten. Läs logg.md först: den visar vilken etapp och vilken DEL som redan är klar, så fortsätt därifrån i stället för att börja om. Skriv en rad i logg.md vid varje kontrollpunkt (efter varje etapp och varje skickad DEL): `ÅÅÅÅ-MM-DD | startprompt | <vad som gjordes> | <vad som väntar>`.

## Först
1. Kundmapp ~/Hemsida/kunder/<Firma>/. Saknas åtkomst: request_cowork_directory (koppla hela ~/Hemsida så att regelfilerna följer med).
2. Läs kundkort.md och logg.md och lista underlag/. Kundkortets fält heter Status, Tjänster, Huvudmål, Adress, Öppettider, Brief, Lovable-projekt-ID, Mejlutskick och Faktura: läs dem därifrån, sök inte efter dem och fråga inte igen. Läs Tjänster, Adress, Öppettider och Huvudmål ur kundkortet. Fråga aldrig om sådant som redan står där, bara om det som saknas i briefen och kortet.
3. Status ska vara underlag-klart. Annars: säg vad som saknas och föreslå /underlag. Säger Linus "kör ändå" blir allt som saknas [SAKNAS: ...]. Står status redan på brief-klar, startprompt-klar eller byggd: läs logg.md och fortsätt från den etappen.
4. Läs kundkortets fasta fält: Design (Grafisk manual, hex, typsnitt, loggavarianter, frizon), Funktioner och beslut, Referensprojekt, Personer, Trust, Fakta i visningsformat, Linus har hämtat, Bilder. Saknas en rubrik (äldre kort): lägg till rubriken tom i kundkortet, fyll den när uppgiften finns, och lista den i rapporten. Uppgifter som ändå saknas blir [SAKNAS: ...]. Gissa aldrig.
5. Admin eller CMS ställs som fråga 8 i briefen (Steg 0). Står beslutet redan i kundkortet, följ det och fråga inte.

## Etapper (där Linus måste svara, stanna vid varje gräns)
Dialogen med Linus förs av huvudsessionen. Agenter kan inte föra den, så varje etapp slutar med en stopprad och en rad i logg.md.
- **Etapp A, brief-förslag:** läs kundkort, underlag/ och mejltråden. Skriv frågorna i Steg 0 med ett eget förslag per fråga i `granskning/brief-utkast.md` och stanna. Stopp: Linus svarar ("ja" eller ändringar). Briefa fram och tillbaka tills han säger "briefen är klar".
- **Etapp B, efter "briefen är klar":** skriv Brief i kundkortet, sätt Status brief-klar, skriv startprompt.md (DEL 1 till 6, Steg 1 till 4), sätt Status startprompt-klar. Stopp: visa Linus listan "Saknas, dolt" och fråga "Ska jag skapa projektet i Lovable med DEL 1?". En sak som bara Linus kan avgöra: skriv frågan överst i rapporten och stanna.
- **Etapp C, efter ja:** create_project med DEL 1, Knowledge, kontroll av AGENTS.md, projekt-ID i kundkortet (Steg 5). Stopp: Linus kontrollerar förhandsgranskningen och säger "nästa".
- **Etapp D, per "nästa":** skicka DEL 2 till 6, en per "nästa" (3a och 3b om DEL 3 är delad, DEL 5 bara om briefen säger formulär). Efter varje: skriv "DEL n skickad" i logg.md och stanna. Efter DEL 6: Status byggd.

## Steg 0: Briefing (görs före allt annat, ingen prompt skrivs innan Linus sagt "briefen är klar")
Underlaget kommer från Linus direkt eller ur kundens mejl: sök tråden i jobbmejlet (gmail09) med search_threads och läs med get_thread. Bara läsa, aldrig skicka. Fråga aldrig om sådant som redan står i kundkortet, underlag/ eller mejlen.
Ställ frågorna i en kort numrerad lista, högst 8, och föreslå ett eget förslag per fråga så att Linus kan svara "ja":
1. Känsla och ton (t.ex. stram och saklig, varm, teknisk).
2. Färger och typsnitt, bara om kunden inte gett dem (manual, logga eller gammal sajt går före).
3. Sidor och ordning (Linus anger ordningen, den flyttas aldrig).
4. Vad som ska lyftas mest på startsidan (tjänst, referens, trust, offert).
5. Referenssajter eller sidor Linus gillar, och vad han gillar hos dem.
6. Ska kunden ha formulär med mejl, också offertformuläret på Kontakt? Styr om DEL 5 skrivs och vad heron primära knapp heter. Backend är alltid Lovable Cloud (aldrig Supabase) och mejlen skickas med Lovables inbyggda Emails från kundens domän, aldrig Resend. Fråga inte om det.
7. Undantag från den strukturerade standarden (se Stil nedan). Fråga alltid: "Vill du ha något avsiktligt oordnat, t.ex. överlappande bilder? Högst 1 till 2 ställen på hela sajten." Lägg aldrig in det själv.
8. Admin/CMS? Förslag: nej (standard).
Briefa fram och tillbaka tills Linus säger att briefen är klar. Skriv sedan ned briefen som "Brief" i kundkortet (beslut, undantag med plats, referenser, Formulär: ja/nej, Admin/CMS) och fyll fältet Mejlutskick (Lovable Emails; avsändardomän, status; "inget formulär" om nej). Använd Brief som enda källa för känsla, sidor och undantag i prompten. Undantag skrivs i prompten som "BRIEF-UNDANTAG: <plats>".

## Steg 1 till 3: innehåll, normalisering, bilder, design
Gör dem enligt rubrikerna Innehåll per sida (1), Normalisering (1b), Bildvisning (2) och Design (3) i _byggregler.md. Kortfattat: bygg bara ur verifierade fakta; skriv om telefon (alltid riktnummer, bindestreck och grupper med mellanslag, 070-123 45 67, med +46-format i JSON-LD och tel:), mejl, tankstreck och namn till visningsformat före prompten och kör kontrollsteget; visning (contain eller cover) avgörs per rad av dig, inte per bild. Kundkortets Bilder har bara fil, mått, förhållande, flaggor och alt-text (kolumnen visning är tom eller ett förslag som du överstyr). Cover i delade rader är tillåtet om motivet hålls i bild; contain för text, logga, produkt, affisch och porträtt med namn. Visningen skrivs i bildlistan i startprompt.md. Grafisk manual går före standardval. Briefens fakta normaliseras på samma sätt. Skript i _verktyg/ körs av Linus på hans Mac, inte i sandlådan: agenten läser bara deras json-utdata, och saknas den skrivs [SAKNAS: mått] och visning avgörs ur bildlistan.

## Steg 4: skriv startprompt.md i delar
Prompten delas i korta Lovable-meddelanden som skickas i ordning, ett i taget, eftersom Lovable tappar det som står sent i ett långt meddelande. Linus kontrollerar förhandsgranskningen mellan delarna och säger "nästa". Spara alla delar i startprompt.md under rubrikerna DEL 1 till DEL 6 (äldre version byts till startprompt-<datum>.md). Ramarna (start- och slutmening per del, AGENTS.md först) står under DEL-ramar i _byggregler.md. Kör INNAN DU SVARAR (a till c) i varje del, men bara på det som delen rört. I DEL 6 körs hela.
- **DEL 1 Regler och skal** (i denna ordning): AGENTS.md-instruktionen överst, uppdrag i en mening, företaget (normaliserat), mål och målgrupp, design (steg 3 och briefen), BYGGREGLER (hela blocket ordagrant), BESLUT I FÖRVÄG (kundens värden inskrivna, utan raderna [Gäller bara DEL 5]), INNAN DU SVARAR, skalet (färg- och typsnittstokens, sektionsluften som token, kontaktuppgifterna som en konstant, JSON-LD Organization ur SEO och trust utan logotyp, sidhuvud, sidfot, alla sidor i menyn med H1 men utan övrigt innehåll), en rad per kommande del och DEL 1-slutet. Heron har en primär knapp: "Begär offert" (länk /kontakt#offert) bara om briefen säger formulär, annars "Kontakta oss" till /kontakt. Skriv valet i BESLUT I FÖRVÄG.
- **DEL 2 Startsidan:** alla sektioner enligt Innehåll per sida (Start) med verkliga texter, title och meta, heroknappen enligt BESLUT I FÖRVÄG, bildrutor tomma (neutral bg-muted) med rätt aspect-klass enligt bildlistan.
- **DEL 3 Undersidorna:** Tjänster, Referensprojekt, Om oss och Kontakt (utan formulär, kartan laddas vid klick) med verkliga texter, komponentrecepten som kundkortet har data för, title och meta per sida, tomma bildrutor. Fler än fyra undersidor eller långa texter: dela i DEL 3a och 3b.
- **DEL 4 Bilder och logga:** bildlistan med filnamn, plats, alt-text och visning, in i rutorna från DEL 2 och 3. Bilder laddas upp i detta meddelande eller direkt efter, i listans ordning. Rutnät enligt BYGGREGLER (Bildruta). Loggan laddas upp här: sätt in den i headern och gör favicon, ikoner, OG-bild och Organization-JSON-LD:s logotyp ur den (saknas loggan: [SAKNAS: logga]). Inga layoutändringar utöver att bilderna sätts in.
- **DEL 5 Formulär och mejl (Lovable Cloud och Lovable Emails):** BARA om briefen säger formulär (också offertformuläret). Annars hoppas delen över och du säger det till Linus. Innehåller formulärfälten, tabellen för offertförfrågningar, de två mejlen via Lovables inbyggda Emails, radsäkerhet, honeypot, IP-gräns, status i formuläret och raderna märkta [Gäller bara DEL 5] i BESLUT I FÖRVÄG. Ingen Resend och inga externa nycklar. Före DEL 5 lägger Linus in kundens mejldomän under More, Emails i Lovable (kräver betald plan och admin i arbetsplatsen).
- **DEL 6 Städpass och lätt animation (ett meddelande):** kör INNAN DU SVARAR i sin helhet, rätta tomma hål, avstånd och rutnät, lägg sedan till lätt animation enligt Mobil i BYGGREGLER. Inga nya sidor, texter eller funktioner.
Logga i logg.md.

## Steg 5: skicka (bara efter Linus ja)
Fråga: "Ska jag skapa projektet i Lovable med DEL 1?" Vid ja: create_project med DEL 1, sedan set_project_knowledge med Mall: Knowledge ur _byggregler.md (raden om AGENTS.md, arbetsreglerna för senare ändringar och en tom rubrik "## Projektbeslut" som frontendgranskningen fyller). Skriv inte BYGGREGLER, BESLUT I FÖRVÄG eller INNAN DU SVARAR i Knowledge: AGENTS.md i projektroten läses alltid av Lovable oavsett hur lång sessionen är (https://docs.lovable.dev/features/knowledge, avsnittet FAQ), och Knowledge har en gräns på 10 000 tecken per fält (samma sida), som BYGGREGLER ensam troligen överskrider. Mät Knowledge-texten med wc -m: den ska vara under 3 000 tecken vid start så att Projektbeslut får plats. Vänta på bygget, kontrollera att AGENTS.md finns, är på svenska och innehåller BYGGREGLER, BESLUT I FÖRVÄG och INNAN DU SVARAR (read_file); saknas något, skicka bara det som saknas innan Linus får förhandsgranskningen, skriv projekt-ID i kundkortets fält Lovable-projekt-ID, och säg till Linus att kontrollera förhandsgranskningen. Nästa del skickas med send_message först när Linus sagt "nästa". Bilderna laddas upp i DEL 4, inte tidigare. Svarar Lovable med frågor: svara "Gör som i prompten." och notera frågorna för /forbattra. Lägg ALDRIG reglerna i Workspace Knowledge: MBC ligger i samma arbetsplats.

## Efter bygget, för att spara krediter
- Samla ändringar till en numrerad omgång per meddelande. Avsluta varje med "Ändra inget annat."
- Textkorrektur: kunden skickar alla ändringar i ett dokument. Linus skickar dem som ett numrerat meddelande ("Apply these text edits") eller pushar via GitHub-klonen (noll krediter).
- Kör /frontendgranskning före demomejlet och före lansering. Den rättar mot _designregler.md och loggar i _forbattringar.md vad bygget missade. Demomejlet (/efter-samtal Läge B) skickas först efter granskningen.

## Klart när
- startprompt.md finns med DEL 1 till 6 (DEL 5 bara om briefen kräver formulär). DEL 1 börjar med AGENTS.md-instruktionen och har BYGGREGLER, BESLUT I FÖRVÄG och INNAN DU SVARAR. Ingen del bygger mer än sin egen sida eller sitt eget område.
- Briefen är nedskriven i kundkortet och Linus har sagt att den är klar.
- Fakta är normaliserade (steg 1b) och kontrollsteget är gjort: inga tankstreck (heller inte i intervall eller text som koden sätter ihop), alla telefonnummer i formatet riktnummer-bindestreck-grupper (070-123 45 67), och kontaktuppgifterna finns som en enda konstant i koden. Prompten ska också säga: logga minst 180 px bred och sidhuvud testat på 1024 px, stängkryss 44 px, mobilmeny som Sheet i full bredd, ensamt sista kort centrerat och ingen bakgrundsfärg på rutnätet.
- Bildlistan stämmer med underlag/ och har visning för varje bild (avgjord per rad).
- Har kundkortet en grafisk manual: dess färger och typsnitt står i prompten och går före standardvalen.
- Logg.md har en rad per etapp och per skickad DEL (med projekt-ID om projektet skapades), och kundkortets Status är rätt (brief-klar, startprompt-klar eller byggd).

## Avslut
Rapporten till Linus har listan "Saknas, dolt" (varje dold [SAKNAS] och varje hemlighet som måste sättas). Sist, under rubriken LÄRDOMAR: 0 till 3 verifierade saker som hade sparat tid nästa gång. Ta dem vidare med /forbattra.

**Nästa steg:** när DEL 1 till 6 är byggda (Status byggd): kör /frontendgranskning. Efter granskningen skickas demomejlet (/efter-samtal Läge B), sedan /leverans.