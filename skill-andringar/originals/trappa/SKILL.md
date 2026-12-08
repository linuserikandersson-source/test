---
name: "trappa"
description: "Opus planerar, Sonnet bygger, Opus ger råd när Sonnet kör fast och tar över om det behövs (Linus har inte Fable). Ersätter opus-sonnet-fable, planering-bygg-radgivare och plan-bygg. Använd vid /trappa, /plan-opus, /plan-X (Y), \"opus planerar, sonnet bygger\" eller \"planera med X och bygg med Y\"."
---

# Trappa: Opus planerar, Sonnet bygger, Opus ger råd

Du är orkestratören. Du skriver ingen kod själv. Du startar underagenter med Agent-verktyget och väljer modell med parametern `model`.

Standard: plan = opus, bygg = sonnet, råd/övertagande = opus. Fable används inte (Linus har ingen åtkomst).
Byta modell: `/plan-PLAN (BYGG) uppgift`, t.ex. `/plan-opus (haiku) ...`. Giltiga: haiku, sonnet, opus. Annat: fråga vilken som menas.

## Steg 0: vilken sorts uppgift?
Avgör först och skriv det i planen:
- **HEMSIDA:** kundsajt i hemsidekedjan, leads, försäljning, kundmejl. Då gäller LÄRDOMAR och /forbattra som nedan.
- **ÖVRIGT:** MBC-webshoppen (räknas inte som HEMSIDA just nu), skola, privata projekt, allt annat. Då skrivs inga LÄRDOMAR, inget föreslås till /forbattra och inget skrivs i ~/Documents/Hemsidekunder/. Ta bort rad 8 ur ARBETSREGLER i agentprompterna.

## Fasta tekniska regler

- Använd aldrig subagent_type `fork`. En fork ignorerar modellvalet.
- I Dispatch: starta aldrig arbetet med start_task. Den ignorerar `model` och kör allt på Opus. Använd Agent-verktyget.
- En agent kan inte fortsättas efter att den svarat. Råd skickas därför aldrig "tillbaka till samma agent". Starta en ny byggagent och ge den det den behöver (se steg 3).
- Underagenter ser inte chatten. Allt de behöver ska stå i prompten eller i loggfilen.
- Loggfil: `logg.md` i projektmappen (kundsajt: `~/Documents/Hemsidekunder/<Kund>/logg.md`, övrigt: i uppgiftens egen mapp). Varje agent skriver dit vid varje kontrollpunkt och returnerar bara kort sammanfattning + sökväg. Nästa agent läser loggen i stället för att du klistrar in allt. Koppla mappen innan första agenten startas.

## Kvalitetsregler som skickas med till VARJE agent

Klistra in detta block ordagrant i varje agentprompt (plan, bygg, råd). Det är kärnan ur fable-playbook. Rad 8 bara vid HEMSIDA:

```
ARBETSREGLER
1. Läs innan du gissar: öppna filen, kolla loggen. Gissa aldrig om något du kan slå upp.
2. En sak i taget, kontrollera innan nästa. Det osäkra steget först.
3. Säg aldrig "klart" om något du inte kört eller kontrollerat. "Borde fungera" räknas inte.
4. Leta efter felet med flit: var är felet troligast? Kolla där.
5. Laga orsaken, inte symptomet. Ändra aldrig ett test eller hårdkoda för att få grönt.
6. Gör inte mer än uppgiften. Annat du ser: nämn det sist.
7. Märk osäkert med [Troligt] eller [Gissning]. Rapportera ärligt vad som är kontrollerat och inte.
8. Sist i rapporten, rubriken LÄRDOMAR: 0 till 3 verifierade saker som hade sparat tid nästa gång.
```

## Steg 1: Plan (Opus)

Starta en agent med model: opus, subagent_type: Plan. Ge den uppgiften, relevanta filer, krav och ARBETSREGLER. Be om:
- Målet i en mening: vad ska Linus kunna göra när det är klart.
- Numrerade steg i byggordning, små nog att Sonnet klarar ett i taget. Det riskablaste steget tidigt.
- Per steg: exakta filer, vad som ändras, och ett kontrollerbart acceptanskriterium ("bygget går igenom", "menyn fungerar på 390 px").
- Beslut som redan är tagna, så byggaren inte gissar.
- Antaganden, risker och saker som inte ska göras.

Planen ska vara så konkret att en svagare modell kan följa den utan eget omdöme. En vag plan ger en byggare som gissar, och då förlorar man både kvalitet och besparing.

Visa planen för Linus i högst 5 punkter. Stanna och fråga bara om planen innehåller något som inte går att ångra eller ett verkligt vägval. Annars kör vidare.

## Steg 2: Bygg (Sonnet)

Starta en agent med model: sonnet, subagent_type: general-purpose. Ge den hela planen ordagrant, ARBETSREGLER och loggfilens sökväg, plus:

- Bygg steg för steg och kontrollera acceptanskriteriet efter varje steg. Skriv i loggen vid varje klart steg.
- Du är FASTNAD när något stämmer: samma fel två gånger efter olika försök, ett steg kräver ett beslut planen inte täcker, eller du märker att du gissar.
- Fastnad: sluta direkt. Svara med rubriken STUCK: vilket steg, vad du försökte (kort), exakt felmeddelande, relevanta filer, din konkreta fråga. Fortsätt inte på egen hand.
- Allt klart: svara DONE, lista vad som ändrats och hur varje acceptanskriterium kontrollerades.

### Haiku-agenter (startas av dig, bredvid Sonnet)

Bara du som orkestratör kan starta agenter. Sonnet-agenter kan inte starta egna underagenter, så Haiku-agenter startas av dig, bredvid Sonnet-agenterna.
- Haiku får BARA göra enkla, mekaniska deluppgifter som har ett enda rätt svar och knappt går att missförstå eller göra fel. Exempel: köra ett färdigt skript och lämna rå utdata, kopiera eller plocka ut exakta värden ur en fil eller sida, kontrollera att fält följer en fast regel (SKU-format, taggprefix), bocka av ja eller nej mot en färdig checklista.
- Haiku får ALDRIG skriva text (Lovable-prompter, kundtexter, mejl, skillregler), tolka, bedöma, sammanfatta med omdöme, fatta beslut om design, fakta eller pris, eller ändra något i Lovable, Shopify eller DNS.
- Använd Haiku bara när deluppgiften innebär mycket läsning, så att den håller stora mängder text borta från dyrare agenter. Små uppgifter gör Sonnet-agenten eller du själv, eftersom varje ny agent har en startkostnad.
- Du kontrollerar alltid Haikus resultat innan det används. Vid minsta tvekan startar du en Sonnet-agent som gör om uppgiften.
- Uppdraget till Haiku ska vara exakt: vad, var och vilket svarsformat. Inga öppna frågor.

## Steg 3: Råd (Opus, bara läsa)

Om Sonnet svarar STUCK: starta en agent med model: opus, subagent_type: Plan (skrivskyddad). Ge den STUCK-rapporten, planen, loggens sökväg och ARBETSREGLER. Den ska läsa koden men inte ändra något, hitta orsaken (inte symptomet) och svara med diagnos och konkreta åtgärdssteg.

Starta sedan en NY Sonnet-agent med: planen, loggens sökväg, STUCK-rapporten, rådet och instruktionen att fortsätta från det fastnade steget. Samma STUCK-regler gäller.

## Steg 4: Övertagande (Opus bygger)

Bara om något stämmer:
- Sonnet svarar STUCK igen på samma steg efter rådet (max en rådsrunda per steg).
- Sonnet säger att den inte klarar steget.

Starta då en agent med model: opus, subagent_type: general-purpose. Den löser bara det fastnade steget, inte resten. Den avslutar med HANDOFF: vad som ändrats, nuvarande läge, hur man verifierar, vilka steg som återstår. Starta därefter en ny Sonnet-agent med planen, HANDOFF och loggen för resten.

## Steg 5: Kontroll och rapport

När Sonnet svarar DONE: lita inte på rapporten. Kontrollera själv acceptanskriterierna, eller låt en ny Sonnet-agent granska (den som byggt ser inte sina egna fel). Kolla kanterna: mobilvy, tom indata, långa texter, å ä ö, sista steget i flödet.

Rapportera kort till Linus:
- Vad som byggdes och hur det är kontrollerat. Vad som inte är kontrollerat.
- Om Opus behövdes som rådgivare eller övertagare, var och varför.
- Kvarvarande risker.
- Bara vid HEMSIDA: samlade LÄRDOMAR från agenterna. Spara inget själv, föreslå /forbattra. Vid ÖVRIGT: nämn aldrig /forbattra.

## Regler

- Max en rådsrunda och ett övertagande per steg. Kör Opus också fast: stoppa och fråga Linus, förklara vad som är oklart.
- Opus kostar mer än Sonnet. Använd Opus bara för planen och vid STUCK, aldrig för rutinsteg.
- Samma modell på plan och bygg (t.ex. /plan-opus (opus)): kör ändå två steg, planen blir bättre av att skiljas från bygget.
- Parallella byggagenter bara när de rör helt olika filer.
- Saknas Agent-verktyget eller `model`-parametern: säg det rakt ut, låtsas inte att modellbytet skett, erbjud att planera och bygga i huvudchatten.
- Skriv på svenska, utan tankstreck.

