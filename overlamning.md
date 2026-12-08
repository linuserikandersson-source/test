# Överlämning från tidigare chatt

Du tar över ett pågående arbete från en annan chatt. Den här texten är allt du vet om det. Fortsätt där arbetet slutade, fråga inte om sådant som redan står här, och upprepa inte sådant som redan är avgjort eller testat.

## Kortversion
Linus har många skills (ca 70) och bad mig granska, ranka och förbättra de han använder. Jag har skrivit om 11 skills i hemsidekedjan, Shopify-skills och arbetssätts-skills, testkört dem (triggning och en provkörning) och rankat om. Allt ligger committat och pushat på grenen `claude/zealous-lovelace-7uz3ae` i repot `linuserikandersson-source/test` i mappen `skill-andringar/`. De nya skillarna är INTE installerade hos Linus: han måste ladda upp `.skill`-filerna själv. Nästa steg: fråga vad han vill göra härnäst (se Nästa steg).

## Mål
Linus vill ha ordning på sina skills: behålla de som han använder, förbättra dem, och sänka kredit- och tokenkostnaden. Han arbetar med allt kopplat till hemsidor (kundsajter i Lovable, leads, försäljning), MBC-webshop i Shopify (Malmö Badminton Center), skola (matte, fysik, kemi, franska glosor) och läser morgonskillen varje dag.

## Läget just nu
Klart:
- Alla skills genomgångna och rankade (se Resultat).
- 11 skills omskrivna: underlag, agaroverforing, kreditdisciplin, shopify-mejlmallar, trappa, fable-playbook (omgång 1) samt leverans, efter-samtal, startprompt, frontendgranskning, forbattra (omgång 2).
- Testat: statiska kontroller, simulerat triggertest, en provkörning av efter-samtal (gammal mot ny).
- Allt committat och pushat. Ingen PR skapad.
Inte gjort: morgon (Linus sa uttryckligen att den skulle lämnas), hitta-leads (redan bra), matte/fysik/kemi (ligger i ett plugin, ej genomlästa), delning av de tre långa skillarna, sammanslagning av skills, namnbyte av fable-playbook.

## Nästa steg
1. Linus laddar upp `.skill`-filerna där han hanterar skills (Claude kan inte spara skills i hans profil härifrån). Tills dess gäller hans gamla versioner.
2. Fråga vad han vill göra härnäst. Rimliga kandidater, i den ordning jag skulle föreslå: (a) `morgon` (326 rader, ca 8 000 tokens per dag, full av dagsspecifika anekdoter; kan bli ca 120 rader med källistan i en separat referensfil), (b) slå ihop fable-playbook och kreditdisciplin till en kort skill, (c) dela efter-samtal, frontendgranskning och startprompt som är 15 000 till 20 500 tecken (forbattras eget tak är ca 9 000), (d) stänga av irrelevanta skills.
3. Enligt Linus preferenser: föreslå relevant befintlig skill FÖRST och vänta på svar innan något utförs (skill-creator används för att granska och förbättra skills).

## Resultat och slutsatser från chatten
Ranking (relevans x kvalitet, 1 till 10), före och efter omskrivning. Poängen efter är en gissning, stöd finns bara där testet visade något:

| Skill | Före | Efter |
|---|---|---|
| overlamning | 8,5 | 8,5 (orörd) |
| efter-samtal | 8 | 8,5 |
| hitta-leads, lagg-upp-racket, rea, glosor, study-summary | 8 | 8 (orörda) |
| frontendgranskning | 8 | 8 |
| startprompt | 7,5 | 8 |
| leverans | 7,5 | 8 |
| forbattra | 7,5 | 8 |
| underlag, agaroverforing, kreditdisciplin, shopify-mejlmallar | 7 | 7,5 |
| trappa | 6,5 | 7 |
| fable-playbook | 6 | 7 |
| morgon | 6 | 6 (orörd) |

Skillar som ansågs irrelevanta för Linus: apify-* (5 st), python-testing (825 rader), security-review, seo, accessibility, design-system, codebase-onboarding, search-first, verification-loop, browser-qa, import-memory, find-skills, morning (dubblett/annan skill än morgon). Jag kan inte stänga av dem, Linus gör det i sina skill-inställningar.

Problem jag hittade i skillarna (källa: läste SKILL.md för 19 skills i `/root/.claude/skills/synced/<id>/`):
- Samma långa "Kundmappen"-block kopierat in i 8 skills (ca 2 000 tecken var).
- Tre skills gör delvis samma jobb: fable-playbook, kreditdisciplin, trappa (identiskt Haiku-block, kopierade ARBETSREGLER).
- Sex kedjeskills hade beskrivningar utan triggerfraser.
- leverans och agaroverforing innehöll kundnamn, domäner och DNS-värden, trots att forbattra förbjuder det.
- efter-samtal: ordgräns 250 går inte att hålla med process, pris, villkor och åtta frågor.
- Skillarna beror på filer på Linus Mac (`~/Hemsida/_byggregler.md`, `_designregler.md`, `_verktyg/*.py`, kundmappar) som inte finns i molnsessioner.
- kreditdisciplins påstående att Dispatch `start_task` ignorerar `model` är testat tidigare men kan vara inaktuellt.

Testresultat (källa: `skill-andringar/test/`):
- Triggertest, simulerat av Sonnet som läste beskrivningar, 28 meddelanden, en körning per version: gamla beskrivningar 26/28, nya 28/28. Rättade fall: "kan vi starta bygget nu" (gammal gav underlag, ny startprompt) och ett flerstegsbygge (gammal ingen skill, ny fable-playbook). Detta är en simulering, inte riktig triggning.
- Provkörning efter-samtal (en körning per version, inga verktyg): gammal 270 ord (bröt sin egen 250-gräns), ny 295 ord (inom 300). Båda hade rätt pris, villkor och grafisk-manual-fråga först.
- Statiskt: alla 11 skills har oförändrat namn och giltig frontmatter, bara avsedda rader borttagna.
- Ej testat i drift: leverans-planen, startprompt, frontendgranskning, forbattra, underlag, agaroverforing, kreditdisciplin, trappa, shopify-mejlmallar (kräver Mac, Gmail, Lovable, Shopify).

## Beslut som är fattade
- Omfattning omgång 1: alla skills med betyg 7 eller lägre utom morgon (Linus beslut). Omgång 2: leverans och övriga kedjeskills (efter-samtal, startprompt, frontendgranskning, forbattra) efter Linus ja. hitta-leads lämnades orörd.
- Originalen sparas orörda i `skill-andringar/originals/`, nya i `nya/`, diff per skill i `diff-<skill>.txt`, logg i `ANDRINGSLOGG.md`, så Linus kan backa.
- Skillnamn ändras inte (ändrar kommandot), därför heter fable-playbook kvar.
- Omdömesändring: kundmejlets ordgräns i efter-samtal 250 till 300 ord (backa raden om Linus vill ha 250).
- trappa behåller ARBETSREGLER-blocket ordagrant (underagenter ser inte skills), men Haiku-reglerna hänvisar nu till kreditdisciplin avsnitt 1.
- Commit och push gjordes för att en stop-hook bad om det. Ingen PR (Linus har inte bett om en).

## Valda bort
- Sammanslagning/radering av skills: gjordes inte, Linus bad om "fixa", och det ändrar hur han använder dem. Kan föreslås igen.
- Namnbyte av fable-playbook: Linus har inte Fable, namnet är missvisande, men namnbyte ändrar kommandot. Frågas först.
- Att läsa varje skill på djupet för de orörda: bara beskrivningar lästes för apify-*, seo m.fl.

## Testat som inte fungerade
- Verktyget save_skill finns inte i sessionen: skills kan inte sparas direkt i Linus profil, därför skickas `.skill`-filer.
- Flera MCP-servrar misslyckades ansluta (apify, amplitude, hex, asana, atlassian, clickup, linear, monday, notion, slack: ERR_PROXY_TUNNEL 403; bigquery kräver autentisering). Påverkade inte arbetet.

## Fakta, namn och värden
- Repo: `linuserikandersson-source/test`, gren `claude/zealous-lovelace-7uz3ae`, arbetsmapp `/home/user/test`.
- Skillkälla (synkad): `/root/.claude/skills/synced/7353e708-005b-4714-b5da-8c9080a7b7d5_747a1408-3562-4e0d-8237-ca4699a7dbb2/` (plugin matte/fysik/kemi ligger under `/root/.claude/plugins/synced/<samma id>/matte/`).
- Paketering: `python3 -m scripts.package_skill <skillmapp> <utmapp>` från skill-creator-mappen.
- Testfiler: `skill-andringar/test/` (queries.txt, skills-old.txt, skills-new.txt, result-trigger-old.json, result-trigger-new.json, mail-old.txt, mail-new.txt, mailtask.md, lost-<skill>.txt).
- Hemsidekedjan (Linus egen): /leads (hitta-leads), ring, /efter-samtal, /underlag, /startprompt, bygg i Lovable, /frontendgranskning, demomejl (efter-samtal läge B), /leverans, /agaroverforing, /forbattra. Pris till kund 6 000 kr (aldrig moms nämnd), Lovable ca 250 kr/mån betalas av kund, ändringar efter överlämning 350 kr/h.
- Skillarna refererar `~/Hemsida/kunder/<Firma>/` (kundkort.md, logg.md, fragor.md) och `~/Hemsida/_byggregler.md`, `_designregler.md`, `_forbattringar.md`.

## Filer och material
- Användaren har redan fått som filer: `ANDRINGSLOGG.md` och `.skill`-filerna för underlag, agaroverforing, kreditdisciplin, shopify-mejlmallar, trappa, fable-playbook, leverans, efter-samtal, startprompt, frontendgranskning, forbattra. De ligger också på grenen ovan.
- Användaren bifogar inget i nya chatten. Allt finns i repot.

## Krav och preferenser för den här uppgiften
- Redovisa ändringar så Linus kan ta tillbaka dem.
- Rak och ärlig rådgivare, utmana svaga antaganden, betygsätt 1 till 10, märk osäkert med [Troligt] eller [Gissning], inga artighetsfraser, obekväma svaret först.
- Föreslå befintlig skill först och vänta på svar innan utförande.
- Säg till när chatten är lång (den var det) och föreslå /overlamning.
- Håll nere kostnaden (kreditdisciplin): läs inte stora filer i onödan, sök, delegera inte i onödan.
- Svenska, inga tankstreck i skillar.

## Rättelser från användaren
Inga uttryckliga rättelser. Linus preciserade scope: lämna morgon orörd, behåll skolskillen, han läser morgonskillen dagligen och vet inte vad de skills han inte själv byggt gör.

## Öppna frågor
- Vill Linus att morgon trimmas (ur scope hittills)?
- Vill han att fable-playbook och kreditdisciplin slås ihop, och att fable-playbook byter namn?
- Vill han att efter-samtal, frontendgranskning och startprompt delas (de är över 15 000 tecken)?
- Har han laddat upp de nya `.skill`-filerna?
- matte/fysik/kemi är inte granskade.

## Lovat men inte gjort
- Inget uttryckligt löfte kvar. Förslaget "vill du att jag tar morgon, sammanslagning eller delning" är obesvarat.

## Små men viktiga detaljer
- Börjar nya chatten med denna överlämning: den gamla chattens första del var fullt synlig för mig.
- trappa-risk: Haiku-reglerna finns nu bara i kreditdisciplin. Laddas den inte kan trappa sakna dem.
- Triggertestet och provkörningen var små (en körning per version), betygen är gissningar.
- Stop-hook i miljön ber om commit och push när det finns ospårade filer.
