// Test-only BepInEx plugin. Never package this with the translation.
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using System.Reflection.Emit;
using BepInEx;
using HarmonyLib;
using UnityEngine;

[BepInPlugin("local.lilgator.test","Språktest","1.0")]
public class Smoke : BaseUnityPlugin {
    string phase;
    bool finished;
    void Awake(){
        if(!File.Exists("phase.txt"))return;
        phase=File.ReadAllText("phase.txt").Trim();
        File.WriteAllText("result.txt",phase+"\n");
        foreach(var target in new[]{"Initialize","LoadSettings"})new Harmony("local.lilgator.test").Patch(AccessTools.Method(typeof(Settings),target),transpiler:new HarmonyMethod(typeof(Smoke),nameof(Desktop)));
    }
    // Isolated Wine lacks the Steam client. Supply desktop hardware mode only.
    static IEnumerable<CodeInstruction> Desktop(IEnumerable<CodeInstruction> il){
        foreach(var i in il){
            if((i.operand as System.Reflection.MethodInfo)?.Name=="IsSteamRunningOnSteamDeck"){
                i.opcode=OpCodes.Ldc_I4_0;i.operand=null;
            }
            yield return i;
        }
    }
    static void Log(string s){File.AppendAllText("result.txt",s+"\n");}
    static void Check(bool b,string m){if(!b)throw new Exception(m);Log("OK "+m);}
    void Update(){
        if(phase==null||finished||Time.frameCount<60)return;
        var menus=Resources.FindObjectsOfTypeAll<SettingOptions>().Where(s=>s.key=="Language"&&s.gameObject.scene.isLoaded).ToArray();
        if((menus.Length==0||Settings.s==null)&&Time.realtimeSinceStartup<18)return;
        finished=true;
        try{
            var docs=Resources.FindObjectsOfTypeAll<MultilingualTextDocument>();
            Log("Menus="+menus.Length+" docs="+docs.Length+" "+string.Join(",",docs.Select(d=>d.name)));
            var s=menus.First();
            var m=s.selectOptions;
            AccessTools.Method(typeof(SettingOptions),"OnEnable").Invoke(s,null);
            string Label()=>m.selectedOptionDisplay.text;
            void Pick(int i){
                m.SetSelection(i,true);
                Log("choice "+i+" -> "+Label()+" / "+Settings.language+" / "+Settings.s.ReadInt("Language",-1));
            }
            Log("initial "+Label()+" / "+m.selectedOption+" / "+m.options.Length);
            var display=m.selectedOptionDisplay;
            var font=display.font;
            var size=display.fontSize;
            var align=display.alignment;
            Log("font="+font.name+" missing="+new string("æøåÆØÅ".Where(c=>!font.HasCharacter(c)).ToArray()));
            var settings=docs.First(d=>d.name=="Settings");
            string Text()=>settings.mlStrings[12].GetText(Language.Auto);
            if(phase=="off"){
                Check(m.options.Length==6 && Settings.language==Language.English && Text()==settings.mlStrings[12].english[0],"vanilla");
            }else{
                Check(m.options.Length==7,"7 options");
                if(phase=="restart"){
                    Check(m.selectedOption==6 && Label()=="Norsk bokmål","persistent");
                    Pick(0);Check(Text()==settings.mlStrings[12].english[0],"English restored");
                    Pick(1);Check(Settings.language==Language.French && Text()==settings.mlStrings[12].french[0],"French");
                    Pick(2);Check(Settings.language==Language.Spanish && Text()==settings.mlStrings[12].spanish[0],"Spanish");
                    Pick(3);Check(Settings.language==Language.German,"German");
                    Pick(4);Check(Settings.language==Language.BrazilianPortuguese,"Portuguese");
                    Pick(5);Check(Settings.language==Language.Japanese,"Japanese");
                    Pick(0);Check(Text()==settings.mlStrings[12].english[0],"English again");
                }
                Pick(0);Check(Text()==settings.mlStrings[12].english[0],"English");
                Pick(6);Check(Label()=="Norsk bokmål" && Settings.s.ReadInt("Language",-1)==0,"Norwegian, safe index");
                if(phase!="proto"){
                    Check(Text()=="INNSTILLINGER","settings");
                    foreach(var bundle in AssetBundle.GetAllLoadedAssetBundles().ToArray()){
                        if(bundle.isStreamedSceneAssetBundle)continue;
                        foreach(var path in bundle.GetAllAssetNames()){
                            if(path.EndsWith(".mltext",StringComparison.OrdinalIgnoreCase))bundle.LoadAsset<MultilingualTextDocument>(path);
                        }
                    }
                    docs=Resources.FindObjectsOfTypeAll<MultilingualTextDocument>();
                    Log("loaded="+docs.Length);
                    var all=File.ReadAllLines("BepInEx/plugins/LilGatorNorsk/nb.tsv").Select(x=>x.Split('\t')).ToDictionary(x=>x[0],x=>System.Text.Encoding.UTF8.GetString(Convert.FromBase64String(x[1])));
                    int total=0,kept=0,lines=0,options=0,ug=0,items=0,quests=0;
                    foreach(var d in docs){
                        void Test(string k,string[] src,Func<string> get){
                            if(src==null||src.Length==0||string.IsNullOrWhiteSpace(src[0]))return;
                            string key=d.name+":/"+k+"/0";
                            if(!all.TryGetValue(key,out var expected)){expected=src[0];kept++;}
                            if(expected.Contains("{navn}"))expected=expected.Replace("{navn}",src[0].Split('\n')[1]);
                            if(expected.Contains("[")){
                                if(GameData.g==null)return;
                                expected=expected.Replace("[0]",MultilingualTextDocument.placeholders[0]).Replace("[playername]",GameData.PlayerName).Replace("[Playername]",GameData.PlayerName);
                            }
                            if(get()!=expected)throw new Exception("Mismatch "+key+" "+get());
                            total++;
                            if(k.Contains("/lines/"))lines++;
                            if(k.Contains("mlOptions"))options++;
                            if(d.name.Contains("UG"))ug++;
                            if(d.name.Contains("ItemText"))items++;
                            if(d.name.Contains("Quest"))quests++;
                        }
                        for(int j=0;j<d.mlStrings.Length;j++){var r=d.mlStrings[j];Test("mlStrings/"+j,r.english,()=>r.GetText(Language.Auto));}
                        for(int j=0;j<d.chunks.Length;j++){
                            var c=d.chunks[j];
                            for(int k=0;k<c.lines.Length;k++){var r=c.lines[k];Test("chunks/"+j+"/lines/"+k,r.english,()=>r.GetText(Language.Auto));}
                            for(int k=0;k<c.mlOptions.Length;k++){var r=c.mlOptions[k];Test("chunks/"+j+"/mlOptions/"+k,r.english,()=>r.GetText(Language.Auto));}
                        }
                    }
                    Log($"total={total} kept={kept} lines={lines} options={options} UG={ug} items={items} quests={quests}");
                    var missing=new MultilingualString{english=new[]{"Readable fallback"}};
                    Check(missing.GetText(Language.Auto)=="Readable fallback","fallback");
                }
            }
            Check(display.font==font && display.fontSize==size && display.alignment==align,"menu font, size and alignment");
            Log("PASS");
        }catch(Exception e){Log("FAIL "+e);}
        Application.Quit();
    }
}
