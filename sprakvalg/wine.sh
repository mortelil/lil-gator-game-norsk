export WINEPREFIX="$PWD/prefix" WINEDEBUG=-all,err+all WINEDLLOVERRIDES="winhttp=n,b;winemenubuilder.exe=d"
wine="$HOME/.steam/steam/steamapps/common/Proton 11.0/files/bin/wine"
export HOME="$PWD/home" XDG_CONFIG_HOME="$PWD/home/.config" XDG_DATA_HOME="$PWD/home/.local/share" XDG_CACHE_HOME="$PWD/home/.cache"
mkdir -p "$HOME"
