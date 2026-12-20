set -eu
source wine.sh
cd game
timeout 50 "$wine" 'Lil Gator Game.exe' -batchmode -nographics -logFile test.log > ../wine.log 2>&1
