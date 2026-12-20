# 🇳🇴 Lil Gator Game – Norsk oversettelse

**[Last ned v0.1.0 fra GitHub Releases](https://github.com/mortelil/lil-gator-game-norsk/releases/tag/v0.1.0)** – velg `lil-gator-game-norsk-v0.1.0.zip` for bokmål i menyer, dialog, oppdrag, Nytt spill+ og UG. «Source code» er GitHubs automatiske kildearkiver.

Dette er en uoffisiell forhåndsutgave for [Lil Gator Game på Steam](https://store.steampowered.com/app/1586800/Lil_Gator_Game/), bygg **22215268** med Windows-ressurser (StandaloneWindows64). Du trenger egen spillkopi. Alle 5 646 tekstfelt er gjennomgått og korrekturlest. 5 427 er oversatt, mens 219 blant annet beholder navn, lyder og pauser. Andre språk er bevart.

Pakken er installert og fjernet på en lokal testkopi under Linux. Selve spillet er ikke prøvespilt. Windows, SteamOS/Steam Deck og kjøring med Proton er ikke verifisert. Andre spillutgaver og konsoller er ikke støttet.

## Slik installerer du

1. Lukk spillet. Finn spillet i Steam-biblioteket, høyreklikk og velg **Egenskaper → Installerte filer → Bla gjennom**. Kopier mappestien. I mappen skal du se `Lil Gator Game_Data/StreamingAssets/aa/StandaloneWindows64`. Ta gjerne en ekstra kopi av filen som begynner med `duplicateassetisolation_assets_all_` utenfor spillmappen. Programmet tar også sikkerhetskopi automatisk.
2. Pakk ut hele ZIP-filen i en egen skrivbar mappe utenfor spillet. Behold den til avinstallasjon. Åpne en terminal i den utpakkede mappen med `prosjekt.py`. Du trenger [Python 3](https://www.python.org/downloads/) med venv og pip (testet med 3.14) og nett for avhengighetene. På Steam Deck bruker du skrivebordsmodus. Hvis Python-verktøy mangler, kan du bruke en Distrobox med tilgang til spillmappen.
3. Kjør én linje om gangen. Erstatt eksempelstien med mappen fra trinn 1. Bruk samme ZIP på alle plattformer.

**Linux og SteamOS** med eksempel for standardbiblioteket

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python prosjekt.py installer --spill "$HOME/.steam/steam/steamapps/common/Lil Gator Game"
```

**Windows** i PowerShell med Python-starteren og eksempelsti

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe prosjekt.py installer --spill "C:\Program Files (x86)\Steam\steamapps\common\Lil Gator Game"
```

4. Vent på «Ferdig installer». Start spillet og velg engelsk, som kan stå som «norsk bokmål». Se etter «INNSTILLINGER» eller «Nytt spill». Du trenger ikke starte en ny lagring.

## Fjerne, oppdatere eller rette feil

Lukk spillet. Kjør siste kommandolinje for plattformen din igjen med `avinstaller` i stedet for `installer`. Da gjenopprettes den opprinnelige pakken fra `.norsk-patch` ved siden av spillfilen. Verktøyet berører ingen lagringer. Avinstaller før du oppdaterer spillet eller oversettelsen. Bruk deretter en versjon som passer til spillbygget.

- Fortsatt engelsk? Sjekk språk og spillmappe. En Steam-oppdatering kan ha fjernet endringene. Ved feil versjon eller endret installasjon stopper verktøyet. Ikke tving inn en eldre pakke.
- Ved oppstartsfeil, prøv avinstallasjon. Om det ikke går, bruk Steams kontroll av spillfilenes integritet under Installerte filer. Det kan også fjerne andre mods. Behold eventuell gammel sikkerhetsmappe separat før ny installasjon.
- Unity Addressables kan kontrollere pakkens CRC. Dette, æøåÆØÅ, knappesymboler og tekstbredde må testes i spillet. [Meld feil](https://github.com/mortelil/lil-gator-game-norsk/issues/new/choose) med spillversjon og sted.

## Bidrag og rettigheter

Se [bidragsveiledningen](CONTRIBUTING.md) og [språkguiden](TRANSLATION_GUIDE.md) i repoet.
Spillet og originalteksten tilhører sine respektive rettighetshavere. Oversettelsen er en bearbeidelse. [MIT og CC0](LICENSE) omfatter kun egne rettigheter og gir ingen ytterligere rettigheter til originalverket. Se [Steam-avtalen, særlig punkt 2.G](https://store.steampowered.com/subscriber_agreement/) og [Playtonics nettstedvilkår](https://www.playtonicgames.com/terms-of-use/), som gjelder nettsiden. [UnityPy 1.25.4](https://pypi.org/project/UnityPy/1.25.4/) er MIT-lisensiert og installeres separat. Prosjektet leveres uten garanti. Ansvar fraskrives så langt gjeldende lov tillater.
