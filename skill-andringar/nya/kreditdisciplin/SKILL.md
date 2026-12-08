---
name: "kreditdisciplin"
description: "Regler som håller nere Linus kredit- och tokenförbrukning. Läs den innan du startar en uppgiftssession, spawnar en underagent, väljer modell, läser stora filer, kör en byggkoll, genererar flera varianter av något eller läser långa chattar och transkript. Gäller alla flerstegsuppgifter, särskilt Lovable- och Shopify-projekt och matte-pluginen. Gäller inte korta enstegsfrågor: svara direkt på dem."
---

# Kreditdisciplin

Linus har gjort slut på två fulla veckogränser. Orsaken var aldrig en enskild tung uppgift, utan många kalla sessioner som gjorde om samma arbete, fel modell, och agenter som läste mer än de behövde. Följ reglerna nedan utan att fråga.

## 1. Modellen måste sättas där den biter

`mcp__dispatch__start_task` **ignorerade sin `model`-parameter** när detta testades (två tester): uppgifter startade den vägen ärvde den anropande sessionens modell, ofta Opus. Det gäller bara i Dispatch och kan ha ändrats, så kontrollera vilken modell en uppgift faktiskt fick första gången du använder verktyget.

**Agent-verktygets `model`-parameter fungerar.** Använd den. Planera i chatten, bygg i en agent med `model: "sonnet"`. En Sonnet-agent når också den inbyggda webbläsaren.

Starta bara ett Dispatch-fönster när Linus ska kunna följa arbetet medan det pågår. Säg då till honom att han kan sätta modellen själv.

Fable är dyrast. Bara när något kört fast, och fråga först.

**Haiku-agenter.** Bara chefen i Dispatch (Opus) kan starta agenter. Sonnet-agenter kan inte starta egna underagenter. Haiku-agenter startas därför av chefen, bredvid Sonnet-agenterna.
- Haiku (den enda fullständiga regeln, andra skills hänvisar hit) får BARA göra enkla, mekaniska deluppgifter som har ett enda rätt svar och knappt går att missförstå eller göra fel. Exempel: köra ett färdigt skript och lämna rå utdata, kopiera eller plocka ut exakta värden ur en fil eller sida, kontrollera att fält följer en fast regel (SKU-format, taggprefix), bocka av ja eller nej mot en färdig checklista.
- Haiku får ALDRIG skriva text (Lovable-prompter, kundtexter, mejl, skillregler), tolka, bedöma, sammanfatta med omdöme, fatta beslut om design, fakta eller pris, eller ändra något i Lovable, Shopify eller DNS.
- Använd Haiku bara när deluppgiften innebär mycket läsning, så att den håller stora mängder text borta från dyrare agenter. Små uppgifter gör Sonnet-agenten eller chefen själv, eftersom varje ny agent har en startkostnad.
- Den som delegerar kontrollerar alltid Haikus resultat innan det används. Vid minsta tvekan gör Sonnet om uppgiften.
- Uppdraget till Haiku ska vara exakt: vad, var och vilket svarsformat. Inga öppna frågor.

## 2. Läs aldrig mer än du behöver

Det här är det största enskilda spararen i själva arbetet. Samma gäller dig själv: har du läst en stor fil en gång, läs inte om den utan skäl, och läs långa filer i delar eller sök i dem.

**Låt skript läsa, inte agenter.** Ett skript är en liten textfil med instruktioner, oftast Python, som datorn kör. Skillnaden: läser en agent en fil på 230 000 tecken hamnar hela innehållet i dess sammanhang och kostar därefter. Låter man ett skript läsa filen och agenten bara titta på utskriften, till exempel "tre ändringar hittade, alla tester gröna", kostar samma arbete nästan ingenting. Finns ett skript redan, använd det. Ska samma sak göras om flera gånger, bygg ett.

**Sök i stället för att läsa.** En sökning ger tillbaka träffraderna, inte hela filen. Ska du veta om en text finns i nio filer är det nio sökningar, inte nio läsningar.

**Lägg svaret i prompten.** Den billigaste filen är den som aldrig öppnas. Vet du redan vad som gäller, klistra in de raderna i uppdraget i stället för att hänvisa till en fil.

**Säg vilka filer som får läsas.** Lämnas det öppet läser agenten omkringliggande filer för säkerhets skull. Namnge de relevanta och säg att resten ska lämnas.

**Dela upp stora dokument.** Ett dokument om allt tvingar fram en läsning av allt. Många små filer med tydliga namn och ett register överst gör att bara den relevanta öppnas.

## 3. En session per projekt, inte per ändring

Kontrollera om det redan finns en session för samma projekt innan du startar en ny. En varm session vet redan hur koden ser ut. Skriv i meddelandet vad agenten redan läst, så den inte läser om det.

## 4. Aldrig starta om en session som dog på en gräns

En session som dör på en gräns har spenderat allt och levererat ingenting. Återuppta den. Instruera långa uppgifter att spara delresultat löpande och att färdigställa innan den sista rapporten skrivs.

## 5. Ingen byggkoll som reflex

Kör testerna, inte en fullständig genomgång. Full byggkoll bara när något faktiskt gått sönder, eller när Linus ber om den.

## 6. Ett exempel, inte åtta

Generera aldrig flera kompletta varianter för att Linus ska välja. Skriv förslagen som text, eller bygg ett enda exempel. En gång kostade åtta HTML-filer sex procent av veckogränsen på en fråga.

## 7. Parallellt gör det snabbare, inte billigare

Varje agent betalar sin egen uppstart. Kör parallellt bara när uppgifterna rör olika filer, två agenter har redan krockat i samma filer en gång.

Låt däremot gärna en annan agent granska det en byggt. Den som byggt något ser inte sina egna fel. Det är en kvalitetsvinst, inte en besparing.

## 8. Håll uppdragen små

Ett uppdrag med sju ändringspunkter gånger tio filer blev nästan sexhundra turer och gick inte i mål. Dela upp efter fil eller efter ändring.

## 9. Fråga inte transkript i onödan

Läs när en uppgift är klar, inte för att se hur det går.

## 10. Säg när något är klart nog

Har ett projekt fått många omgångar i rad om formuleringar och detaljer, säg det rakt ut i stället för att fortsätta förbättra.

