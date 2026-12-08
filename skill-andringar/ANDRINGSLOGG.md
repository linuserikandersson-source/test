# Ändringslogg (2026-12-08)

Originalen ligger orörda i `originals/`. Ändrade versioner i `nya/`. En diff per skill: `diff-<skill>.txt`.
Backa en skill: kopiera `originals/<skill>/SKILL.md` över den installerade. Namn är oförändrade.

## underlag
- Description: lade till triggers (kunden har svarat/skickat material, "påminn kunden") så den startar utan /underlag.
- Kundmappen-blocket komprimerat (ca 900 tecken kortare), samma regler.

## agaroverforing
- Description: lade till triggers ("flytta projektet till kunden", "överlämna sajten").
- "Första testfall" med kundnamn, domän och DNS-värden ersatt av en generell rad. Kunduppgifter hör hemma i kundens logg.md.
- Kundmappen-blocket komprimerat, samma regler.

## kreditdisciplin
- Description: lade till triggers och en gräns ("gäller inte korta enstegsfrågor").
- Påståendet om Dispatch/`start_task` markerat som testat och möjligen inaktuellt, med uppmaning att kontrollera.
- Lade till: läs inte om stora filer du redan läst.
- Haiku-reglerna utpekade som den enda fullständiga källan.

## shopify-mejlmallar
- Description: fler triggers ("fel adress i mejlen", enskild mening).
- Lade till genväg: en liten ändring i en mall behöver inget skript.

## trappa
- Description: lade till när den ska/inte ska användas.
- Haiku-blocket (identiskt med kreditdisciplin) ersatt av en kort version med hänvisning. ARBETSREGLER-blocket är kvar ordagrant, eftersom underagenter inte ser skills.

## fable-playbook
- Description: avgränsad till flerstegsuppgifter, så den inte laddas för enkla frågor.
- Borttaget: punkten "Hålla med för att vara trevlig" (ligger redan i dina användarinställningar).
- Kortat raden om krediter.

## Inte gjort
- Namnet fable-playbook oförändrat (byte ändrar /kommandot).
- Ingen sammanslagning av skills.
- Samma Kundmappen-block ligger kvar i långt format i efter-samtal, startprompt, frontendgranskning, leverans och forbattra (de var över 7).
- Ingen testkörning av skillarna, bara textändringar.

# Omgång 2: resten av kedjan

Backa: kopiera `originals/<skill>/SKILL.md` över den installerade. Diff per skill i `diff-<skill>.txt`.

## leverans
- Description: triggers ("lanseras", "peka domänen", "gå live", kunden sagt ja till demon).
- Kundmappen-blocket komprimerat, samma regler.
- Avsnittet "Kända kunder" (kundnamn, domäner, MX-värden) ersatt av "Lärdomar från tidigare leveranser" utan namn. Samma två lärdomar finns kvar: M365-mejl/550 5.4.1, och Lovable-ska-peka-på-Lovable-inte-Shopify.
- Intro-meningen utan kundnamn.

## efter-samtal
- Description: triggers för samtalsanteckningar ("jag ringde X", "de sa ja", "kanske", "nej tack").
- Kundmappen-blocket komprimerat.
- **Omdömesändring:** ordgränsen för kundmejlet 250 -> 300 ord. Skälet: process, pris, villkor och åtta frågor ryms inte i 250. Backa denna rad om du vill behålla 250.

## startprompt, frontendgranskning, forbattra
- Description: triggers så de startar utan exakt kommando.
- Kundmappen-blocket komprimerat, samma regler.

## Inte gjort
- hitta-leads: oförändrad (har redan bra triggers, inget Kundmappen-block, betyg 8).
- Skillarnas sakinnehåll i övrigt orört. Ingen testkörning.
- efter-samtal (ca 16 000 tecken), frontendgranskning (ca 20 500) och startprompt (ca 15 000) överskrider forbattras eget tak på ca 9 000 tecken per skill. Jag har inte delat dem, det vore en större ombyggnad.

# Testresultat (omgång 3)
- Statiska kontroller: alla 11 skills har oförändrat namn och giltig frontmatter. Borttagna rader är bara de avsedda (kundnamn, kopierade Haiku-regler, långa Kundmappen-block).
- Triggertest (simulerat av Sonnet som läser beskrivningar, 28 meddelanden, 1 körning): gamla beskrivningar 26/28, nya 28/28. De två som rättades: "kan vi starta bygget" (gamla gav underlag, nya startprompt) och ett flerstegsbygge (gamla gav ingen skill, nya fable-playbook). Rådata i test/result-trigger-*.json.
- Provkörning efter-samtal (1 körning per version, inga verktyg): gammal 270 ord (bröt sin egen 250-gräns), ny 295 ord (inom 300). Båda: rätt pris, villkor, grafisk-manual-fråga först, ingen fråga om redan känd info. Rådata i test/mail-*.txt.
- Ej testat: leverans-planen, startprompt, frontendgranskning, forbattra, underlag, agaroverforing, kreditdisciplin, trappa, shopify-mejlmallar i faktisk drift (kräver Mac, Gmail, Lovable, Shopify).
