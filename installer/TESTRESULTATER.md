# Teststatus – installatør v0.3.0

Kontrollert 20. desember 2026.

- 17 automatiske tester: installasjon, gjentakelse, oppdatering, fjerning, bevaring av andre modder, ukjent laster, spill som kjører, feil spillversjon, ødelagt pakke, endrede språkfiler, symbolske lenker, ugyldig kvittering, avbrutt installasjon og rollback ved skrive-/slettefeil. GUI-testen trykker på knappene og kontrollerer installasjon og fjerning.
- Steam-søket fant brukerens installerte Lil Gator Game. Begge originale spillhashverdier matcher støttet bygg 22215268.
- Installering, gjentatt installering og fjerning bestod med isolerte kopier av de ekte kontrollfilene og exe-fila. Originalinstallasjonen ble ikke endret. Dette er en filtest, ikke en spilløkt.
- Alle 5427 tekster i den medfølgende pluginpakken er sammenlignet med patch.json. Pluginens tre filer gjenbrukes uendret fra offentlig v0.2.0.
- Qt-vinduet er rendret og inspisert på Linux. Knapper testes automatisk med Qt offscreen.

GitHub Actions bygger på Windows og Ubuntu 22.04 og starter den ferdige programfila uten å installere noe i et spill. Se siste vellykkede kjøring for den aktuelle commit-en før distribusjon.

Gjenstår: en vanlig spilløkt etter installasjon på Windows og Linux/Proton, manuell oppstart på Steam Deck, og kontroll av hvordan Windows SmartScreen presenterer det usignerte programmet. Andre spill er ikke koblet til installatøren ennå. Automatisk gjenoppretting etter strømbrudd er ikke implementert.
