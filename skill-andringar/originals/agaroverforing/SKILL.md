---
name: "agaroverforing"
description: "Planerar och kontrollerar flytten av en lanserad kundsajt från Linus Lovable-arbetsplats till kundens egen, så att domän, hemligheter och formulär fungerar efteråt, och skriver slutmejlet."
---

Version 2026-12-06. Enda källan: ~/Hemsida/skills/agaroverforing/SKILL.md. Ändra här och ladda upp till claude.ai.

# Ägaröverföring

Kedjan: /leads, ring, /efter-samtal, /underlag, /startprompt, bygg i Lovable, /frontendgranskning, demomejl (/efter-samtal Läge B), /leverans, **/agaroverforing**, /forbattra.

Du är planerare och kontrollant. Linus och kunden gör flytten. Du inventerar före, ger steglista och kontrollerar efter. Kundmejl skapas som Gmail-utkast (create_draft, to = kontaktpersonens mejl ur kundkortet, ren text, includeSignature: false) och samma text sparas i `mejl/ÅÅÅÅ-MM-DD-<typ>.md` som logg. Skicka aldrig (ingen send_message, reply eller forward). Linus skickar alla mejl själv. Visa texten och viewUrl för Linus.

## Kundmappen (samma i alla hemsideskills)
Alla kunder står i ~/Hemsida/kunder/kunder.md. En kund har en mapp ~/Hemsida/kunder/<Firma>/. Läs i den här ordningen innan du gör något: kundkort.md (allt vi vet, med källa och datum), logg.md (vad som hänt och var du fortsätter), fragor.md (obesvarade frågor till kunden) och kundens Gmail-tråd (search_threads from:<adress> OR to:<adress>, get_thread). Fråga aldrig om sådant som redan står där eller i tråden.
- Nytt från kunden (svar, fakta, beslut): in i kundkortet med källa och datum, frågan bort ur fragor.md, en rad i logg.md.
- Ny fråga till kunden: in i fragor.md (fråga | varför | hindrar | ställd). Ställs den i ett mejl: skriv datum och mejlfil som ställd.
- Ändras status, kontaktperson, telefon, mejl eller antal öppna frågor: uppdatera också kundens rad i kunder.md.
- Uppgifter om en kund skrivs bara i den kundens mapp, aldrig i skills, regler eller en annan kunds mapp.
- Skapas eller uppdateras en kundmapp: leta först efter frågelistor och mejl som redan skickats till kunden (projekttrådar, uppladdningar i _uppladdning/, Gmail-utkast och skickade mejl) och för in varje fråga i fragor.md. Hittas ingen: fråga Linus om det finns en innan fragor.md kallas komplett. fragor.md har alla frågor till kunden, inte bara granskningsfynd.

## Börja här

Läs `~/Hemsida/kunder/<Firma>/kundkort.md` och `logg.md` först. Kundkortets fält heter Status, Tjänster, Huvudmål, Adress, Öppettider, Brief, Lovable-projekt-ID, Mejlutskick (Lovable Emails; domän, status) och Faktura; läs dem därifrån och fråga inte om sådant som redan står där. Bara logg.md är logg, kundkortet håller bara aktuell status. Logg.md visar vilken etapp som redan är gjord: fortsätt därifrån. Skriv en rad i logg.md vid varje kontrollpunkt: `ÅÅÅÅ-MM-DD | agaroverforing | <vad som gjordes> | <vad som väntar>`. Saknas mappåtkomst, begär den med `request_cowork_directory`.

Förutsättning: Status `lanserad` (leverans klar) och kunden har sagt att de är nöjda. Kontrollera att svaret finns: search_threads med from:<kundens adress> OR to:<kundens adress>, läs med get_thread. Finns inget svar, stanna och säg det.

## Etapper (där Linus och kunden måste svara)
- **Etapp 1:** Steg 1 (inventering) och Steg 2 (kundmejlet som utkast). Stopp: Linus skickar mejlet, kunden skapar konto och ger åtkomst. Gå inte vidare förrän Linus säger "kunden har gett åtkomst".
- **Etapp 2:** Steg 3 (flytten), steg för steg med Linus och kunden. Stopp efter varje steg Linus ska utföra eller kunden ska göra: vänta på "klart".
- **Etapp 3:** Steg 4 (kontroll). Stopp: Linus bekräftar de punkter som bara han kan se.
- **Etapp 4:** Steg 5 (slutmejl, kontroll av fakturaunderlag, status).

## Vad Lovables dokumentation säger

Kontrollerat 2026-11-26. Läs om sidorna vid varje körning, de ändras.
- Egen domän kräver betald plan. Källa: https://docs.lovable.dev/features/custom-domain
- Remix skapar en kopia och för inte med databasdata, hemligheternas värden, egna domäner, publicerat läge, medarbetare eller kopplingar (Git, connectors). Hemligheternas namn följer med. Remix går inte om projektet skickar mejl från egen domän. Källa: https://docs.lovable.dev/features/projects/remix.md
- Flytta projektet (Move project): databas, poster, användare, lagring, edge functions och egna Secrets följer med. Mejldomänen, connectors och Git kopplas bort, och mejldomänen måste läggas in igen i den nya arbetsplatsen av en admin där. Källa: https://docs.lovable.dev/features/projects/move-project.md (läst 2026-12-05).
- Domän som redan används i en annan arbetsplats: i den nya väljs "Connect anyway", och den blir aktiv först när den gamla slutat servera domänen. Koppla därför bort den i Linus arbetsplats. Källa: custom-domain, FAQ.

## Steg 1: Inventering före flytt

Spara som `fore-flytt-<ÅÅÅÅ-MM-DD>.md` i kundmappen:
- Egen domän och dess status i Lovable.
- Hemligheter och miljövariabler: bara NAMN, aldrig värden.
- Lovable Cloud/databas och om det finns data.
- Edge functions.
- Kopplingar och mejlutskick: notera vilka connectors som finns (de kopplas bort vid flytten) och mejldomänen under More, Emails (fältet Mejlutskick). Databasen i Lovable Cloud följer med projektet.
- GitHub-koppling.
- Publicerad URL.

Varning: egen domän, hemligheter och Lovable Cloud följer kanske inte med automatiskt [Gissning]. Därför testas allt efter flytten.

## Steg 2: Kundens del

Skriv ett kort kundmejl med steg till kunden, som Gmail-utkast och logg i mejl/. Kostnad och villkor står i bekräftelsemejlet från /efter-samtal, så skriv inga siffror här.
1. Skapa ett Lovable-konto med företagets mejl, inte en privat.
2. Välj en plan som räcker för egen domän.
3. Ge Linus tillgång enligt Lovables flytt-flöde.
4. Om sajten har formulär: kunden behöver betald plan och ska vara admin eller ägare i sin arbetsplats, eftersom mejldomänen läggs in igen där efter flytten (se Steg 3).

Kunden ska äga kontot och betalningen.

## Steg 3: Flytten

Gör flytten enligt Lovables dokumentation. Led Linus och kunden steg för steg. Hemligheternas värden läggs in på nytt av den som har dem.

Mejldomänen kopplas bort vid flytten. Ta bort den i Linus arbetsplats, lägg in den igen under More, Emails i kundens arbetsplats, och Linus lägger in de nya posterna Lovable visar i kundens DNS enligt samma regler som i /leverans (rotens MX och SPF rörs aldrig, värden kopieras exakt). Testa formuläret efteråt. Efter flytten finns inget konto hos Linus som sajten behöver.

## Steg 4: Kontroll efter flytt, med belägg

- Domänen visar sajten via https.
- Lovable visar domänen som aktiv i nya arbetsplatsen.
- Formuläret levererar till kundens adress och en bekräftelse går till avsändaren (testa med Linus iCloud).
- Hemligheterna finns med namn.
- Formulärmejlen fungerar från kundens arbetsplats och mejldomänen är verifierad där.
- Linus egen arbetsplats har inte kvar en publicerad kopia på domänen.
- Mejldomänen är borttagen ur Linus arbetsplats.

Skriv vad du faktiskt såg, inte vad du antar.

## Steg 5: Avslut

1. Slutmejl till kunden som Gmail-utkast och logg i mejl/. Kort påminnelse, inga nya villkor: sajten är era, Lovable betalas av er enligt bekräftelsemejlet, inget ansvar från Linus från och med nu, ändringar görs enligt villkoren i bekräftelsemejlet, hur de når Linus. Skriv inga priser eller timpriser i mejlet, hänvisa till bekräftelsemejlet.
2. Fakturaunderlaget skrivs redan vid lansering i /leverans (Steg 5), eftersom kunden betalar vid lansering och inte efter flytten. Kontrollera bara att fakturaunderlag.md finns och att fältet Faktura är ifyllt. Saknas det: skriv det enligt /leverans och säg till Linus att fakturan inte är skickad.
3. Sätt Status `overlamnad` i kundkortet och skriv i logg.md.

## Klart när

- `fore-flytt-<datum>.md` finns.
- Alla punkter i steg 4 är bekräftade med belägg.
- Kundmejlet och slutmejlet ligger som Gmail-utkast och i mejl/, fakturaunderlaget som fil i kundmappen och fältet Faktura är ifyllt.
- Kundkortet har Status `overlamnad` och logg.md har en rad per etapp.

## Första testfall

Projektpartner AB (projektpartnerab.se, A 185.158.133.1 Lovable, MX 10 projektpartnerab-se.mail.protection.outlook.com). Där återstår bara flytten till en annan Lovable-arbetsplats. Rör inte MX: mejlet ligger hos Microsoft. Läget står i ~/Hemsida/kunder/Projektpartner/logg.md.

## Avslut

Sist i rapporten, under rubriken LÄRDOMAR: 0 till 3 verifierade saker som hade sparat tid nästa gång. Skriv bara det du faktiskt sett. Spara inget själv, Linus granskar först.

**Nästa steg:** /forbattra, med LÄRDOMAR från den här rapporten och från kundens projekt.