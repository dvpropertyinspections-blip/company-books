/* Company Books - local runtime.
   Gives the app the same services it has inside Claude, but everything is stored on this device:
   - db: documents in IndexedDB
   - assets: receipt photos and files in IndexedDB
   - downloads: Save dialog on Windows, share sheet on Android
   - sample: Claude, only if you add your own API key in Setup */
(function () {
  'use strict';
  const IDB_NAME = 'company-books';
  let idbP = null;
  function idb() {
    return idbP || (idbP = new Promise((res, rej) => {
      const r = indexedDB.open(IDB_NAME, 1);
      r.onupgradeneeded = () => { const d = r.result; d.createObjectStore('docs'); d.createObjectStore('assets'); };
      r.onsuccess = () => res(r.result);
      r.onerror = () => rej(r.error);
    }));
  }
  function store(name, mode, fn) {
    return idb().then(d => new Promise((res, rej) => {
      const t = d.transaction(name, mode); const s = t.objectStore(name); let out;
      try { out = fn(s); } catch (e) { rej(e); return; }
      t.oncomplete = () => res(out && 'result' in out ? out.result : out);
      t.onerror = () => rej(t.error); t.onabort = () => rej(t.error);
    }));
  }
  const clone = v => v === undefined ? undefined : JSON.parse(JSON.stringify(v));
  const err = (code, message) => ({ code, message });

  /* ---------------- documents ---------------- */
  const DOCS = new Map();
  const ready = (async () => {
    try {
      const [keys, vals] = await Promise.all([store('docs', 'readonly', s => s.getAllKeys()), store('docs', 'readonly', s => s.getAll())]);
      keys.forEach((k, i) => DOCS.set(k, vals[i]));
    } catch (e) { console.error('Could not open local storage', e); }
  })();
  const parentOf = p => p.split('/').slice(0, -1).join('/');
  const segs = p => String(p).split('/').filter(Boolean);
  function checkPath(p, even) {
    const s = segs(p);
    if (!s.length || (s.length % 2 === 0) !== even) throw new TypeError((even ? 'Document' : 'Collection') + ' path has the wrong number of segments: ' + p);
    for (const x of s) if (!/^[A-Za-z0-9_\-.~:@+]{1,200}$/.test(x) || x === '.' || x === '..') throw new TypeError('Bad path segment: ' + x);
    return s.join('/');
  }
  const docListeners = new Map(), colListeners = new Set();
  const meta = { fromCache: false, hasPendingWrites: false };
  const docSnap = (path) => { const d = DOCS.get(path); return { id: path.split('/').pop(), exists: d !== undefined, data: () => clone(d), metadata: meta }; };
  let pendingNotify = new Set(), notifyQueued = false;
  function notify(path) {
    pendingNotify.add(path);
    if (notifyQueued) return; notifyQueued = true;
    queueMicrotask(() => {
      notifyQueued = false; const paths = pendingNotify; pendingNotify = new Set();
      for (const p of paths) for (const l of docListeners.get(p) || []) try { l(docSnap(p)); } catch (e) { console.error(e); }
      const parents = new Set([...paths].map(parentOf));
      for (const l of colListeners) if (parents.has(l.col)) l.fire();
    });
    scheduleAutoBackup();
  }
  function persist(path) {
    const d = DOCS.get(path);
    return (d === undefined ? store('docs', 'readwrite', s => s.delete(path)) : store('docs', 'readwrite', s => s.put(d, path)))
      .catch(e => { console.error(e); throw err('unavailable', 'Could not save on this device: ' + (e && e.message)); });
  }
  function merge(a, b) { const o = { ...a }; for (const [k, v] of Object.entries(b)) o[k] = v && typeof v === 'object' && !Array.isArray(v) && o[k] && typeof o[k] === 'object' && !Array.isArray(o[k]) ? merge(o[k], v) : v; return o; }
  function runQuery(col, f, order, lim) {
    let L = [];
    for (const [p, d] of DOCS) if (parentOf(p) === col) L.push([p, d]);
    for (const [k, op, v] of f) L = L.filter(([, d]) => {
      const x = d[k];
      switch (op) {
        case '==': return JSON.stringify(x) === JSON.stringify(v); case '!=': return JSON.stringify(x) !== JSON.stringify(v);
        case '<': return x < v; case '<=': return x <= v; case '>': return x > v; case '>=': return x >= v;
        case 'in': return (v || []).some(y => JSON.stringify(y) === JSON.stringify(x)); case 'not-in': return !(v || []).some(y => JSON.stringify(y) === JSON.stringify(x));
        case 'array-contains': return Array.isArray(x) && x.some(y => JSON.stringify(y) === JSON.stringify(v)); default: return false;
      }
    });
    if (order) { const [k, dir] = order; L.sort((a, b) => { const x = a[1][k], y = b[1][k]; if (x === y) return 0; if (x === undefined) return 1; if (y === undefined) return -1; return (x < y ? -1 : 1) * (dir === 'desc' ? -1 : 1); }); }
    else L.sort((a, b) => a[0] < b[0] ? -1 : 1);
    if (lim) L = L.slice(0, lim);
    const docs = L.map(([p]) => docSnap(p));
    return { docs, size: docs.length, empty: !docs.length, docChanges: () => docs.map((d, i) => ({ type: 'added', doc: d, oldIndex: -1, newIndex: i })), metadata: meta };
  }
  function docRef(path) {
    path = checkPath(path, true);
    return {
      id: path.split('/').pop(), path,
      async get() { await ready; return docSnap(path); },
      async set(data) { await ready; if (!data || typeof data !== 'object' || Array.isArray(data)) throw err('invalid_argument', 'Body must be an object'); DOCS.set(path, clone(data)); notify(path); await persist(path); },
      async update(data) { await ready; const cur = DOCS.get(path); if (cur === undefined) throw err('invalid_argument', 'Document does not exist'); DOCS.set(path, merge(cur, clone(data))); notify(path); await persist(path); },
      async delete() { await ready; DOCS.delete(path); notify(path); await persist(path); },
      async acquire() { return { acquired: true, version: 1, expiresAt: new Date(Date.now() + 30000).toISOString() }; },
      onSnapshot(next) {
        let on = true; const fn = s => on && next(s);
        if (!docListeners.has(path)) docListeners.set(path, new Set()); docListeners.get(path).add(fn);
        ready.then(() => on && next(docSnap(path)));
        return () => { on = false; docListeners.get(path).delete(fn); };
      },
      collection(sub) { return colRef(path + '/' + sub); }
    };
  }
  function query(col, f, order, lim) {
    return {
      where: (k, op, v) => query(col, [...f, [k, op, v]], order, lim),
      orderBy: (k, dir) => query(col, f, [k, dir || 'asc'], lim),
      limit: n => query(col, f, order, n),
      async get() { await ready; return runQuery(col, f, order, lim); },
      onSnapshot(next) {
        let on = true; const l = { col, fire: () => { if (on) try { next(runQuery(col, f, order, lim)); } catch (e) { console.error(e); } } };
        colListeners.add(l); ready.then(l.fire);
        return () => { on = false; colListeners.delete(l); };
      }
    };
  }
  function colRef(path) {
    path = checkPath(path, false);
    const q = query(path, [], null, 0);
    return Object.assign(q, {
      path,
      doc(id) { return docRef(path + '/' + (id || (Date.now().toString(36) + Math.random().toString(36).slice(2, 10)))); },
      async add(data) { const r = this.doc(); await r.set(data); return r; }
    });
  }
  const DB = Object.freeze({ doc: docRef, collection: colRef });

  /* ---------------- daily backup file (Windows) ---------------- */
  let abTimer = null;
  function scheduleAutoBackup() {
    if (!window.desktop || !window.desktop.autoBackup) return;
    clearTimeout(abTimer);
    abTimer = setTimeout(() => {
      const cols = {}; const map = { txns: 1, receipts: 1, rules: 1, customers: 1, vendors: 1, invoices: 1, bills: 1, recon: 1, plans: 1, filings: 1, dismissed: 1 };
      for (const [p, d] of DOCS) { const [c, id] = p.split('/'); if (map[c] && p.split('/').length === 2) (cols[c] = cols[c] || []).push({ ...d, id }); }
      const json = JSON.stringify({ app: 'company-books', version: 2, exported: new Date().toISOString(), settings: DOCS.get('config/settings') || null, collections: cols });
      window.desktop.autoBackup(json).catch(e => console.warn('Auto backup failed', e));
    }, 20000);
  }

  /* ---------------- files (receipts, logo) ---------------- */
  const urlCache = new Map();
  const newId = () => 'a' + Date.now().toString(36) + Math.random().toString(36).slice(2, 8);
  async function getBlob(id) { await ready; return store('assets', 'readonly', s => s.get(id)); }
  async function objUrl(id) { if (urlCache.has(id)) return urlCache.get(id); const b = await getBlob(id); if (!b) return null; const u = URL.createObjectURL(b); urlCache.set(id, u); return u; }
  const ASSETS = Object.freeze({
    async upload(blob) {
      if (!(blob instanceof Blob)) throw err('invalid_argument', 'Not a file');
      const id = newId(); const b = blob.type ? blob : new Blob([blob], { type: 'application/octet-stream' });
      await store('assets', 'readwrite', s => s.put(b, id));
      return { id, url: 'asset:' + id, sizeBytes: b.size, contentType: b.type };
    },
    async list() { const keys = await store('assets', 'readonly', s => s.getAllKeys()); return { assets: keys.map(id => ({ id, url: 'asset:' + id })), usage: {} }; },
    async delete(id) { await store('assets', 'readwrite', s => s.delete(id)); const u = urlCache.get(id); if (u) { URL.revokeObjectURL(u); urlCache.delete(id); } }
  });
  // fetch('asset:...') returns the stored file
  const realFetch = window.fetch.bind(window);
  window.fetch = function (u, o) {
    const s = typeof u === 'string' ? u : (u && u.url) || '';
    if (s.startsWith('asset:')) return getBlob(s.slice(6)).then(b => { if (!b) throw new TypeError('File not found on this device'); return new Response(b, { headers: { 'content-type': b.type || 'application/octet-stream' } }); });
    return realFetch(u, o);
  };
  // <img src="asset:..."> shows the stored file
  function hydrate(el) {
    const src = el.getAttribute('src') || '';
    if (!src.startsWith('asset:')) return;
    el.setAttribute('data-asset', src); el.removeAttribute('src');
    objUrl(src.slice(6)).then(u => { if (u && el.getAttribute('data-asset') === src) el.src = u; });
  }
  new MutationObserver(ms => {
    for (const m of ms) {
      if (m.type === 'attributes') { if (m.target.tagName === 'IMG') hydrate(m.target); continue; }
      for (const n of m.addedNodes) { if (n.nodeType !== 1) continue; if (n.tagName === 'IMG') hydrate(n); n.querySelectorAll && n.querySelectorAll('img[src^="asset:"]').forEach(hydrate); }
    }
  }).observe(document.documentElement, { subtree: true, childList: true, attributes: true, attributeFilter: ['src'] });
  // clicking a link to a stored file opens a viewer
  document.addEventListener('click', async e => {
    const a = e.target.closest && e.target.closest('a[href^="asset:"]'); if (!a) return;
    e.preventDefault(); e.stopPropagation();
    const id = a.getAttribute('href').slice(6); const b = await getBlob(id); if (!b) return;
    const u = await objUrl(id); const v = document.createElement('div');
    v.style.cssText = 'position:fixed;inset:0;z-index:100;background:rgba(0,0,0,.85);display:grid;grid-template-rows:auto 1fr;padding:12px;gap:10px';
    const bar = document.createElement('div'); bar.style.cssText = 'display:flex;gap:8px;justify-content:flex-end';
    const mk = (t, fn) => { const x = document.createElement('button'); x.textContent = t; x.style.cssText = 'min-height:44px;padding:0 16px;border-radius:12px;border:0;background:#f5c330;color:#1c1c1c;font:600 15px Inter,system-ui,sans-serif'; x.onclick = fn; bar.append(x); };
    mk('Save a copy', () => DOWNLOADS.save({ filename: 'receipt-' + id + (b.type === 'application/pdf' ? '.pdf' : b.type === 'image/png' ? '.png' : '.jpg'), data: b }).catch(() => {}));
    mk('Close', () => v.remove());
    let body;
    if (/^image\//.test(b.type)) { body = document.createElement('img'); body.src = u; body.style.cssText = 'max-width:100%;max-height:100%;object-fit:contain;margin:auto'; }
    else { body = document.createElement('iframe'); body.src = u; body.style.cssText = 'width:100%;height:100%;border:0;background:#fff;border-radius:8px'; }
    v.append(bar, body); v.addEventListener('click', ev => { if (ev.target === v) v.remove(); }); document.body.append(v);
  }, true);

  /* ---------------- downloads ---------------- */
  const toB64 = blob => new Promise((res, rej) => { const r = new FileReader(); r.onload = () => res(String(r.result).split(',')[1] || ''); r.onerror = () => rej(r.error); r.readAsDataURL(blob); });
  function capPlugin(name) { const C = window.Capacitor; if (!C) return null; return (C.Plugins && C.Plugins[name]) || (C.registerPlugin ? C.registerPlugin(name) : null); }
  const isNative = () => !!(window.Capacitor && window.Capacitor.isNativePlatform && window.Capacitor.isNativePlatform());
  const DOWNLOADS = Object.freeze({
    async save({ filename, data }) {
      const blob = data instanceof Blob ? data : new Blob([data]);
      if (window.desktop && window.desktop.saveFile) {
        const r = await window.desktop.saveFile(String(filename), await blob.arrayBuffer());
        if (!r) throw err('declined', 'Save cancelled'); return { status: 'saved' };
      }
      if (isNative()) {
        const FS = capPlugin('Filesystem'), SH = capPlugin('Share');
        const safe = String(filename).replace(/[^\w.\- ]+/g, '_');
        const w = await FS.writeFile({ path: safe, data: await toB64(blob), directory: 'CACHE' });
        try { await SH.share({ title: safe, url: w.uri, dialogTitle: 'Save or send ' + safe }); }
        catch (e) { throw err('declined', 'Share cancelled'); }
        return { status: 'saved' };
      }
      const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = filename; document.body.append(a); a.click(); a.remove();
      setTimeout(() => URL.revokeObjectURL(a.href), 60000); return { status: 'saved' };
    }
  });

  /* ---------------- Claude (optional, your own API key) ---------------- */
  function makeSample() {
    const key = (localStorage.getItem('cb-claude-key') || '').trim();
    if (!key) return null;
    const model = () => localStorage.getItem('cb-claude-model') || 'claude-sonnet-5-5';
    async function call(body, signal) {
      let r;
      try {
        r = await realFetch('https://api.anthropic.com/v1/messages', { method: 'POST', signal, headers: { 'content-type': 'application/json', 'x-api-key': key, 'anthropic-version': '2023-06-01', 'anthropic-dangerous-direct-browser-access': 'true' }, body: JSON.stringify(body) });
      } catch (e) { if (signal && signal.aborted) throw err('cancelled', 'Stopped'); throw err('upstream_error', 'No internet connection, or Claude could not be reached'); }
      const j = await r.json().catch(() => null);
      if (!r.ok) {
        const m = (j && j.error && j.error.message) || ('HTTP ' + r.status);
        throw err(r.status === 429 || r.status === 529 ? 'rate_limited' : r.status === 401 || r.status === 403 ? 'not_granted' : r.status === 413 ? 'prompt_too_large' : 'upstream_error', m);
      }
      return j;
    }
    function mergeTurns(msgs) { const out = []; for (const m of msgs) { const last = out[out.length - 1]; if (last && last.role === m.role && typeof last.content === 'string' && typeof m.content === 'string') last.content += '\n\n' + m.content; else out.push({ role: m.role, content: m.content }); } return out; }
    async function sample(input, opts) {
      opts = opts || {};
      if (opts.signal && opts.signal.aborted) throw err('cancelled', 'Stopped');
      let msgs = mergeTurns(typeof input === 'string' ? [{ role: 'user', content: input }] : input.map(m => ({ role: m.role, content: String(m.content) })));
      if (opts.images) {
        const list = opts.images instanceof Blob ? [opts.images] : [...opts.images];
        const last = msgs[msgs.length - 1]; const blocks = [];
        for (const b of list.slice(0, 5)) blocks.push({ type: 'image', source: { type: 'base64', media_type: b.type || 'image/jpeg', data: await toB64(b) } });
        last.content = [...blocks, { type: 'text', text: last.content }];
      }
      const mdl = opts.model || (opts.modelTier === 'quick' ? 'claude-haiku-5-5' : model());
      const tools = (opts.tools || []).map(t => ({ name: t.name, description: t.description, input_schema: t.inputSchema || { type: 'object', properties: {} } }));
      let text = '';
      for (let round = 0; round < 8; round++) {
        const body = { model: mdl, max_tokens: 4096, messages: msgs };
        if (tools.length) body.tools = tools;
        const j = await call(body, opts.signal);
        const part = (j.content || []).filter(c => c.type === 'text').map(c => c.text).join('');
        if (part) { text = text ? text + '\n\n' + part : part; try { opts.onText && opts.onText({ text, delta: part }); } catch (e) { console.error(e); } }
        const uses = (j.content || []).filter(c => c.type === 'tool_use');
        if (j.stop_reason !== 'tool_use' || !uses.length) {
          if (!text) throw err('empty_completion', 'No answer');
          return { text, truncated: j.stop_reason === 'max_tokens', modelTierApplied: opts.modelTier || 'default' };
        }
        msgs.push({ role: 'assistant', content: j.content });
        const results = [];
        for (const u of uses) {
          const t = (opts.tools || []).find(x => x.name === u.name); let out, isErr = false;
          try { out = t ? await t.execute(u.input || {}, { signal: opts.signal || new AbortController().signal }) : 'Error: unknown tool'; }
          catch (e) { out = 'Error: ' + ((e && e.message) || e); isErr = true; }
          results.push({ type: 'tool_result', tool_use_id: u.id, content: (typeof out === 'string' ? out : JSON.stringify(out)).slice(0, 32000), is_error: isErr });
        }
        msgs.push({ role: 'user', content: results });
      }
      return { text, truncated: true, modelTierApplied: opts.modelTier || 'default' };
    }
    sample.json = async function (input, opts) {
      const add = '\n\nReply with only the JSON value and nothing else.';
      const inp = typeof input === 'string' ? input + add : input.map((m, i) => i === input.length - 1 ? { ...m, content: m.content + add } : m);
      const r = await sample(inp, opts); const t = r.text.trim();
      const tries = [t]; const f = t.match(/```(?:json)?\s*([\s\S]*?)```/); if (f) tries.push(f[1]);
      const a = [t.indexOf('{'), t.indexOf('[')].filter(x => x >= 0); const b = Math.max(t.lastIndexOf('}'), t.lastIndexOf(']'));
      if (a.length && b > Math.min(...a)) tries.push(t.slice(Math.min(...a), b + 1));
      for (const x of tries) try { return JSON.parse(x); } catch (e) { }
      throw { code: 'invalid_json', message: 'The answer was not JSON', text: t };
    };
    sample.limits = async () => ({ maxPromptBytes: 262144, images: { maxCount: 5, maxInputBytes: 20e6, mediaTypes: ['image/jpeg', 'image/png', 'image/webp', 'image/gif'] }, tools: { maxCount: 20 }, modelTiers: ['default', 'quick', 'complex'] });
    return sample;
  }
  const SAMPLE = makeSample();

  window.claude = Object.freeze({
    use(name) {
      if (name === 'db') return ready.then(() => DB);
      if (name === 'assets') return Promise.resolve(ASSETS);
      if (name === 'downloads') return Promise.resolve(DOWNLOADS);
      if (name === 'sample') return Promise.resolve(SAMPLE);
      return Promise.resolve(null);
    },
    local: true
  });
})();
