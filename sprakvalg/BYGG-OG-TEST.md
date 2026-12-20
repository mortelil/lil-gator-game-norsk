# Eget språkvalg i Lil Gator Game

## Undersøkelse

Testet Steam 22215268, PE x64, Unity 6000.0.61f1 (globalgamemanagers og spillerlogg), MonoBleedingEdge 6.13.0 (versjonsstreng i mono-2.0-bdwgc.dll), CLR 4.0.30319.42000. Tidligere GitHub-utgave v0.1.0 pekte på opprinnelig commit, 34943c094731e6ef71e04eea11b42819ebd4dde7. Sammenlignet med lokal installer.py har utgaven ekstra ID-sjekk og lokal innsetting av navn i rulleteksten. Den gamle metoden erstatter engelsk i pakken. Denne bruker samme patch.json og prepare-kontroll. Den eneste visningstilpasningen er stor forbokstav i «Norsk bokmål».

[Den thailandske oversettelsen](https://www.nexusmods.com/lilgatorgame/mods/7?tab=description) beskriver BepInEx 5 og utskifting av English. Ingen av dens filer brukes. Her er det et eget valg i den vanlige menyen. Se [BepInEx-installasjon](https://docs.bepinex.dev/articles/user_guide/installation/index.html), [Proton](https://docs.bepinex.dev/articles/advanced/proton_wine.html) og [versjon 5.4.23.6](https://github.com/BepInEx/BepInEx/releases/tag/v5.4.23.6).

Lokal IL-analyse og UnityPy viste seks faste felt i DialogueLine og MultilingualString. Language.Auto (99) slår opp Settings.language. GetText velger språk med en fast switch og bruker første plattformvariant i dette bygget. FetchString finner mlStrings ved heltalls-ID eller idString, og dialog bruker chunks med lines og mlOptions. Fire serialiserte velgere har seks LanguageName-oppføringer hver. SettingOptions.OnEnable leser Language fra SettingsData.ints. OnSelectionChange skriver indeksen og kaller LoadSettings. Fransk og spansk har ulik meny- og enumrekkefølge. Derfor gjør spillet selv denne konverteringen. Et nytt felt bare i dataene ville aldri blitt valgt.

Norsk.cs legger til en sjuende oppføring og sender 0 til den opprinnelige lagringskoden for norsk. Bare modden husker forskjellen i en separat BepInEx-innstilling. En ny norsk oppslagstabell bindes til engelskfeltets arrayreferanse, som overlever kopiering av tekststrukturene. Unike dokumentnavn er kontrollert mot alle 86 grupper før stien forkortes. Ved ukjent referanse undersøkes nye dokumenter. Svake nøkler hindrer at dokumenter holdes i live. HarmonyX setter inn oppslaget etter første lesing av engelskfeltet og før originalens variabelbehandling. Originale felt forblir urørt. Engelsk brukes ved manglende norsk. Norsk følger engelsk typografi, og aktive tekstkomponenter oppdateres ved bytte. Visningskomponenter som har kopiert en streng kan kreve at vinduet åpnes på nytt.

## Gjenta lokalt

Kjør i denne katalogen med Bash. Bruk kun en frittstående kopi i game/, aldri en lenke til Steam. Opprett Python-miljøet i repoets rot med `python3 -m venv .venv` og `.venv/bin/python -m pip install -r requirements.txt`. Ved ny oppbygging trengs prosjektets ../.venv med UnityPy 1.25.4, kildefilene i repoets rot, [SDK 8.0.428 for Linux x64](https://dotnetcli.blob.core.windows.net/dotnet/Sdk/8.0.428/dotnet-sdk-8.0.428-linux-x64.tar.gz) pakket ut i sdk/ og BepInEx_win_x64_5.4.23.6.zip pakket ut i bepin/ og i spillkopien. Ingen SDK trengs for spilleren.

```bash
source check.sh
"$py" build.py
```

Dette kompilerer mot kopiens egne Managed-filer og BepInEx, validerer spillbygg, koder og tekst og lager lil-gator-game-norsk-v0.2.0.zip. Kun denne ZIP-en er installasjonspakken. La game/, prefix/, sdk/, bepin/, logger og analysedata bli lokalt.

Testene her brukte Wine fra Proton 11.0, uten Steam-klient og uten grafikk. wine.sh peker på en egen lokal profil. Ved første oppsett fra tom katalog, opprett profilen i et underskall og legg til de tre bibliotekene som Wine trengte her.

```bash
( source wine.sh && "$wine" wineboot -u )
cp "$HOME/.steam/steam/steamapps/common/Proton 11.0/files/lib/vkd3d/x86_64-windows/"libvkd3d*.dll prefix/drive_c/windows/system32/
source check.sh
"$py" build.py --prototype
"$py" test.py proto
"$py" build.py
"$py" test.py full restart off
"$py" verify.py
```

Test.cs er en separat testmodul. Den svarer PC på maskinvareforespørselen IsSteamRunningOnSteamDeck i Settings.Initialize og LoadSettings fordi Steamworks ellers kaster et unntak i dette miljøet. Den driver spillets egne lastede menykomponenter med SetSelection og avslutter spillet automatisk. Den er ikke med i ZIP-en. Ved avbrutt test flyttes Smoke.dll ut av game/BepInEx/plugins før manuell bruk. Kjør alltid fullt bygg etter prototypen.

## Resultat

- proto.log viser engelsk og Norsk bokmål med ett norsk felt. full.log viser overgang til hele tabellen. restart.log bekrefter norsk etter ny prosess, alle seks originalspråk og retur til norsk. off.log viser engelsk og seks valg når språkmodden mangler. Første test antok feilaktig spansk på plass 1. Korrigert til fransk og bekreftet spansk på plass 2.
- 32 dokumenter var innlastet ved første oppslag. Testen lastet deretter flere fra spillets åpne AssetBundles, totalt 90 inkludert ekstra dokumenter. 6 256 oppslag ble sammenlignet, inkludert 5 314 replikker, 149 svar, 332 oppdragsfelt, 188 gjenstandsfelt og 645 UG-felt. Kategorier overlapper. Dette er oppslag, ikke antall oversettelser. 5 421 norske oppslag på variant 0 og 835 opprinnelige tekster. Seks andre plattformvarianter er sjekket i tabellen. Ekstra manglende nøkkel ga lesbar engelsk. Variabler og linjeskift er kontrollert ved bygging. Gator_Font rapporterte alle seks norske tegn. Font, størrelse og justering i velgeren var de samme etter bytte.
- Originalpakken hadde SHA-256 c8d6ceddcb3530448df142ff313d260882937057cb327dcfe1c32979af39b03f før og etter, både i testkopien og i Steam. verify.py sammenligner pakkefilene med installert testversjon og alle 5 427 tabellrader med kilden.
- Gjenstår manuelt med grafikk og vanlig Steam-klient på Windows og SteamOS. Sjekk styrekontroll, bokstavformer, lange svar, linjeskift og tekst i aktive oppdrag etter sceneskifte. Prøv også en faktisk DLC-økt hvis tilgjengelig. UG-ressursene ble lest uten å starte en DLC-kampanje. Ingen vanlig spilløkt er gjennomført.
