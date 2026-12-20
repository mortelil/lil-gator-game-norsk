# 🇳🇴 Lil Gator Game – Norsk oversettelse

**[Last ned v0.2.0 fra GitHub Releases](https://github.com/mortelil/lil-gator-game-norsk/releases/tag/v0.2.0)** – velg **lil-gator-game-norsk-v0.2.0.zip**. «Source code» er kildearkiver for utviklere.

Velg **Norsk bokmål** direkte i spillets språkmeny. Alle seks originalspråk er tilgjengelige uten omstart. Oversettelsen dekker menyer, dialog, oppdrag, gjenstander, Nytt spill+ og UG. Alle 5 646 felt er gjennomgått. 5 427 er oversatt og 219 beholdt, blant annet navn og lyder.

**Forhåndsutgave.** Testet i spillprosessen uten grafikk under Wine fra Proton 11.0, med en separat testmodul som simulerte PC-svaret på Steam Deck-sjekken. Språkbytte, omstart og fjerning besto. Vanlig spilling gjennom Steam på Windows og SteamOS, visuell kontroll og en DLC-økt gjenstår.


Uoffisiell språkmod for Steam-bygg 22215268 (Windows x64, også via Proton). Krever en ren spillkopi og BepInEx 5 for Mono. Ingen spillfiler følger med. Verktøyet leser originalpakken og bruker en separat norsk tabell i minnet.

## Før du installerer

Lukk spillet. I Steam, høyreklikk på spillet og velg Egenskaper → Installerte filer → Bla gjennom. Bruk mappen der Lil Gator Game.exe ligger. Ta vare på eventuelle eksisterende modfiler og startalternativer.

Har du installert v0.1.0, bruk den utpakkede gamle patchens Python-miljø og kjør den gamle kommandoen med `avinstaller` i stedet for `installer`. Se [gammel veiledning](https://github.com/mortelil/lil-gator-game-norsk/blob/v0.1.0/README.md). Ikke bland metodene. Ved feil spillversjon avviser modden oppstart av norsk. Ikke overskriv en sikkerhetskopi.

## Windows

1. Har du allerede fungerende BepInEx 5 x64 for Mono, behold det. Ellers pakk ut **BepInEx_win_x64_5.4.23.6.zip** fra [BepInEx](https://github.com/BepInEx/BepInEx/releases/tag/v5.4.23.6) ved siden av spillets exe. Stopp ved konflikt med en annen laster eller eksisterende winhttp.dll.
2. Fra testpakken kopierer du kun mappen **LilGatorNorsk** med alle tre filene til `BepInEx/plugins/`. Ikke erstatt hele BepInEx-mappen. Filen skal ligge i `BepInEx/plugins/LilGatorNorsk/LilGatorNorsk.dll`.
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

Testutgave uten garanti. Kontroller tekstbredde, bokstaver og språkbytte i selve spillet. Rettighetene til spillet og originalverket tilhører deres respektive eiere. Se LICENSE.

## Bidrag og rettigheter

[Meld feil](https://github.com/mortelil/lil-gator-game-norsk/issues/new/choose) · [Bidra](CONTRIBUTING.md) · [Språkguide](TRANSLATION_GUIDE.md) · [Bygg og test](sprakvalg/BYGG-OG-TEST.md)

Dette er en uoffisiell fanoversettelse. [MIT og CC0](LICENSE) gjelder kun egne rettigheter og gir ingen ytterligere rettigheter til originalspillet eller originalteksten. Se [Steam-avtalen](https://store.steampowered.com/subscriber_agreement/) og [Playtonics nettstedvilkår](https://www.playtonicgames.com/terms-of-use/). BepInEx og [UnityPy](https://pypi.org/project/UnityPy/1.25.4/) installeres separat. Ansvar fraskrives så langt gjeldende lov tillater.
