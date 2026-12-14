#!/usr/bin/env python3
"""Build www/index.html (the Windows and Android app page) from src/artifact.html.

The artifact is the same app that runs inside Claude. This script:
  - loads www/local-runtime.js first, so storage, files, downloads and Claude work on the device
  - points the PDF, ZIP and PDF-reading libraries and the fonts at www/vendor (works offline)
  - rewords the few places that talk about syncing through a Claude account
  - adds the ⋮ menu (backup, restore, auto-backup folder, history) and a Setup → Claude section
    where you enter your own API key

Every replacement must match exactly once, so a change to the artifact that breaks one
stops the build instead of quietly producing a broken app.
Run: python3 tools/make_local.py
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src" / "artifact.html"
OUT = ROOT / "www" / "index.html"

html = SRC.read_text(encoding="utf-8")


def sub(old, new, count=1):
    global html
    n = html.count(old)
    if n != count:
        sys.exit(f"make_local: expected {count} match(es), found {n}:\n  {old[:120]}")
    html = html.replace(old, new)


# ---------- runtime and offline libraries ----------
sub('<meta name="viewport" content="width=device-width, initial-scale=1">',
    '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
    '<script src="local-runtime.js"></script>')
sub('<link rel="preconnect" href="https://fonts.googleapis.com">\n', '')
sub('<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;700&display=swap" rel="stylesheet">',
    '<link href="vendor/fonts/fonts.css" rel="stylesheet">')
sub("https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js", "vendor/jspdf.umd.min.js")
sub("https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js", "vendor/jszip.min.js")
sub("https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js", "vendor/pdf.worker.min.js", count=2)
sub("https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js", "vendor/pdf.min.js")

# ---------- wording: data lives on this device ----------
sub("el.textContent=pend?'Saving…':S.offline?'Reconnecting…':'Synced'",
    "el.textContent=pend?'Saving…':S.offline?'Not saved':'Saved on this device'")
sub("(uses your Claude account)", "(needs your Claude API key above)")
sub("Turn on “Let Claude…” in Setup to use the assistant.",
    "Add your Claude API key in Setup, and tick “Let Claude…”, to use the assistant.")
sub("Everything syncs to every device where you open this page signed in to your Claude account.",
    "Everything is stored on this device. Use ⋮ → Download backup to copy your books to another device.")
sub("$('#sync').textContent='Open this page in Claude to sync'", "$('#sync').textContent='Storage not available'")
sub("$('#sync').textContent='Sign in to Claude to see your books'",
    "$('#sync').textContent='Could not open storage on this device'")
sub("toast('Your books could not be reached. Check your connection.')",
    "toast('Your books could not be read from this device.')")
sub("'Receipts can only be added by the owner or an editor, signed in.'",
    "'Receipt storage is not available on this device.'")

# ---------- ⋮ menu in the header ----------
sub(' <div id="sync" data-s="busy">Connecting…</div>\n</div></header>',
    ''' <div id="sync" data-s="busy">Opening…</div>
 <div class="kebab"><button id="kbB" aria-label="More options" aria-haspopup="true" aria-expanded="false">⋮</button>
  <div id="kbM" role="menu" hidden>
   <button role="menuitem" data-kb="backup">Download backup</button>
   <button role="menuitem" data-kb="restore">Restore a backup</button>
   <button role="menuitem" data-kb="folder" hidden>Open auto-backup folder</button>
   <button role="menuitem" data-kb="history">Change history</button>
   <button role="menuitem" data-kb="setup">Setup</button>
  </div></div>
</div></header>
<style>
.kebab{position:relative;flex:none}
#kbB{min-height:40px;width:40px;padding:0;font-size:22px;line-height:1;border-radius:10px}
#kbM{position:absolute;right:0;top:46px;z-index:40;background:var(--card);border:1px solid var(--line);border-radius:12px;box-shadow:0 10px 30px rgb(0 0 0/.18);padding:6px;display:grid;min-width:230px}
#kbM button{border:0;background:none;text-align:start;min-height:42px;font-weight:400}
#kbM button:hover{background:var(--mist)}
.top .wrap{padding-top:env(safe-area-inset-top)}
</style>''')

# ---------- Setup → Claude ----------
sub(' <label class="chk" style="margin-top:16px"><input type="checkbox" id="sAi">',
    ''' <h3>Claude</h3>
 <p class="mut sm">Receipt reading, category suggestions and the Assistant use Claude with your own API key from console.anthropic.com. Usage is billed to that account. The key is kept only on this device. Everything else works offline without it.</p>
 <div class="set">
  <label>API key<input id="lcKey" type="password" autocomplete="off" placeholder="sk-ant-…" spellcheck="false"></label>
  <label>Model<select id="lcModel"><option value="claude-sonnet-5-5">Claude Sonnet 5.5 (recommended)</option><option value="claude-opus-5-5">Claude Opus 5.5 (most capable, costs more)</option><option value="claude-haiku-5-5">Claude Haiku 5.5 (fastest, cheapest)</option></select></label>
 </div>
 <div class="acts" style="margin:10px 0 0"><button class="s" id="lcSave" type="button">Save key</button><button class="s" id="lcTest" type="button">Test connection</button><button class="s x" id="lcDel" type="button">Remove key</button><span class="mut sm" id="lcMsg" style="align-self:center"></span></div>
 <label class="chk" style="margin-top:16px"><input type="checkbox" id="sAi">''')

# ---------- device-only script ----------
LOCAL_JS = r'''
<script>
(()=>{const $=s=>document.querySelector(s);
 const B=$('#kbB'),M=$('#kbM');const close=()=>{M.hidden=true;B.setAttribute('aria-expanded','false')};
 B.onclick=e=>{e.stopPropagation();M.hidden=!M.hidden;B.setAttribute('aria-expanded',String(!M.hidden))};
 document.addEventListener('click',e=>{if(!e.target.closest('.kebab'))close()});
 document.addEventListener('keydown',e=>{if(e.key==='Escape')close()});
 if(window.desktop&&window.desktop.openBackups)M.querySelector('[data-kb=folder]').hidden=false;
 M.onclick=e=>{const b=e.target.closest('[data-kb]');if(!b)return;close();const k=b.dataset.kb;
  if(k==='backup')$('#sBackup').click();else if(k==='restore')$('#sRestoreB').click();
  else if(k==='folder')window.desktop.openBackups();else location.hash='#'+k};
 const KEY='cb-claude-key',MOD='cb-claude-model',msg=t=>$('#lcMsg').textContent=t;
 const fill=()=>{const k=localStorage.getItem(KEY)||'';$('#lcKey').value='';$('#lcKey').placeholder=k?'Saved: sk-ant-…'+k.slice(-4):'sk-ant-…';$('#lcModel').value=localStorage.getItem(MOD)||'claude-sonnet-5-5';$('#lcDel').hidden=!k};fill();
 for(const id of ['lcKey','lcModel'])$('#'+id).addEventListener('input',e=>e.stopPropagation());
 $('#lcModel').onchange=e=>{e.stopPropagation();localStorage.setItem(MOD,e.target.value);msg('Model saved')};
 $('#lcSave').onclick=()=>{const k=$('#lcKey').value.trim();if(!k){msg('Paste your API key first');return}if(!/^sk-ant-/.test(k)){msg('That does not look like an Anthropic API key (it starts with sk-ant-)');return}
  localStorage.setItem(KEY,k);msg('Saved. Restarting…');setTimeout(()=>location.reload(),600)};
 $('#lcDel').onclick=e=>{const b=e.target;if(!b.dataset.sure){b.dataset.sure=1;b.textContent='Tap again to remove';return}localStorage.removeItem(KEY);msg('Removed. Restarting…');setTimeout(()=>location.reload(),600)};
 $('#lcTest').onclick=async()=>{const s=await claude.use('sample');if(!s){msg('Save a key first');return}msg('Testing…');
  try{const r=await s('Reply with the single word: ready',{modelTier:'quick'});msg(/ready/i.test(r.text)?'Connected. Claude features are ready.':'Connected.')}
  catch(e){msg(e&&e.code==='not_granted'?'The key was refused. Check it on console.anthropic.com.':e&&e.code==='rate_limited'?'Claude is busy or your account has no credit left.':'Could not reach Claude: '+((e&&e.message)||'check your internet connection'))}};
})();
</script>
</body>'''
sub("</body>", LOCAL_JS)

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(html, encoding="utf-8")
print(f"make_local: wrote {OUT.relative_to(ROOT)} ({len(html):,} bytes)")
