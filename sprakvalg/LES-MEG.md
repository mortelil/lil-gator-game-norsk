# Lil Gator Game – manuell installasjon av norsk bokmål

**Vi anbefaler den grafiske installatøren**, som inkluderer BepInEx og oversettelsen: [last ned og følg veiledningen](https://github.com/mortelil/lil-gator-game-norsk/blob/main/installer/BRUK.md).

Trinnene nedenfor er for ZIP-en med **kun oversettelsen**, hvis du ønsker å sette opp BepInEx selv eller allerede har et kompatibelt oppsett.

Uoffisiell språkmod for Steam-bygg 22215268 (Windows x64, også via Proton). Krever en ren spillkopi og BepInEx 5 for Mono. Ingen spillfiler følger med. Verktøyet leser originalpakken og bruker en separat norsk tabell i minnet.

## Før du installerer

Lukk spillet. I Steam, høyreklikk på spillet og velg Behandle → Bla igjennom lokale filer. Bruk mappen der Lil Gator Game.exe ligger. Ta vare på eventuelle eksisterende modfiler og startalternativer.

## Windows

1. Har du allerede fungerende BepInEx 5 x64 for Mono, behold det. Ellers pakk ut **BepInEx_win_x64_5.4.23.6.zip** fra [BepInEx](https://github.com/BepInEx/BepInEx/releases/tag/v5.4.23.6) ved siden av spillets exe. Stopp ved konflikt med en annen laster eller eksisterende winhttp.dll.
2. Fra ZIP-fila kopierer du kun mappen **LilGatorNorsk** med alle tre filene til `BepInEx/plugins/`. Ikke erstatt hele BepInEx-mappen. Filen skal ligge i `BepInEx/plugins/LilGatorNorsk/LilGatorNorsk.dll`.
3. Start spillet via Steam. Ved problemer se etter «Norsk bokmål klar» i BepInEx/LogOutput.log.

## SteamOS og Proton

I skrivebordsmodus, følg Windows-trinn 1–2 med samme Windows-pakke. I Steam → Egenskaper → Generelt → Startalternativer, bruk følgende hvis feltet er tomt.

```
WINEDLLOVERRIDES="winhttp=n,b" %command%
```

Har du egne valg, behold dem og legg til winhttp i eksisterende overstyringer. Unngå doble %command%. Hvis BepInEx allerede fungerer, behold oppsettet. Se [Proton/Wine](https://docs.bepinex.dev/articles/advanced/proton_wine.html) og [installasjon](https://docs.bepinex.dev/articles/user_guide/installation/index.html).

## Språk og fjerning

Åpne språkvalget i innstillingene og bla ett hakk til venstre fra engelsk eller til høyre fra japansk. Velg **Norsk bokmål**. Velg engelsk igjen med ett hakk til høyre. Byttet skjer uten omstart. Åpne allerede viste dialoger og oppdragsvinduer på nytt ved behov. Spillet lagrer engelsk for norsk, mens BepInEx/config/mortelil.lilgator.norsk.cfg husker forskjellen.

For å deaktivere, lukk spillet og flytt bare LilGatorNorsk ut av plugins. Hvis norsk var valgt, brukes engelsk når spillets innstillinger er lagret. Flytt eventuelt også den nevnte cfg-filen for å nullstille valget. La andre modder og deres startalternativer stå. Ingen endring i spillpakken trenger å reverseres.
