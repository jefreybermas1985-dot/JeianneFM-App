#!/usr/bin/env python3
"""Idempotent patches for the Jeianne FM index.html. usage: apply_patches.py index.html"""
import sys

MARK = "<!-- JFM_UPDATE -->"
BLOCK = MARK + r'''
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

path = sys.argv[1]
s = open(path, encoding='utf-8').read()
if MARK in s:
    print('already applied: update banner')
else:
    if s.count('</body>') != 1:
        print('FAIL: </body> not found exactly once'); sys.exit(1)
    s = s.replace('</body>', BLOCK + '</body>', 1)
    print('applied: update banner')
open(path, 'w', encoding='utf-8').write(s)
