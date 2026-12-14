#!/usr/bin/env python3
"""Takes the screenshots used in the README and the docs site.

It serves the built app (www/), fills it with a made-up sample company, then photographs each screen.
Usage: python3 tools/screenshots.py [www-folder] [output-folder]
Needs: pip install playwright && python -m playwright install --with-deps chromium
"""
import functools, http.server, pathlib, sys, threading
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
WWW = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "www"
OUT = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "docs" / "img"
OUT.mkdir(parents=True, exist_ok=True)

# The sample company. Everything here is invented.
SEED = r"""
async () => {
 const db = await claude.use('db'), as = await claude.use('assets');
 const pad = n => String(n).padStart(2, '0'), ds = d => d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate());
 const T = new Date(); const day = n => { const d = new Date(T); d.setDate(d.getDate() + n); return ds(d) };
 const start = new Date(T.getFullYear() - 1, T.getMonth(), 1);
 let seq = 0; const id = p => p + (++seq).toString(36).padStart(4, '0');
 const put = (c, i, d) => db.doc(c + '/' + i).set(d);
 let rnd = 7; const R = () => (rnd = (rnd * 16807) % 2147483647) / 2147483647;
 const r2 = n => Math.round(n * 100) / 100;
 await put('config', 'settings', { company: 'Northwind Property Inspections Ltd.', bn: '123456789 RT0001', email: 'office@northwind.example', phone: '403-555-0142',
  addr: '200 Example Avenue SW\nCalgary, AB T2P 0A0', note: 'Thank you for your business. Payment by e-Transfer to office@northwind.example.', terms: 30, ye: '12-31', gstFreq: 'quarterly', qbDate: 'DMY', ai: true,
  openDate: ds(start), taxRate: 11, cashFloor: 8000, taxAcct: 'sav', lockDate: '', ccpc3: false,
  accts: [{ id: 'chq', name: 'RBC business chequing', type: 'bank', open: 18500 }, { id: 'visa', name: 'RBC Visa business', type: 'card', open: 640 }, { id: 'sav', name: 'Tax savings', type: 'bank', open: 4000 }] });
 const C = [['Bowness Realty', 'deals@bowness.example'], ['Prairie Home Buyers', 'ap@prairiehomes.example'], ['Elbow River Property Mgmt', 'accounts@elbowriver.example'], ['Glenmore Lending', 'files@glenmore.example'], ['A. Nguyen', 'anguyen@example.com']];
 const cust = []; for (const [name, email] of C) { const i = id('c'); cust.push(i); await put('customers', i, { name, email, addr: 'Calgary, AB' }) }
 const V = { shell: { name: 'Shell', type: 'supplier', match: 'SHELL' }, jordan: { name: 'Jordan Lee Inspections', type: 'contractor', match: 'JORDAN LEE', addr: '14 Sample Cres, Airdrie AB', bn: '' }, sam: { name: 'Sam Patel', type: 'staff', match: 'SAM PATEL', addr: '9 Demo St, Calgary AB' }, staples: { name: 'Staples', type: 'supplier', match: 'STAPLES' }, tech: { name: 'InspectTech Software', type: 'supplier', match: 'INSPECTTECH' } };
 for (const [k, v] of Object.entries(V)) await put('vendors', k, v);
 for (const [m, c] of [['shell', 'vehicle'], ['inspecttech', 'software'], ['telus', 'phone'], ['staples', 'office']]) await put('rules', id('r'), { match: m, cat: c, tax: 'GST5' });
 const tx = []; const T0 = d => d <= day(0);
 const add = (d, desc, amt, acct, cat, extra) => { if (!T0(d)) return null; const t = { id: id('t'), date: d, desc, amt: r2(amt), acct, cat, tax: '', gst: null, reviewed: true, src: 'csv', rcpts: [], created: d + 'T12:00:00Z', hash: id('h'), ...extra }; tx.push(t); return t };
 let inv = 1000; const invs = [];
 for (let m = 0; m < 13; m++) {
  const ms = new Date(start.getFullYear(), start.getMonth() + m, 1); const D = n => ds(new Date(ms.getFullYear(), ms.getMonth(), n));
  add(D(1), 'PREAUTHORIZED DEBIT OFFICE LEASE', -1450, 'chq', 'rent');
  add(D(4), 'TELUS MOBILITY PAD', -112.4, 'chq', 'phone');
  add(D(6), 'INSPECTTECH SOFTWARE SUBSCRIPTION', -89.25, 'visa', 'software', { payee: 'tech' });
  add(D(28), 'MONTHLY FEE', -14.95, 'chq', 'bank');
  for (const w of [3, 10, 17, 24]) add(D(w), 'SHELL C' + (4400 + w) + ' CALGARY AB', -(62 + R() * 55), 'visa', 'vehicle', { payee: 'shell' });
  if (m % 2) add(D(12), 'THE KEG MANSION CALGARY', -(85 + R() * 60), 'visa', 'meals');
  if (m % 3 === 1) add(D(14), 'STAPLES STORE 123', -(40 + R() * 90), 'visa', 'office', { payee: 'staples' });
  for (const w of [13, 27]) add(D(w), 'E-TRANSFER SAM PATEL PAYROLL', -2140, 'chq', 'wages', { payee: 'sam' });
  add(D(20), 'E-TRANSFER JORDAN LEE', -(900 + Math.round(R() * 6) * 150), 'chq', 'sub', { payee: 'jordan', tax: 'NONE' });
  const vp = add(D(22), 'PAYMENT RBC VISA', -1, 'chq', 'transfer', { xfer: 'visa' }); const vc = add(D(22), 'PAYMENT - THANK YOU', 1, 'visa', 'transfer', { xfer: 'chq' });
  if (vp) { vp.amt = -900; vc.amt = 900 }
  if (m % 3 === 0 && m) add(D(28), 'CRA GST/HST PAYMENT', -(1100 + R() * 400), 'chq', 'gstremit');
  add(D(25), 'TFR TO TAX SAVINGS', -800, 'chq', 'transfer', { xfer: 'sav' }); add(D(25), 'TFR FROM CHEQUING', 800, 'sav', 'transfer', { xfer: 'chq' });
  for (let k = 0; k < 11; k++) {
   const d = D(1 + k * 2.6 | 0); if (!T0(d)) continue; const c = cust[Math.floor(R() * cust.length)]; const p = [650, 725, 800, 950, 1150][Math.floor(R() * 5)];
   const i = { id: id('i'), kind: 'invoice', num: String(++inv), cust: c, date: d, due: ds(new Date(new Date(d).getTime() + 30 * 864e5)), items: [{ d: 'Residential home inspection', q: 1, p, tax: 'GST5', cat: 'sales' }, ...(R() > .6 ? [{ d: 'Radon test kit and lab fee', q: 1, p: 180, tax: 'GST5', cat: 'sales' }] : [])], notes: '', status: 'sent', payments: [] };
   const total = r2(i.items.reduce((s, x) => s + x.p, 0) * 1.05); const payDay = new Date(new Date(d).getTime() + (8 + Math.floor(R() * 25)) * 864e5);
   if (ds(payDay) <= day(-4) && !(m === 12 && k > 4) && !(m === 10 && k === 1)) { const t = add(ds(payDay), 'MOBILE DEPOSIT ' + C[cust.indexOf(c)][0].toUpperCase(), total, 'chq', 'ar', { link: { type: 'inv', id: i.id, ids: [i.id] }, tax: 'NONE' }); if (t) i.payments.push({ date: t.date, amt: total, txnId: t.id }) }
   invs.push(i) }
 }
 add(day(-2), 'AMZN MKTP CA*2K4', -64.18, 'visa', ''); add(day(-3), 'HOME DEPOT #7041', -212.66, 'visa', ''); add(day(-5), 'PARKING CALGARY 0021', -18, 'visa', 'vehicle', { reviewed: false });
 add(day(-6), 'COSTCO WHOLESALE #540', -138.9, 'visa', 'supplies', { reviewed: false }); add(day(-1), 'E-TRANSFER RECEIVED A NGUYEN', 787.5, 'chq', '');
 invs.push({ id: id('i'), kind: 'invoice', num: String(++inv), cust: cust[1], date: day(0), due: day(30), items: [{ d: 'Pre-listing inspection', q: 1, p: 650, tax: 'GST5', cat: 'sales' }], notes: '', status: 'draft', payments: [] });
 invs.push({ id: id('i'), kind: 'estimate', num: 'E-14', cust: cust[2], date: day(-3), due: day(27), items: [{ d: 'Annual inspection, 12-unit building', q: 12, p: 325, tax: 'GST5', cat: 'sales' }], notes: 'Includes written report per unit.', status: 'sent', payments: [] });
 invs.push({ id: id('i'), kind: 'invoice', tpl: true, num: '', cust: cust[2], date: day(0), items: [{ d: 'Monthly property condition checks', q: 1, p: 1200, tax: 'GST5', cat: 'sales' }], notes: '', status: 'draft', payments: [], recur: { every: 'month', next: day(12), terms: 15 } });
 for (const i of invs) await put('invoices', i.id, i);
 const b1 = { id: id('b'), vend: 'tech', num: 'IT-8821', date: day(-40), due: day(-10), items: [{ d: 'Annual report templates', q: 1, p: 480, tax: 'GST5', cat: 'software' }], status: 'open', payments: [], rcpts: [] };
 const b2 = { id: id('b'), vend: 'staples', num: 'ST-5540', date: day(-9), due: day(21), items: [{ d: 'Moisture meter and ladder', q: 1, p: 389, tax: 'GST5', cat: 'supplies' }], status: 'open', payments: [], rcpts: [] };
 const bt = add(day(-8), 'ONLINE BILL PAYMENT INSPECTTECH', -504, 'chq', 'ap', { link: { type: 'bill', id: b1.id, ids: [b1.id] }, tax: 'NONE' }); b1.payments.push({ date: bt.date, amt: 504, txnId: bt.id });
 await put('bills', b1.id, b1); await put('bills', b2.id, b2);
 // receipts drawn on a canvas
 const fuel = tx.filter(t => t.payee === 'shell').slice(-4);
 const mk = async (vendor, date, total, gst, lines) => { const c = document.createElement('canvas'); c.width = 360; c.height = 520; const g = c.getContext('2d'); g.fillStyle = '#fbfaf6'; g.fillRect(0, 0, 360, 520); g.fillStyle = '#222'; g.font = 'bold 26px monospace'; g.textAlign = 'center'; g.fillText(vendor.toUpperCase(), 180, 50); g.font = '15px monospace'; g.fillText('Calgary AB', 180, 76); g.fillText(date, 180, 98); g.textAlign = 'left'; let y = 150; for (const [a, b] of lines) { g.fillText(a, 30, y); g.textAlign = 'right'; g.fillText(b, 330, y); g.textAlign = 'left'; y += 26 } g.fillText('GST 5%', 30, y + 20); g.textAlign = 'right'; g.fillText(gst.toFixed(2), 330, y + 20); g.font = 'bold 20px monospace'; g.textAlign = 'left'; g.fillText('TOTAL', 30, y + 60); g.textAlign = 'right'; g.fillText('$' + total.toFixed(2), 330, y + 60); g.font = '13px monospace'; g.textAlign = 'center'; g.fillText('GST# 100000001 RT0001', 180, 480); const b = await new Promise(r => c.toBlob(r, 'image/jpeg', .85)); return as.upload(b) };
 for (const t of fuel) { const tot = -t.amt, gst = r2(tot / 21); const up = await mk('Shell', t.date, tot, gst, [['Regular unleaded', (tot - gst).toFixed(2)]]); const rid = id('rc'); await put('receipts', rid, { name: 'IMG_' + rid + '.jpg', size: 40000, uploaded: t.date + 'T18:00:00Z', ctype: 'image/jpeg', assetId: up.id, url: up.url, status: 'matched', txnId: t.id, vendor: 'Shell', date: t.date, total: tot, gst, taxType: 'GST', currency: 'CAD', gstNo: '100000001 RT0001', items: 'Fuel', cat: 'vehicle' }); t.rcpts = [rid] }
 { const up = await mk('Home Depot', day(-3), 212.66, 10.13, [['Ladder stabilizer', '129.00'], ['Flashlights x2', '73.53']]); await put('receipts', 'rcHD', { name: 'IMG_2231.jpg', size: 52000, uploaded: day(0) + 'T09:00:00Z', ctype: 'image/jpeg', assetId: up.id, url: up.url, status: 'read', txnId: null, vendor: 'Home Depot', date: day(-3), total: 212.66, gst: 10.13, taxType: 'GST', currency: 'CAD', items: 'Ladder stabilizer, flashlights', cat: 'supplies' }) }
 // reconciliations up to the end of two months ago
 const recEnd = ds(new Date(T.getFullYear(), T.getMonth() - 1, 0));
 for (const a of ['chq', 'visa']) { const rid = id('rec'); let bal = a === 'chq' ? 18500 : -640, n = 0; for (const t of tx) if (t.acct === a && t.date <= recEnd) { t.rec = rid; bal += t.amt; n++ } await put('recon', rid, { acct: a, end: recEnd, bal: r2(a === 'visa' ? -bal : bal), n, done: true, at: recEnd + 'T20:00:00Z' }) }
 for (let q = new Date(start.getFullYear() - 1, 2, 31); ds(q) < day(-35); q = new Date(q.getFullYear(), q.getMonth() + 4, 0)) await put('filings', 'gst-' + ds(q), { done: true, date: ds(q), amt: 0 });
 const py = (T.getFullYear() - 1) + '-12-31'; for (const k of ['ctax-', 't2-']) await put('filings', k + py, { done: true, date: day(-20), amt: 0 }); await put('filings', 'slips-' + (T.getFullYear() - 1), { done: true, date: day(-20), amt: 0 });
 await put('plans', 'p1', { name: 'Owner salary', amt: -3500, date: day(9), every: 'month' });
 await put('plans', 'p2', { name: 'New thermal camera', amt: -2400, date: day(35), every: 'once' });
 for (const t of tx) { const { id: i, ...rest } = t; await put('txns', i, rest) }
 return tx.length;
}
"""


def main():
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(WWW))
    handler.log_message = lambda *a: None
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{srv.server_port}/index.html"
    errors = []
    with sync_playwright() as p:
        b = p.chromium.launch()

        def page(w, h, dark=False, scale=1.5):
            ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=scale, color_scheme="dark" if dark else "light", accept_downloads=True)
            pg = ctx.new_page()
            pg.on("pageerror", lambda e: errors.append(str(e)))
            return ctx, pg

        ctx, pg = page(1280, 820)
        pg.goto(base); pg.wait_for_function("window.claude")
        n = pg.evaluate(SEED); print("sample transactions:", n)
        state = ctx.storage_state()

        def shot(name, hash_, before=None, full=False, wait=900):
            pg.keyboard.press("Escape")
            pg.goto(base + "#" + hash_); pg.wait_for_timeout(wait)
            if before: before(pg)
            pg.evaluate("f => document.getElementById('fab').style.visibility = f ? 'hidden' : ''", full)
            pg.wait_for_timeout(350)
            pg.screenshot(path=str(OUT / f"{name}.png"), full_page=full)
            print("shot:", name)

        shot("home", "home")
        shot("dashboard", "dash", full=True, wait=1500)
        shot("dashboard-top", "dash", wait=1500)
        shot("transactions", "txns")
        shot("transaction-edit", "txns", lambda q: q.click("#txList .row >> nth=6"))
        shot("receipts", "receipts", lambda q: q.click("#rcTabs [data-t=all]"))
        shot("sales", "sales")
        shot("invoice", "sales", lambda q: q.click("#saBody .row >> nth=1"))
        shot("aging", "sales", lambda q: q.click("#saTabs [data-t=aging]"))
        shot("purchases", "purchases", lambda q: q.click("#puTabs [data-t=pay]"))
        def rec(q):
            q.fill("#reD", q.evaluate("new Date().toISOString().slice(0,10)")); q.fill("#reB", "12345.67"); q.click("#reStart")
        shot("reconcile", "reconcile", rec)
        shot("plan", "plan", wait=1200)
        shot("check", "check")
        shot("reports", "reports", full=True, wait=1200)
        def imp(q):
            q.set_input_files("#imFile", files=[{"name": "rbc-chequing.csv", "mimeType": "text/csv", "buffer": (
                "Account Type,Account Number,Transaction Date,Cheque Number,Description 1,Description 2,CAD$\n"
                "Chequing,00000-1234567,12/01/2026,,MOBILE DEPOSIT,BOWNESS REALTY,945.00\n"
                "Chequing,00000-1234567,12/02/2026,,TELUS MOBILITY,PAD,-112.40\n"
                "Chequing,00000-1234567,12/03/2026,,E-TRANSFER,JORDAN LEE,-1200.00\n").encode()}])
        shot("import", "import", imp)
        shot("setup", "setup", lambda q: q.locator("#lcKey").scroll_into_view_if_needed())
        shot("assistant", "ask")
        shot("history", "history", wait=1200)
        ctx.close()

        for name, hash_, dark, click in [("mobile-home", "home", False, None), ("mobile-transactions", "txns", False, None),
                                         ("mobile-menu", "home", False, "#kbB"), ("mobile-dark", "dash", True, None)]:
            c2 = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, color_scheme="dark" if dark else "light", storage_state=state, is_mobile=True, has_touch=True)
            q = c2.new_page(); q.on("pageerror", lambda e: errors.append(str(e)))
            # IndexedDB is not part of storage_state, so seed this context too
            q.goto(base); q.wait_for_function("window.claude"); q.evaluate(SEED)
            q.goto(base + "#" + hash_); q.wait_for_timeout(1200)
            if click: q.click(click); q.wait_for_timeout(300)
            q.screenshot(path=str(OUT / f"{name}.png")); print("shot:", name); c2.close()
        b.close()
    srv.shutdown()
    if errors:
        print("page errors:", *errors, sep="\n  "); sys.exit(1)


if __name__ == "__main__":
    main()
