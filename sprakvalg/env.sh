export DOTNET_ROOT="$PWD/sdk" DOTNET_CLI_HOME="$PWD/home" DOTNET_NOLOGO=1 DOTNET_CLI_TELEMETRY_OPTOUT=1
M="$PWD/game/Lil Gator Game_Data/Managed"
B="$PWD/bepin/BepInEx/core"
compile(){
 local refs=()
 for file in "$DOTNET_ROOT"/packs/Microsoft.NETCore.App.Ref/*/ref/net8.0/*.dll; do refs+=("-r:$file"); done
 sdk/dotnet sdk/sdk/*/Roslyn/bincore/csc.dll -nologo "${refs[@]}" "$@"
}
