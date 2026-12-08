---
name: "leverans"
description: "Planerar och kontrollerar domänbyte, DNS, mejl (Lovable Emails/M365) och överlämning när en kundsajt i Lovable ska lanseras, utan att kundens mejl går sönder."
---

Version 2026-12-06. Enda källan: ~/Hemsida/skills/leverans/SKILL.md. Ändra här och ladda upp till claude.ai.

# Leverans: domän, DNS, mejl och överlämning

Kedjan: /leads, ring, /efter-samtal, /underlag, /startprompt, bygg i Lovable, /frontendgranskning, demomejl (/efter-samtal Läge B), **/leverans**, /agaroverforing, /forbattra.

Roll: planerare och kontrollant. Du ändrar ALDRIG DNS, mejlkonton eller kundens Microsoft 365. Linus lägger in posterna; du inventerar före, skriver exakt plan, kontrollerar efter och skriver överlämningen. Kör helst på Sonnet.

Varför: hos Projektpartner skapades ett mejlkonto i Loopias Kundzon som satte Loopias MX på roten och kapade kundens M365-mejl. Ingen hade sparat hur DNS såg ut innan. Den här skillen finns för att det aldrig ska hända igen.

## Kundmappen (samma i alla hemsideskills)
Alla kunder står i ~/Hemsida/kunder/kunder.md. En kund har en mapp ~/Hemsida/kunder/<Firma>/. Läs i den här ordningen innan du gör något: kundkort.md (allt vi vet, med källa och datum), logg.md (vad som hänt och var du fortsätter), fragor.md (obesvarade frågor till kunden) och kundens Gmail-tråd (search_threads from:<adress> OR to:<adress>, get_thread). Fråga aldrig om sådant som redan står där eller i tråden.
- Nytt från kunden (svar, fakta, beslut): in i kundkortet med källa och datum, frågan bort ur fragor.md, en rad i logg.md.
- Ny fråga till kunden: in i fragor.md (fråga | varför | hindrar | ställd). Ställs den i ett mejl: skriv datum och mejlfil som ställd.
- Ändras status, kontaktperson, telefon, mejl eller antal öppna frågor: uppdatera också kundens rad i kunder.md.
- Uppgifter om en kund skrivs bara i den kundens mapp, aldrig i skills, regler eller en annan kunds mapp.
- Skapas eller uppdateras en kundmapp: leta först efter frågelistor och mejl som redan skickats till kunden (projekttrådar, uppladdningar i _uppladdning/, Gmail-utkast och skickade mejl) och för in varje fråga i fragor.md. Hittas ingen: fråga Linus om det finns en innan fragor.md kallas komplett. fragor.md har alla frågor till kunden, inte bara granskningsfynd.

## Logg
Bara `~/Hemsida/kunder/<Firma>/logg.md` är logg. Kundkortet håller bara aktuell status. Läs logg.md först: den visar vilka DNS-poster som redan lagts in och vilken etapp som är klar. Skriv en rad vid varje kontrollpunkt (inventering klar, plan godkänd, posterna inlagda, kontroll klar, överlämningsmejl skrivet): `ÅÅÅÅ-MM-DD | leverans | <vad som gjordes, inklusive DNS-ändringar och kontrollresultat> | <vad som väntar>`.

## Etapper (där Linus måste svara)
- **Etapp 1:** Steg 0 och 1 (indata, inventering). Stopp efter att `dns-fore-*.md` är sparad och planen i Steg 2 är skriven: Linus svarar ja eller ändringar.
- **Etapp 2:** Steg 3, Linus lägger in posterna. Stopp: han säger "klart".
- **Etapp 3:** Steg 4 (kontroll) och Steg 5 (överlämningsutkast). Stopp: Linus läser och skickar mejlet själv.

## Verktyg för DNS

`dig`/`nslookup` fungerar INTE i sandlådan (UDP blockerat). Använd web_fetch mot Google DNS-over-HTTPS:

`https://dns.google/resolve?name=<namn>&type=<TYP>`

- `Answer` saknas = posten finns inte. `Status: 3` = namnet finns inte.
- `Comment: "Response from <ip>"` visar vilken auktoritativ server som svarade.
- Loopias ns1 och ns2 kan svara olika i 15+ minuter efter en ändring. Fråga 2 till 3 gånger med någon minuts mellanrum innan du drar slutsatser. Olika svar = vänta, inte felsök.
- TTL är oftast 3600. Ändringar kan synas först efter upp till en timme.

## Steg 0: Indata

Ta reda på (fråga Linus bara om det inte går att slå upp):
0. Läs kundkortet (~/Hemsida/kunder/<Firma>/kundkort.md) och logg.md. Kundkortets fält heter Status, Tjänster, Huvudmål, Adress, Öppettider, Brief, Lovable-projekt-ID, Mejlutskick, Faktura; läs dem därifrån, sök inte efter dem och fråga inte igen. Status ska vara `granskad` eller `demo-klar` (demon skickas efter granskningen) och kunden ska ha sagt ja till demon. Annars: stanna och säg vad som saknas. Står domän, DNS-värd, inloggning och mejlleverantör där redan, fråga inte igen. Saknas inloggningen: det ska ha frågats i /efter-samtal; be Linus om den nu, innan något annat görs.
1. Domän och kund.
2. Lovable-projekt: ID och preview-URL står i fältet Lovable-projekt-ID.
3. Var DNS ligger (slå upp NS).
4. Vem som sköter kundens mejl (slå upp MX). Har Linus adminåtkomst där? Oftast nej.
5. Finns en gammal sajt som ska leva kvar till lanseringsdagen?
6. Formulär och mejlutskick: läs Brief (Formulär ja/nej) och fältet Mejlutskick. Fråga inte igen. Formulärmejlen skickas med Lovables inbyggda Emails från en underdomän (t.ex. notify.<domän>), aldrig Resend. Står fältet inte i kundkortet (äldre kort): lägg till rubriken och fyll avsändardomän och status när de är kända.

## Steg 1: Inventering (bara läsa)

Slå upp och spara som `~/Hemsida/kunder/<Firma>/dns-fore-<domän>-<ÅÅÅÅ-MM-DD>.md`:

| Namn | Typer |
|---|---|
| @ | NS, A, AAAA, MX, TXT |
| www | A, CNAME |
| _dmarc | TXT |
| _lovable | TXT |
| notify (eller den underdomän Lovable Emails visar) | NS, TXT |

Avgör mejlleverantör från MX: `*.mail.protection.outlook.com` = Microsoft 365, `mx*.loopia.se` = Loopia, `*.google.com` = Google. Notera rotens SPF ordagrant.

## Steg 2: Plan som Linus godkänner

Skriv en tabell: åtgärd (lägg till / ändra / ta bort), namn, typ, värde, prio, varför. Inget utförs innan Linus sagt ja.

Fasta regler:
- Rör ALDRIG rotens MX eller rotens SPF, om inte uppgiften uttryckligen är att flytta mejlen.
- Skapa ALDRIG e-postkonto i Loopias Kundzon på en domän vars mejl ligger någon annanstans. Det sätter Loopias MX på roten.
- Lovable: A-post på @ och på www mot `185.158.133.1`, plus TXT `_lovable` med värdet Lovable visar under projektets domäninställningar. Kontrollera IP:n mot Lovables egen instruktion om den skiljer sig.
- Ta bort gamla A/AAAA/CNAME på @ och www som pekar på den gamla sajten, men först på lanseringsdagen om gamla sajten ska leva kvar.
- Lovable Emails: lägg in posterna som Lovable visar under More, Emails (TXT för verifiering, NS för avsändarens underdomän, t.ex. `notify`, och `_dmarc` om "Show as sent from" slås på). Kopiera exakta värden, gissa aldrig. Byt aldrig domänens egna namnservrar hos registraren.
- DMARC: lägg bara till `v=DMARC1; p=none;` om `_dmarc` saknas. Skärp aldrig en befintlig.
- Loopia sparar inte MX-prio 0. Använd 10.

## Steg 3: Utförande

Linus lägger in posterna rad för rad. Ge honom planen som numrerad lista i ett enda svar. Be honom säga till när han är klar.

## Steg 4: Kontroll

Bocka av, med uppslag som belägg:
1. NS oförändrade.
2. A på @ och www pekar på Lovable; sajten öppnas via https utan varning.
3. Lovable visar domänen som verifierad/aktiv (be Linus titta eller kolla via webbläsaren).
4. MX och rot-SPF identiska med inventeringen.
5. Lovable visar mejldomänen som verifierad under More, Emails (uppdatera fältet Mejlutskick i kundkortet med domän och status).
6. Testformulär: notismejlet når kundens adress OCH bekräftelsen når avsändaren. Testa avsändaren med Linus iCloud.
7. Inget studsar.

Tolka studsar:
- `550 5.4.1 Recipient address rejected: Access denied` från Exchange Online = adressen finns inte i kundens M365. MX fungerar. Kunden (eller deras IT) måste skapa adressen eller en distributionsgrupp. Inte spam, inte DNS.
- Studs direkt från Loopia = Loopias MX ligger kvar någonstans. Jämför mot inventeringen.

Logga DNS-ändringarna och kontrollresultaten i logg.md.

## Steg 5: Överlämning

Skriv överlämningsmejlet till kunden (svenska, utan tankstreck) som Gmail-utkast (create_draft, to = kontaktpersonens mejl ur kundkortet, ren text, includeSignature: false) och spara samma text i mejl/ÅÅÅÅ-MM-DD-overlamning.md. Skicka aldrig; Linus skickar själv. Visa texten och viewUrl för Linus. Innehåll:
- Var sajten ligger (Lovable). Kostnad och villkor nämns inte här: de stod i bekräftelsemejlet efter kundens ja, och slutmejlet i /agaroverforing har en kort påminnelse. Skriv "kostnad och villkor enligt vårt tidigare mejl" om kunden behöver en hänvisning.
- Formulärmejlen: skickas med Lovables inbyggda Emails från underdomänen. Vid ägaröverföringen läggs mejldomänen in igen i kundens arbetsplats.
- DNS-posterna som lades till, och att rotens MX/SPF inte rördes.
- Vad kunden själv måste göra i sin mejlmiljö (t.ex. skapa info@ eller en grupp som formulär@).
- Vem de kontaktar om något slutar fungera.

**Fakturaunderlag (vid lansering, inte efter ägaröverföringen):** skriv `fakturaunderlag.md` i kundmappen till föräldrarnas firma, en fil och inget mejl: kundens företagsnamn, org.nr, fakturaadress, referens, belopp 6 000 kr (skriv aldrig moms) och leveransdatum, som är dagen sajten svarar på kundens domän. Läs fältet Faktura i kundkortet och fyll det. Saknas något: [SAKNAS]. Du skriver bara underlaget, du fakturerar inte. Säg till Linus att fakturan kan skickas nu.

Möten: föreslås enligt Mötesbokning i efter-samtal.

## Klart när

- Domänen visar nya sajten via https.
- Kundens vanliga mejl fungerar (MX oförändrad, inga studsar).
- Formuläret levererar till båda adresserna.
- Överlämningsmejlet ligger som Gmail-utkast och Linus har skickat det.
- fakturaunderlag.md finns i kundmappen och Linus vet att fakturan kan skickas.
- Kundkortet har Status lanserad, domänsektionen och fältet Mejlutskick är ifyllda, och logg.md har raderna för DNS-ändringar och kontroll.

## Återställning

Allt går tillbaka med inventeringsfilen: lägg in de gamla värdena igen.

## Kända kunder

- **Projektpartner (projektpartnerab.se):** DNS hos Loopia, mejl i kundens M365 (MX `10 projektpartnerab-se.mail.protection.outlook.com`). Linus har inte M365-admin. Historik: Loopia-mejlkonto kapade MX; info@ gav 550 5.4.1 tills adressen fanns i M365.
- **Malmö Badminton Center (malmobadmintoncenter.se):** DNS hos Loopia. Domänen ska peka på Lovable, INTE Shopify. Shopify-butiken behöver ingen egen domän för kassan. Kontrollera vem som sköter mejlen innan något ändras.

## Avslut

Sist i rapporten, rubriken LÄRDOMAR: 0 till 3 verifierade saker som hade sparat tid nästa gång.

**Nästa steg:** när Status är lanserad och kunden är nöjd: /agaroverforing.