# Lil Gator Game på norsk

**[Last ned norsk bokmål (ZIP)](https://github.com/mortelil/lil-gator-game-norsk/releases/download/v0.2.0/lil-gator-game-norsk-v0.2.0.zip)** · [Installasjonsveiledning](sprakvalg/LES-MEG.md) · [Alle spill](https://github.com/mortelil/spill-pa-norsk)

Spill med norske samtaler, oppdrag og menyer. Du kan bytte språk mens du spiller.

**Spillutgave** · Steam · Windows x64 eller Proton<br>
**Du trenger** · Steam-bygg 22215268 og [BepInEx 5 for Mono](https://github.com/BepInEx/BepInEx/releases/tag/v5.4.23.6) (Windows x64).

![Lil Gator Game – Startmeny med norske innstillinger](skjermbilde.png)

## Slik kommer du i gang

1. Lukk spillet og [sett opp BepInEx](sprakvalg/LES-MEG.md) i mappa med `Lil Gator Game.exe`.
2. Pakk ut ZIP-fila og kopier mappa `LilGatorNorsk` til `BepInEx/plugins/`.
3. Start spillet. I språkmenyen går du ett hakk til venstre fra engelsk og velger **Norsk bokmål**.

## Hjelp og bidrag

[Meld en feil](https://github.com/mortelil/lil-gator-game-norsk/issues/new/choose) · [Foreslå en rettelse](CONTRIBUTING.md) · [Språkguide](TRANSLATION_GUIDE.md)

Uoffisiell fanoversettelse. [Rettigheter og ansvar](LICENSE)

## Grafisk installatør under testing

En felles installatør for Windows og Linux utvikles i `installer/`, med Lil Gator Game som første spill. Den finner Steam-mapper, kontrollerer spillfilene og tilbyr installasjon, oppdatering og fjerning. Det bygges også en separat ZIP med kun oversettelsen.

Se [brukerveiledningen](installer/BRUK.md), [bygging og arkitektur](installer/README.md) og [teststatus](installer/TESTRESULTATER.md). Windows- og Linux-bygg testes i GitHub Actions. Dette erstatter ikke manuell spilltesting på de aktuelle plattformene. Den publiserte v0.2.0-pakken over er fortsatt tilgjengelig.
