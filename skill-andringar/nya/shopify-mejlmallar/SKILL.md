---
name: "shopify-mejlmallar"
description: "Ändrar Shopifys aviseringsmallar billigt: mallarna hålls som filer utanför Lovable, ändringarna görs av ett Python-skript med kontroll av Liquid, och bara färdiga mallar klistras in i admin. Använd vid /mejlmallar, \"ändra orderbekräftelsen\", \"fixa hämtmejlet\", \"lägg till text i Shopify-mejlen\", \"fel adress i mejlen\" eller annan ändring av kundmejl och aviseringar från Shopify, även när bara en enskild mening ska ändras."
---

# Shopifys mejlmallar, billigt

Shopifys Admin API har **inga mutationer för aviseringsmallar**. Det går inte att skriva dem via API. Enda vägen in är malleditorn i admin.

Det dyra är dock inte inklistringen. Det dyra är att resonera sig genom tusen rader HTML per mall, gånger antalet mallar, gånger varje ändringspunkt. Den här skillen flyttar tankearbetet till kod så att det görs en gång.

## Regel noll: undvik mallen om det går

Innan du rör en mall, kolla om texten kan läggas i ett fält som Shopify själv stoppar in i mejlet. Instruktionen för lokal upphämtning är exemplet: den ligger i leveransinställningarna och hamnar i hämtmejlet automatiskt, utan en rad HTML.

Produktbeskrivningar, upphämtningsinstruktioner, policytexter och butiksuppgifter går alla in i mejlen utan malländring. Använd dem först. En malländring är sista utvägen.

Samma sak med adresser: sidfoten skriver ut butikens kontaktadress. Fel adress i varje mejl löses genom att byta kontaktadress i inställningarna, inte genom att redigera tio mallar.

## Var filerna ligger

**Inte i ett Lovable-projekt.** Att skriva filer i Lovable går via deras agent och drar Lovable-krediter, som är den knappa resursen. Mejlmallarna är dessutom butikskonfiguration och inte webbplatsens kod.

Lägg dem i en egen mapp på datorn, till exempel `~/Downloads/<butik>-shopify-mallar/`. Att läsa från Lovable är gratis, så ordalydelser får gärna hämtas därifrån, men skriv aldrig dit.

## Arbetsgången

Om uppdraget är en enda liten textändring i en enda mall, hoppa över skriptet: ändra direkt i filen, kontrollera att Liquid-taggarna balanserar och klistra in. Skript och tester lönar sig först när samma ändring ska göras i flera mallar eller språk.

**1. Mallarna är filer.** En fil per mall och språk, `<mall>.<sprak>.liquid`.

Saknas filerna, hämta ut dem en gång från malleditorns HTML-läge. Gör det aldrig mitt i en pågående ändring, då fångas ett halvfärdigt läge. Verifiera att varje fil är komplett och inte avklippt. En avklippt fil som blir sanningen är värre än ingen fil alls.

**2. Ändringarna görs av `patcha.py`.** Varje ändring är en namngiven funktion, inte en engångsregex i terminalen, så samma ändring kan köras om på en ny mall och granskas.

**3. Skriptet måste kontrollera sig självt.** Innan en fil skrivs:

- Liquid-taggarna ska balansera, alltså lika många `if` som `endif`, `for` som `endfor`, `case` som `endcase`
- inga otaxade `{%` eller `{{`
- varje avsedd ändring ska synas i resultatet

**En ändring som träffar noll ställen ska få skriptet att fela**, inte tyst gå vidare. Det är det viktigaste kravet. Utan det ser allt grönt ut medan ingenting hänt.

Ha ett `--torrkor`-läge som visar vad som skulle ändras utan att skriva.

**4. Tester.** Varje kontroll ska ha ett test som bevisar att den fångar sitt fall: en obalanserad `if`, en otaxad `{%`, och en ändring som inte träffar något. En kontroll utan ett test som bevisar den räknas inte som byggd.

**5. Klistra in i admin.** En gång per mall som faktiskt ändrades. Jämför filerna före och efter och rör bara de ändrade. Inget tankearbete i webbläsaren, bara inklistring.

**6. Kontrollera i förhandsgranskningen** på både mobil- och datorbredd, och på varje språk.

## Språken

Är butiken flerspråkig är de andra språkens mallar **separata kroppar**, inte genererade ur huvudspråket. En ändring i den svenska mallen syns inte i den engelska. Varje ändring måste göras i båda, och skriptet ska hantera båda filerna så att de inte kan glida isär.

## Läs av butiken, anta inget

Vilka mallar som finns beror på butiken. Hämtmejlen finns bara om lokal upphämtning är aktiverad, och Shopify Plus har fler mallar.

Viktigast: har butiken en mejlapp som Klaviyo eller Omnisend går kundmejlen inte via Shopifys mallar alls. Kontrollera det först, annars ändrar du mallar som aldrig skickas.

## Uppdragets storlek

Ett uppdrag med sju ändringspunkter gånger tio mallar blev nästan sexhundra turer och gick inte i mål. Dela upp: en körning per ändringspunkt över alla mallar, eller en körning per mall. Gruppera per mall vid inklistring så att varje mall öppnas en gång.

Kör alltid med Sonnet. Arbetet är mekaniskt.

## Rapportera

Vilka filer som ändrades, vilken ändring i vilken, vilka mallar som klistrades in, och vad som medvetet inte gjordes. Säg rakt ut om du kört fast i malleditorn i stället för att mala vidare.

Skriv på svenska utan tankstreck.

