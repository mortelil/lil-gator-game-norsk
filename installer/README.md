# Felles installatør – første spill: Lil Gator Game

En felles Qt/PySide6-app og installasjonsmotor for Windows x64 og Linux x64. Spesifikke spillfiler, versjonskrav, Steam-ID og språkveiledning ligger i `bundle/game.json`. Første adapter er Lil Gator Game. Goose Game og Yooka-Laylee er ikke implementert ennå.

## Bygg

Bruk Python 3.12 og et virtuelt miljø:

```
python -m pip install -r installer/requirements.txt
python -m unittest discover -s installer/tests -v
python installer/package.py --build
```

Bygg Windows på Windows, Linux på Ubuntu 22.04 eller tilsvarende. GitHub Actions bygger og tester begge. Byggeskriptet henter offentlig v0.2.0-plugin og BepInEx 5.4.23.6 fra låste URL-er og kontrollerer SHA-256. Det kontrollerer alle 5427 tekstfelt mot patch.json. Ingen originale spillfiler lastes opp eller følger med. C#-pluginen bygges ikke på nytt i denne installatørutgaven.

`dist/` får en komplett bærbar programmappe som ZIP på Windows eller tar.gz på Linux, samt en ZIP med kun oversettelsen. Alle nødvendige modfiler ligger i installatøren; brukeren trenger ikke nett. Python og Qt er inkludert. Hold `_internal` sammen med programfila. Linux-bygget krever verts-systembiblioteker for Qt, og SteamOS-støtte må kontrolleres på faktisk maskin.

## Ansvarsdeling

- `core.py`: Steam-søk, spillkontroll, filplan, installasjon, kvittering og avinstallasjon. Ingen Qt-avhengighet.
- `app.py`: felles norsk brukergrensesnitt, bakgrunnsarbeid og Proton-veiledning.
- `package.py`: Lil Gator-adapter, verifisering og pakking.
- `inputs.lock.json`: eksakte offentlige byggeinnganger og hashverdier.

Et nytt spill trenger en tilsvarende manifest-/pakkegenerator, egne testede spillhashverdier og eventuelt spillspesifikke før-/etterkontroller. Ikke bruk én BepInEx-versjon for alle spill uten testing. UI og den generelle filmotoren kan gjenbrukes.

## Bevisste grenser i første versjon

Eksisterende lasterfiler må være identiske med de testede filene. Andre oppsett avvises med forklaring. Dette bekrefter lasterversjonen, men garanterer ikke at alle tredjepartsplugins er kompatible. Andre plugins og config-filer endres ikke. Identisk manuelt installert oversettelse kan registreres som vår. Avinstallasjon fjerner bare registrerte, uendrede språkfiler, også etter at spillet har blitt oppdatert. BepInEx beholdes alltid fordi andre modder kan bruke det.

Vanlige skrivefeil rulles tilbake. Ved prosesskrasj/strømbrudd beholdes lås og recovery-kopier, og nye installasjoner stoppes. Automatisk gjenoppretting etter prosesskrasj er ikke implementert. Lokale filer forutsettes ikke å bli endret av andre prosesser under installasjon. Spillet må være lukket; prosessnavn sjekkes i tillegg til brukerens avkryssing.

Proton-valg kopieres av brukeren. Vi endrer ikke Steam-konfigurasjonen eller velger Proton-versjon automatisk. Ingen nedlasting eller automatisk selvoppdatering skjer ved kjøring. Last ned neste utgave for oppdatering.

Se BRUK.md for brukerflyten og TESTRESULTATER.md for hva som faktisk er kontrollert.
