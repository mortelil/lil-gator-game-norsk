# Bidra til bokmålsutgaven

Du trenger ikke Git. Velg [Ny sak](https://github.com/mortelil/lil-gator-game-norsk/issues/new/choose) og oppgi hvor du var, hva du så og hva du foreslår. Unngå spillfiler, lagringer og private stier.

For å foreslå tekst direkte, åpne patch.json på GitHub, søk etter en kort del av replikken og trykk på blyanten. Endre bare teksten til høyre for ID-en. Bruk en egen gren eller fork, lagre med «Commit changes» og velg «Create pull request». Forklar sammenhengen og hvilke tester du har gjort. Se TRANSLATION_GUIDE.md.

Send bare arbeid du kan dele. Med innsending samtykker du til MIT for din kode og CC0 1.0 for dine rettigheter i oversettelse og dokumentasjon, som beskrevet i LICENSE. Oppgi eventuelle andre rettighetshavere før innsending.

## Lokal bygging

1. Klon repoet eller pakk ut kildearkivet. Opprett miljøet og installer requirements.txt som i README.md. Hold en ren kopi av spillmappen utenfor repoet. Git tillater bare utvalgte filtyper her. Kontroller alltid endringene før innsending.
2. Fra repoet på Linux, kjør følgende med stien til testkopien. På Windows bruker du Python fra miljøet som i README og full sti til originalpakken.

```bash
spill="/sti/til/testkopi/Lil Gator Game"
.venv/bin/python bygg.py "$spill"/Lil\ Gator\ Game_Data/StreamingAssets/aa/StandaloneWindows64/duplicateassetisolation_assets_all_*.bundle
(cd dist && sha256sum -c SHA256SUMS.txt)
```

3. Bygget sjekker originalens kontrollsum, ID-liste, duplikater, tegn, koder og linjeskift. Det varsler om lange tekster og leser Unity-pakken tilbake i minnet. Vurder bredde i spillet. Pakk ut ZIP-filen fra dist utenfor repoet og følg README på testkopien. Kontroller installering og avinstallering med samme sti. Sammenlign SHA-256 på spillpakken før og etter tilbakeføring.

ID-listen er låst til denne spillversjonen. Ved nytt spillbygg må både originalens kontrollsum og tekstutvalget gjennomgås på nytt.
