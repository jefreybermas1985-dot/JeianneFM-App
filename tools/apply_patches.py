#!/usr/bin/env python3
"""Idempotent patches for the Jeianne FM index.html. usage: apply_patches.py index.html"""
import sys

UPD_MARK = "<!-- JFM_UPDATE -->"
UPD_BLOCK = UPD_MARK + r'''
<script>
(function(){
  var JFM_VER=0;
  var REPO="jefreybermas1985-dot/JeianneFM-App", APK="JEIANNE-FM.apk";
  if(!JFM_VER) return;
  var RAW="https://raw.githubusercontent.com/"+REPO+"/main/";
  var last=0, shown=false;
  function show(j){
    if(shown) return; shown=true;
    var b=document.createElement("div");
    b.style.cssText="position:fixed;left:0;right:0;top:0;z-index:99999;background:#0e7490;color:#fff;font:600 14px system-ui,sans-serif;display:flex;align-items:center;gap:10px;padding:calc(10px + env(safe-area-inset-top,0px)) 12px 10px;box-shadow:0 2px 10px rgba(0,0,0,.5)";
    var t=document.createElement("div");
    t.style.cssText="flex:1;line-height:1.3";
    t.textContent="May bagong bersyon ("+(j.tag||("v"+j.version))+")";
    var u=document.createElement("button");
    u.textContent="I-UPDATE";
    u.style.cssText="background:#22d3ee;color:#05071a;border:0;border-radius:8px;padding:8px 12px;font:700 13px system-ui,sans-serif";
    var x=document.createElement("button");
    x.textContent="\u2715";
    x.style.cssText="background:transparent;color:#fff;border:0;font-size:18px;padding:4px 8px";
    u.onclick=function(){
      t.textContent="Binubuksan ang download... Pagkatapos, buksan ang file at pindutin ang Install.";
      u.style.display="none";
      location.href=RAW+APK+"?v="+j.version;
    };
    x.onclick=function(){ b.remove(); };
    b.appendChild(t); b.appendChild(u); b.appendChild(x);
    document.body.appendChild(b);
  }
  function check(){
    last=Date.now();
    fetch(RAW+"version.json?t="+Date.now(),{cache:"no-store"})
      .then(function(r){ return r.json(); })
      .then(function(j){ if((j.version|0)>JFM_VER) show(j); })
      .catch(function(){});
  }
  setTimeout(check,4000);
  document.addEventListener("visibilitychange",function(){
    if(!document.hidden && Date.now()-last>30*60*1000) check();
  });
})();
</script>
'''


POP_MARK = "<!-- JFM_POPUP -->"
POP_BLOCK = POP_MARK + r'''
<style>
.popwrap{position:relative}
#eqPanel,#recent{position:absolute;left:0;right:0;bottom:calc(100% + 10px);margin:0;z-index:60;background:#171d5c;border:1px solid rgba(255,255,255,.28);box-shadow:0 -8px 28px rgba(0,0,0,.6);animation:jfmPopUp .18s ease-out}
#recent{max-height:45vh;overflow-y:auto;-webkit-overflow-scrolling:touch}
@keyframes jfmPopUp{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
</style>
<script>
(function(){
  var row=document.querySelector(".row"), eq=document.getElementById("eqPanel"), rc=document.getElementById("recent");
  var bE=document.getElementById("bEq"), bR=document.getElementById("bRecent");
  if(!row||!eq||!rc||!bE||!bR) return;
  var wrap=document.createElement("div");
  wrap.className="popwrap";
  row.parentNode.insertBefore(wrap,row);
  wrap.appendChild(row); wrap.appendChild(eq); wrap.appendChild(rc);
  function close(p,b){ p.classList.remove("show"); b.classList.remove("on"); }
  document.addEventListener("click",function(e){
    var t=e.target;
    if(bE.contains(t)){ if(eq.classList.contains("show")) close(rc,bR); return; }
    if(bR.contains(t)){ if(rc.classList.contains("show")) close(eq,bE); return; }
    if(eq.contains(t)||rc.contains(t)) return;
    close(eq,bE); close(rc,bR);
  });
})();
</script>
'''

EXIT_MARK = "<!-- JFM_EXIT -->"
EXIT_BLOCK = EXIT_MARK + r'''
<script>
(function(){
  var dlg=null, exiting=false;
  function openPop(){
    var e=document.getElementById("eqPanel"), r=document.getElementById("recent");
    return (e&&e.classList.contains("show"))||(r&&r.classList.contains("show"));
  }
  function closePops(){
    var e=document.getElementById("eqPanel"), r=document.getElementById("recent");
    var be=document.getElementById("bEq"), br=document.getElementById("bRecent");
    if(e){e.classList.remove("show"); if(be) be.classList.remove("on");}
    if(r){r.classList.remove("show"); if(br) br.classList.remove("on");}
  }
  function guard(){ try{ history.pushState({jfm:1},""); }catch(e){} }
  function hide(){ if(dlg){ dlg.remove(); dlg=null; } }
  function mkBtn(label,bg,fg){
    var b=document.createElement("button");
    b.textContent=label;
    b.style.cssText="flex:1;border:0;border-radius:12px;padding:12px 8px;font:700 15px system-ui,sans-serif;background:"+bg+";color:"+fg;
    return b;
  }
  function show(){
    if(dlg) return;
    dlg=document.createElement("div");
    dlg.style.cssText="position:fixed;inset:0;z-index:100000;background:rgba(3,5,25,.72);display:flex;align-items:center;justify-content:center;padding:24px";
    var card=document.createElement("div");
    card.style.cssText="width:100%;max-width:320px;background:#171d5c;border:1px solid rgba(255,255,255,.28);border-radius:20px;padding:20px 18px 16px;text-align:center;color:#fff;box-shadow:0 10px 40px rgba(0,0,0,.6)";
    var h=document.createElement("div");
    h.textContent="Lumabas sa Jeianne FM?";
    h.style.cssText="font:700 18px system-ui,sans-serif;margin-bottom:6px";
    var p=document.createElement("div");
    p.textContent="Titigil ang radyo kapag lumabas ka.";
    p.style.cssText="font:400 13px system-ui,sans-serif;color:#d8dcf6;margin-bottom:16px";
    var row=document.createElement("div");
    row.style.cssText="display:flex;gap:10px";
    var c=mkBtn("Cancel","rgba(85,85,140,.7)","#fff");
    var x=mkBtn("Exit","#e8365d","#fff");
    c.onclick=hide;
    dlg.onclick=function(ev){ if(ev.target===dlg) hide(); };
    x.onclick=doExit;
    row.appendChild(c); row.appendChild(x);
    card.appendChild(h); card.appendChild(p); card.appendChild(row);
    dlg.appendChild(card);
    document.body.appendChild(dlg);
  }
  function doExit(){
    try{ if(typeof playing!=="undefined" && playing) document.getElementById("play").click(); }catch(e){}
    exiting=true;
    try{
      var cap=window.Capacitor;
      if(cap && cap.Plugins && cap.Plugins.App && cap.Plugins.App.exitApp){ cap.Plugins.App.exitApp(); return; }
      if(navigator.app && navigator.app.exitApp && cap && cap.Plugins && cap.Plugins.App){ navigator.app.exitApp(); return; }
    }catch(e){}
    hide();
    var m=document.getElementById("msg");
    if(m) m.textContent="Huminto na ang radyo. Pindutin ang Back para tuluyang lumabas.";
    try{ history.back(); }catch(e){}
  }
  try{ history.replaceState({jfm:0},""); guard(); }catch(e){}
  window.addEventListener("popstate",function(){
    if(exiting) return;
    if(openPop()){ closePops(); guard(); return; }
    if(dlg){ hide(); guard(); return; }
    guard(); show();
  });
})();
</script>
'''

path = sys.argv[1]
s = open(path, encoding='utf-8').read()
for mark, block, name in ((UPD_MARK, UPD_BLOCK, 'update banner'), (POP_MARK, POP_BLOCK, 'upward popups (EQ, Recent)'), (EXIT_MARK, EXIT_BLOCK, 'exit confirmation')):
    if mark in s:
        print('already applied:', name)
    else:
        if s.count('</body>') != 1:
            print('FAIL: </body> not found exactly once'); sys.exit(1)
        s = s.replace('</body>', block + '</body>', 1)
        print('applied:', name)
open(path, 'w', encoding='utf-8').write(s)
