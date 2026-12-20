using System;
using System.IO;
using System.Text;
using System.Collections.Generic;
using System.Reflection.Emit;
using System.Runtime.CompilerServices;
using System.Security.Cryptography;
using BepInEx;
using BepInEx.Configuration;
using HarmonyLib;
using UnityEngine;

[BepInPlugin(Id,"Lil Gator Game – Norsk bokmål","0.2.0")]
public sealed class Norsk : BaseUnityPlugin {
    public const string Id="mortelil.lilgator.norsk";
    static ConfigEntry<bool> chosen;
    static readonly Dictionary<string,string> rows=new Dictionary<string,string>();
    // A struct copy keeps the array reference. Weak keys allow scenes to unload.
    static readonly ConditionalWeakTable<string[],string[]> mapped=new ConditionalWeakTable<string[],string[]>();
    static readonly ConditionalWeakTable<MultilingualTextDocument,object> seen=new ConditionalWeakTable<MultilingualTextDocument,object>();
    static bool initializing;
    static bool Active => chosen.Value && Settings.language==Language.English;

    static string Hash(string file) {
        using(var stream=File.OpenRead(file))
        using(var h=SHA256.Create()) return BitConverter.ToString(h.ComputeHash(stream)).Replace("-","").ToLowerInvariant();
    }
    void Awake() {
        var harmony=new Harmony(Id);
        try {
            string path=Path.GetDirectoryName(Info.Location);
            var meta=File.ReadAllLines(Path.Combine(path,"build.txt"));
            var bundle=Path.Combine(Application.streamingAssetsPath,"aa/StandaloneWindows64",meta[0]);
            if(Hash(bundle)!=meta[1] || Hash(typeof(Settings).Assembly.Location)!=meta[2])
                throw new Exception("Feil spillbygg eller gammel patch. Krever rent bygg 22215268.");
            foreach(var line in File.ReadAllLines(Path.Combine(path,"nb.tsv"))) {
                var parts=line.Split('\t');
                rows.Add(parts[0],Encoding.UTF8.GetString(Convert.FromBase64String(parts[1])));
            }
            chosen=Config.Bind("Language","Bokmal",false,"Sist valgt i språkvelgeren");
            foreach(var t in new[]{typeof(DialogueLine),typeof(MultilingualString)})
                harmony.Patch(AccessTools.Method(t,"GetText"),transpiler:Hook(nameof(Translate)));
            harmony.Patch(AccessTools.Method(typeof(SettingOptions),"OnEnable"),Hook(nameof(Open)),Hook(nameof(Opened)));
            harmony.Patch(AccessTools.Method(typeof(SettingOptions),"OnSelectionChange"),Hook(nameof(Select)),Hook(nameof(Selected)));
            Logger.LogInfo("Norsk bokmål klar. "+rows.Count+" felt.");
        } catch(Exception e) {
            harmony.UnpatchSelf();
            Logger.LogError(e);
        }
    }
    static HarmonyMethod Hook(string name) => new HarmonyMethod(typeof(Norsk),name);
    static bool LanguageMenu(SettingOptions s) => s.key=="Language" && s.selectOptions!=null;
    static void Open(SettingOptions __instance) {
        if(!LanguageMenu(__instance))return;
        var menu=__instance.selectOptions;
        initializing=true;
        if(menu.options.Length==6 && Array.TrueForAll(menu.options,x=>x=="LanguageName")){
            var options=new List<string>(menu.options);
            options.Add("LanguageName");
            menu.options=options.ToArray();
        }
    }
    static void Opened(SettingOptions __instance) {
        if(!LanguageMenu(__instance))return;
        initializing=false;
        if(Active && __instance.selectOptions.options.Length==7)
            __instance.selectOptions.SetSelection(6,false);
    }
    static void Select(SettingOptions __instance,ref int __0,ref bool __state) {
        if(!LanguageMenu(__instance)||initializing||__instance.selectOptions.options.Length!=7)return;
        bool next=__0==6;
        if(next)__0=0; // Only valid vanilla indices reach Settings.Write.
        __state=chosen.Value!=next;
        if(__state)chosen.Value=next;
    }
    static void Selected(bool __state) {
        if(!__state)return;
        MLText.ForceRefresh();
        SetActorName.ForceRefresh();
        foreach(var t in Resources.FindObjectsOfTypeAll<SetAlignmentByLanguage>())
            if(t.isActiveAndEnabled)AccessTools.Method(t.GetType(),"OnEnable").Invoke(t,null);
        foreach(var t in Resources.FindObjectsOfTypeAll<SetFontSizeByLanguage>())
            if(t.isActiveAndEnabled)AccessTools.Method(t.GetType(),"OnEnable").Invoke(t,null);
    }

    // Intercept the first array load only. Keep vanilla fallback and substitution.
    static IEnumerable<CodeInstruction> Translate(IEnumerable<CodeInstruction> code) {
        bool done=false;
        foreach(var ins in code) {
            yield return ins;
            if(!done && ins.opcode==OpCodes.Ldfld && (ins.operand as System.Reflection.FieldInfo)?.Name=="english") {
                done=true;
                yield return new CodeInstruction(OpCodes.Ldarg_1);
                yield return new CodeInstruction(OpCodes.Call,AccessTools.Method(typeof(Norsk),nameof(Lookup)));
            }
        }
        if(!done)throw new InvalidOperationException("Ukjent GetText");
    }
    static string[] Lookup(string[] en,Language lang) {
        if(lang!=Language.English||!Active||en==null||en.Length==0)return en;
        if(mapped.TryGetValue(en,out var nb))return nb;
        foreach(var d in Resources.FindObjectsOfTypeAll<MultilingualTextDocument>()){
            if(seen.TryGetValue(d,out _))continue;
            Bind(d);
            seen.Add(d,new object());
        }
        return mapped.TryGetValue(en,out nb)?nb:en;
    }
    static void Bind(MultilingualTextDocument d) {
        string prefix=d.name+":/";
        if(d.mlStrings!=null)
            for(int i=0;i<d.mlStrings.Length;i++)Add(d.mlStrings[i].english,prefix+"mlStrings/"+i);
        if(d.chunks==null)return;
        for(int j=0;j<d.chunks.Length;j++){
            var c=d.chunks[j];
            if(c==null)continue;
            string key=prefix+"chunks/"+j+"/";
            if(c.lines!=null)for(int i=0;i<c.lines.Length;i++)Add(c.lines[i].english,key+"lines/"+i);
            if(c.mlOptions!=null)for(int i=0;i<c.mlOptions.Length;i++)Add(c.mlOptions[i].english,key+"mlOptions/"+i);
        }
    }
    static void Add(string[] en,string key) {
        if(en==null||en.Length==0||mapped.TryGetValue(en,out _))return;
        var nb=(string[])en.Clone();
        for(int i=0;i<en.Length;i++){
            if(!rows.TryGetValue(key+"/"+i,out var text)||string.IsNullOrWhiteSpace(text))continue;
            if(text.EndsWith("\n{navn}"))text=text.Replace("{navn}",en[i].Substring(en[i].IndexOf('\n')+1));
            nb[i]=text;
        }
        mapped.Add(en,nb);
    }
}
