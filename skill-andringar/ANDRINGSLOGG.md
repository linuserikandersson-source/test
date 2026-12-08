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
