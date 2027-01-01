// Client login. One screen for clients (approvals, monthly work, invoices) and the same screen
// with extra controls for the admin. All data goes through `api`, which is either Supabase
// or an in-memory demo (address ends in #demo) so the screens can be tried without an account.
(function () {
  'use strict';
  var root = document.getElementById('portal');
  if (!root) return;
  var cfg = window.PORTAL || {};
  var READY = !!(cfg.url && cfg.key && window.supabase);
  var DEMO = location.hash === '#demo' || !READY;
  var BUCKET = 'client-files';

  // ── tiny DOM helper: h('div.cls', {attrs}, children...) — text is always set as text ──
  function h(sel, attrs) {
    var parts = sel.split('.'), el = document.createElement(parts[0] || 'div');
    if (parts.length > 1) el.className = parts.slice(1).join(' ');
    var kids = Array.prototype.slice.call(arguments, 2);
    if (attrs && (typeof attrs !== 'object' || attrs.nodeType || Array.isArray(attrs))) { kids.unshift(attrs); attrs = null; }
    for (var k in attrs || {}) {
      if (k.slice(0, 2) === 'on') el.addEventListener(k.slice(2), attrs[k]);
      else if (attrs[k] === true) el.setAttribute(k, '');
      else if (attrs[k] !== false && attrs[k] != null) el.setAttribute(k, attrs[k]);
    }
    (function add(list) {
      list.forEach(function (c) {
        if (c == null || c === false) return;
        if (Array.isArray(c)) return add(c);
        el.appendChild(c.nodeType ? c : document.createTextNode(String(c)));
      });
    })(kids);
    return el;
  }
  function show() { root.replaceChildren.apply(root, Array.prototype.slice.call(arguments).filter(Boolean)); root.dataset.state = 'ready'; }
  var MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  function monthName(d) { var p = String(d).split('-'); return MONTHS[+p[1] - 1] + ' ' + p[0]; }
  function day(d) { if (!d) return ''; var p = String(d).slice(0, 10).split('-'); return +p[2] + ' ' + MONTHS[+p[1] - 1].slice(0, 3) + ' ' + p[0]; }
  function money(n, cur) {
    try { return new Intl.NumberFormat(cur === 'INR' ? 'en-IN' : 'en', { style: 'currency', currency: cur || 'INR', maximumFractionDigits: 2 }).format(n); }
    catch (e) { return (cur || '') + ' ' + n; }
  }
  function thisMonth() { var d = new Date(); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-01'; }
  function safeLink(u) { return /^https:\/\//i.test(u || '') ? u : null; }
  var STATUS = { pending: ['Needs approval', 'wait'], approved: ['Approved', 'ok'], changes: ['Being revised', 'chg'], published: ['Published', 'ok'],
    planned: ['Planned', ''], in_progress: ['In progress', 'wait'], done: ['Done', 'ok'], due: ['Due', 'wait'], paid: ['Paid', 'ok'] };
  function pill(s) { var x = STATUS[s] || [s, '']; return h('span.pill' + (x[1] ? '.' + x[1] : ''), x[0]); }

  // ── data layer: Supabase ──
  function supabaseApi() {
    var sb = window.supabase.createClient(cfg.url, cfg.key);
    function ok(r) { if (r.error) throw new Error(r.error.message); return r.data; }
    function up(clientId, folder, file) {
      var path = clientId + '/' + folder + '/' + crypto.randomUUID() + '-' + file.name.replace(/[^A-Za-z0-9._-]/g, '_');
      return sb.storage.from(BUCKET).upload(path, file).then(ok).then(function () { return path; });
    }
    return {
      recovering: /type=(recovery|invite)/.test(location.hash),
      me: function () {
        return sb.auth.getSession().then(function (r) {
          var s = ok(r).session; if (!s) return null;
          return sb.from('profiles').select('*').eq('id', s.user.id).maybeSingle().then(ok);
        });
      },
      signIn: function (email, pw) { return sb.auth.signInWithPassword({ email: email, password: pw }).then(ok); },
      signOut: function () { return sb.auth.signOut(); },
      reset: function (email) { return sb.auth.resetPasswordForEmail(email, { redirectTo: location.origin + '/client/' }).then(ok); },
      setPassword: function (pw) { return sb.auth.updateUser({ password: pw }).then(ok); },
      clients: function () { return sb.from('clients').select('*').order('name').then(ok); },
      load: function (cid) {
        return Promise.all([
          sb.from('items').select('*, comments(*)').eq('client_id', cid).order('created_at', { ascending: false }).then(ok),
          sb.from('work').select('*').eq('client_id', cid).order('month', { ascending: false }).order('created_at').then(ok),
          sb.from('invoices').select('*').eq('client_id', cid).order('month', { ascending: false }).then(ok)
        ]).then(function (r) { return { items: r[0], work: r[1], invoices: r[2] }; });
      },
      fileUrl: function (path) { return sb.storage.from(BUCKET).createSignedUrl(path, 3600).then(ok).then(function (d) { return d.signedUrl; }); },
      decide: function (id, decision, note) { return sb.rpc('decide_item', { p_item: id, p_decision: decision, p_note: note || null }).then(ok); },
      // admin only (the database refuses these for anyone else)
      addClient: function (name) { return sb.from('clients').insert({ name: name }).select().single().then(ok); },
      leads: function () { return sb.from('leads').select('*').order('created_at', { ascending: false }).limit(200).then(ok); },
      users: function () { return sb.from('profiles').select('*').order('email').then(ok); },
      assign: function (uid, cid) { return sb.from('profiles').update({ client_id: cid || null }).eq('id', uid).then(ok); },
      addItem: function (cid, f, file) {
        return (file ? up(cid, 'creatives', file) : Promise.resolve(null)).then(function (p) {
          return sb.from('items').insert({ client_id: cid, title: f.title, channel: f.channel || null, caption: f.caption || null, due_date: f.due_date || null, file_path: p }).then(ok);
        });
      },
      newVersion: function (it, file, note) {
        return up(it.client_id, 'creatives', file).then(function (p) {
          return sb.from('items').update({ file_path: p, version: it.version + 1, status: 'pending', decided_at: null }).eq('id', it.id).then(ok);
        }).then(function () { return note ? sb.from('comments').insert({ item_id: it.id, from_admin: true, body: note }).then(ok) : null; });
      },
      setItem: function (id, status) { return sb.from('items').update({ status: status }).eq('id', id).then(ok); },
      delItem: function (id) { return sb.from('items').delete().eq('id', id).then(ok); },
      addWork: function (cid, f) { return sb.from('work').insert({ client_id: cid, month: f.month + '-01', title: f.title, detail: f.detail || null, status: f.status }).then(ok); },
      setWork: function (id, status) { return sb.from('work').update({ status: status }).eq('id', id).then(ok); },
      addInvoice: function (cid, f, file) {
        return (file ? up(cid, 'invoices', file) : Promise.resolve(null)).then(function (p) {
          return sb.from('invoices').insert({ client_id: cid, number: f.number || null, month: f.month + '-01', description: f.description || null, amount: f.amount,
            currency: f.currency, due_date: f.due_date || null, pay_link: safeLink(f.pay_link), file_path: p }).then(ok);
        });
      },
      setInvoice: function (id, status) { return sb.from('invoices').update({ status: status, paid_on: status === 'paid' ? new Date().toISOString().slice(0, 10) : null }).eq('id', id).then(ok); }
    };
  }

  // ── data layer: demo, in memory, invented sample data ──
  function demoApi() {
    var m = thisMonth(), n = 0, id = function () { return 'd' + (++n); };
    var db = {
      items: [
        { id: id(), title: 'Launch offer, square post', channel: 'Instagram', caption: 'Opening week: 20% off every first order.', due_date: m.slice(0, 8) + '12', status: 'pending', version: 2, created_at: m,
          comments: [{ from_admin: false, body: 'Please make the offer text larger and use our darker green.', created_at: m }, { from_admin: true, body: 'Done. Offer text is larger and the green now matches your logo.', created_at: m }] },
        { id: id(), title: 'Customer story, 20-second video', channel: 'Meta Ads', caption: '', due_date: m.slice(0, 8) + '15', status: 'pending', version: 1, created_at: m, comments: [] },
        { id: id(), title: 'Festival banner', channel: 'Facebook', status: 'changes', version: 1, created_at: m, comments: [{ from_admin: false, body: 'The date is wrong, it should be the 18th.', created_at: m }] },
        { id: id(), title: 'Search ad copy, set A', channel: 'Google Ads', status: 'approved', version: 1, created_at: m, comments: [] },
        { id: id(), title: 'Behind the scenes reel', channel: 'Instagram', status: 'published', version: 1, created_at: m, comments: [] }
      ],
      work: [
        { id: id(), month: m, title: 'Rebuilt campaign structure', detail: 'New audiences and returning visitors now run in separate campaigns.', status: 'done' },
        { id: id(), month: m, title: 'Conversion tracking check', detail: 'Lead events compared against the customer system.', status: 'in_progress' },
        { id: id(), month: m, title: 'Monthly review call', detail: '', status: 'planned' }
      ],
      invoices: [
        { id: id(), number: 'DEMO-002', month: m, description: 'Monthly management fee', amount: 100000, currency: 'INR', status: 'due', due_date: m.slice(0, 8) + '10' },
        { id: id(), number: 'DEMO-001', month: m, description: 'Audit and setup', amount: 50000, currency: 'INR', status: 'paid', paid_on: m.slice(0, 8) + '03' }
      ]
    };
    var wait = function (v) { return new Promise(function (r) { setTimeout(function () { r(v); }, 120); }); };
    var find = function (list, i) { return list.filter(function (x) { return x.id === i; })[0]; };
    return {
      demo: true,
      me: function () { return wait({ role: 'client', client_id: 'demo', email: 'you@sample.co' }); },
      signOut: function () { location.href = READY ? '/client/' : '/'; return wait(); },
      clients: function () { return wait([{ id: 'demo', name: 'Sample Company' }]); },
      load: function () { return wait(db); },
      fileUrl: function () { return wait(null); },
      decide: function (i, decision, note) {
        var it = find(db.items, i); it.status = decision;
        if (note) it.comments.push({ from_admin: false, body: note, created_at: m });
        return wait();
      }
    };
  }

  var api, me, clients = [], cid = null, tab = 'approvals';

  // ── screens ──
  function notice(title, text) { return h('div.portal-auth', h('p.lbl', 'Client login'), h('h1.d', title), h('p.lede', text)); }

  function field(label, input) { return h('div.fg', h('label', { for: input.id }, label), input); }
  function input(id, type, extra) { return h('input', Object.assign({ id: id, type: type || 'text' }, extra || {})); }
  function busy(btn, on) { btn.disabled = on; }
  function formMsg() { return h('p.err', { role: 'alert', hidden: true }); }
  function fail(msgEl, e) { msgEl.textContent = e && e.message ? e.message : 'Something went wrong. Please try again.'; msgEl.className = 'err'; msgEl.hidden = false; }

  function loginScreen(info) {
    var email = input('p-email', 'email', { autocomplete: 'username', required: true });
    var pw = input('p-pw', 'password', { autocomplete: 'current-password', required: true });
    var msg = formMsg(), btn = h('button.btn.btn-solid', { type: 'submit' }, 'Sign in →');
    if (info) { msg.textContent = info; msg.className = 'ok-msg'; msg.hidden = false; }
    var form = h('form.form', { novalidate: true, onsubmit: function (e) {
      e.preventDefault();
      if (!email.value.trim() || !pw.value) return fail(msg, { message: 'Enter your email and password.' });
      busy(btn, true);
      api.signIn(email.value.trim(), pw.value).then(start).catch(function () { busy(btn, false); fail(msg, { message: 'That email and password do not match. Check them and try again.' }); });
    } }, field('Email', email), field('Password', pw), msg, btn,
      h('button.tlink.plain', { type: 'button', onclick: function () {
        if (!email.value.trim()) return fail(msg, { message: 'Type your email above first, then press this again.' });
        api.reset(email.value.trim()).then(function () { msg.textContent = 'If that address has a login, a link to set a new password is on its way.'; msg.className = 'ok-msg'; msg.hidden = false; }).catch(function (e) { fail(msg, e); });
      } }, 'Forgot your password?'));
    show(h('div.portal-auth', h('p.lbl', 'Client login'), h('h1.d', 'Welcome ', h('em', 'back.')),
      h('p.lede', 'Sign in to see your approvals, monthly work and invoices.'),
      h('div.form-card', form),
      h('p.note', 'Logins are created for clients only. ', h('a', { href: '/client/#demo', onclick: function () { setTimeout(function () { location.reload(); }); } }, 'See a demo with sample data'), ' or ', h('a', { href: '/#start' }, 'ask about working together'), '.')));
  }

  function passwordScreen() {
    var a = input('p-new', 'password', { autocomplete: 'new-password', minlength: 10 }), b = input('p-new2', 'password', { autocomplete: 'new-password' });
    var msg = formMsg(), btn = h('button.btn.btn-solid', { type: 'submit' }, 'Save password →');
    show(h('div.portal-auth', h('p.lbl', 'Client login'), h('h1.d', 'Choose your ', h('em', 'password.')),
      h('div.form-card', h('form.form', { novalidate: true, onsubmit: function (e) {
        e.preventDefault();
        if (a.value.length < 10) return fail(msg, { message: 'Use at least 10 characters.' });
        if (a.value !== b.value) return fail(msg, { message: 'The two passwords do not match.' });
        busy(btn, true);
        api.setPassword(a.value).then(function () { history.replaceState(null, '', '/client/'); api.recovering = false; start(); }).catch(function (e2) { busy(btn, false); fail(msg, e2); });
      } }, field('New password (10 or more characters)', a), field('Type it again', b), msg, btn))));
  }

  function start() {
    root.dataset.state = 'loading';
    return api.me().then(function (p) {
      if (!p) return loginScreen();
      if (api.recovering) return passwordScreen();
      me = p;
      if (me.role === 'admin') return api.clients().then(function (c) { clients = c; cid = cid || (c[0] && c[0].id); render(); });
      if (!me.client_id) return show(notice('Almost there.', 'Your login works, but it has not been linked to your company yet. I will link it shortly. If this stays for more than a day, message me on WhatsApp.'), signOutBtn());
      cid = me.client_id;
      return api.clients().then(function (c) { clients = c; render(); });
    }).catch(function (e) { show(notice('The client login could not load.', (e && e.message) || 'Please try again in a minute.')); });
  }

  function signOutBtn() { return h('button.tlink.plain', { type: 'button', onclick: function () { api.signOut().then(function () { me = null; cid = null; if (!api.demo) loginScreen(); }); } }, api.demo ? 'Leave the demo' : 'Sign out'); }

  function render() {
    var admin = me.role === 'admin';
    var current = clients.filter(function (c) { return c.id === cid; })[0];
    var head = h('div.portal-head',
      h('div', h('p.lbl', api.demo ? 'Demo · sample data' : admin ? 'Admin' : 'Client login'), h('h1.d', current ? current.name : 'No clients yet')),
      h('div.portal-tools',
        admin && clients.length ? h('select', { 'aria-label': 'Client', onchange: function (e) { cid = e.target.value; render(); } },
          clients.map(function (c) { return h('option', { value: c.id, selected: c.id === cid }, c.name); })) : null,
        signOutBtn()));
    var body = h('div.portal-body', h('p.lbl', 'Loading…'));
    var names = [['approvals', 'Approvals'], ['work', 'Monthly work'], ['invoices', 'Invoices']].concat(admin ? [['people', 'Clients and logins'], ['leads', 'Enquiries']] : []);
    var tabs = h('div.tabs', { role: 'tablist' }, names.map(function (t) {
      return h('button', { type: 'button', role: 'tab', 'aria-selected': String(tab === t[0]), onclick: function () { tab = t[0]; render(); } }, t[1]);
    }));
    show(api.demo ? h('p.demo-note', (READY ? '' : 'Client sign-in opens here shortly. Until then: ') + 'This is a demo with invented data. Approve or ask for a change to see how it works. Nothing is saved.') : null, head, tabs, body);
    if (tab === 'people') return peopleTab(body);
    if (tab === 'leads') return leadsTab(body);
    if (!cid) return body.replaceChildren(h('p.lede', 'Add your first client under “Clients and logins”.'));
    api.load(cid).then(function (d) {
      var el = tab === 'approvals' ? approvals(d.items, admin) : tab === 'work' ? work(d.work, admin) : invoices(d.invoices, admin);
      body.replaceChildren(el);
    }).catch(function (e) { body.replaceChildren(h('p.err', e.message)); });
  }
  function redo(p, msg) { return p.then(render).catch(function (e) { if (msg) fail(msg, e); else alert(e.message); }); }

  function preview(it) {
    var box = h('div.item-media');
    if (!it.file_path) { box.appendChild(h('div.ph', it.channel || 'Creative')); return box; }
    api.fileUrl(it.file_path).then(function (u) {
      if (!u) return;
      var ext = it.file_path.split('.').pop().toLowerCase();
      if (/^(png|jpe?g|gif|webp|avif)$/.test(ext)) box.appendChild(h('a', { href: u, target: '_blank', rel: 'noopener' }, h('img', { src: u, alt: it.title, loading: 'lazy' })));
      else if (/^(mp4|mov|webm|m4v)$/.test(ext)) box.appendChild(h('video', { src: u, controls: true, playsinline: true, preload: 'metadata' }));
      else box.appendChild(h('a.btn.btn-line.btn-sm', { href: u, target: '_blank', rel: 'noopener' }, 'Open the file'));
    }).catch(function () { box.appendChild(h('div.ph', 'File could not load')); });
    return box;
  }

  function itemCard(it, admin) {
    var msg = formMsg(), actions = h('div.item-actions');
    if (it.status === 'pending' && !admin) {
      var note = h('textarea', { id: 'n-' + it.id, placeholder: 'What should be different?', hidden: true, 'aria-label': 'What should be different?' });
      var send = h('button.btn.btn-solid.btn-sm', { type: 'button', hidden: true, onclick: function () {
        if (!note.value.trim()) return fail(msg, { message: 'Write what you want changed, then send.' });
        redo(api.decide(it.id, 'changes', note.value.trim()), msg);
      } }, 'Send change request');
      actions.append(
        h('button.btn.btn-solid.btn-sm', { type: 'button', onclick: function () { redo(api.decide(it.id, 'approved'), msg); } }, 'Approve'),
        h('button.btn.btn-line.btn-sm', { type: 'button', onclick: function () { note.hidden = send.hidden = false; note.focus(); } }, 'Request a change'), note, send);
    }
    if (admin) {
      var file = h('input', { type: 'file', 'aria-label': 'New version file' }), reply = h('input', { type: 'text', placeholder: 'Note to the client (optional)', 'aria-label': 'Note to the client' });
      if (it.status === 'changes' || it.status === 'pending') actions.append(file, reply, h('button.btn.btn-solid.btn-sm', { type: 'button', onclick: function () {
        if (!file.files[0]) return fail(msg, { message: 'Choose the revised file first.' });
        redo(api.newVersion(it, file.files[0], reply.value.trim()), msg);
      } }, 'Upload new version'));
      if (it.status === 'approved') actions.append(h('button.btn.btn-solid.btn-sm', { type: 'button', onclick: function () { redo(api.setItem(it.id, 'published'), msg); } }, 'Mark as published'));
      actions.append(h('button.tlink.plain', { type: 'button', onclick: function () { if (confirm('Delete “' + it.title + '”? This cannot be undone.')) redo(api.delItem(it.id), msg); } }, 'Delete'));
    }
    var notes = (it.comments || []).slice().sort(function (a, b) { return a.created_at < b.created_at ? -1 : 1; });
    return h('article.item',
      preview(it),
      h('div.item-main',
        h('div.item-top', h('h3', it.title), pill(it.status)),
        h('p.note', [it.channel, 'Version ' + it.version, it.due_date ? 'Goes out ' + day(it.due_date) : null].filter(Boolean).join(' · ')),
        it.caption ? h('p.caption', it.caption) : null,
        notes.length ? h('ul.thread', notes.map(function (c) { return h('li', h('b', c.from_admin ? 'Vishnu: ' : 'You: '), c.body); })) : null,
        actions, msg));
  }

  function approvals(items, admin) {
    var groups = [['pending', 'Waiting for you'], ['changes', 'Being revised'], ['approved', 'Approved, going out'], ['published', 'Published']];
    if (admin) groups[0][1] = 'Waiting for the client';
    var out = h('div.stack');
    if (admin) out.appendChild(adminForm('Send a creative for approval', [
      ['title', 'Title', 'text', true], ['channel', 'Where it will run', 'text'], ['caption', 'Caption or ad copy', 'textarea'], ['due_date', 'Goes out on', 'date'], ['file', 'File (image, video or PDF)', 'file']
    ], function (f, file) { return api.addItem(cid, f, file); }));
    if (!items.length) out.appendChild(h('p.lede', admin ? 'Nothing sent yet.' : 'Nothing is waiting for you. New creatives will appear here.'));
    groups.forEach(function (g) {
      var list = items.filter(function (i) { return i.status === g[0]; });
      if (!list.length) return;
      out.appendChild(h('section', h('h2.lbl', g[1] + ' · ' + list.length), h('div.items', list.map(function (i) { return itemCard(i, admin); }))));
    });
    return out;
  }

  function byMonth(rows, each) {
    var seen = [], out = [];
    rows.forEach(function (r) { if (seen.indexOf(r.month) < 0) seen.push(r.month); });
    seen.forEach(function (m) { out.push(h('section', h('h2.lbl', monthName(m)), each(rows.filter(function (r) { return r.month === m; })))); });
    return out;
  }

  function work(rows, admin) {
    var out = h('div.stack');
    if (admin) out.appendChild(adminForm('Add work', [['month', 'Month', 'month', true], ['title', 'What', 'text', true], ['detail', 'Detail', 'textarea'], ['status', 'Status', ['planned', 'in_progress', 'done']]],
      function (f) { return api.addWork(cid, f); }));
    if (!rows.length) out.appendChild(h('p.lede', 'No work recorded yet.'));
    out.append.apply(out, byMonth(rows, function (list) {
      return h('ul.rows', list.map(function (w) {
        return h('li', h('div', h('b', w.title), w.detail ? h('p.note', w.detail) : null),
          admin ? h('select', { 'aria-label': 'Status', onchange: function (e) { redo(api.setWork(w.id, e.target.value)); } },
            ['planned', 'in_progress', 'done'].map(function (s) { return h('option', { value: s, selected: s === w.status }, STATUS[s][0]); })) : pill(w.status));
      }));
    }));
    return out;
  }

  function invoices(rows, admin) {
    var out = h('div.stack');
    if (admin) out.appendChild(adminForm('Add an invoice', [['month', 'Month', 'month', true], ['number', 'Invoice number', 'text'], ['description', 'For', 'text'], ['amount', 'Amount', 'number', true],
      ['currency', 'Currency', ['INR', 'USD', 'AED', 'GBP', 'EUR', 'SGD', 'AUD']], ['due_date', 'Due on', 'date'], ['pay_link', 'Payment link (https://…)', 'text'], ['file', 'Invoice PDF', 'file']],
      function (f, file) { return api.addInvoice(cid, f, file); }));
    var due = rows.filter(function (r) { return r.status === 'due'; });
    if (rows.length) out.appendChild(h('p.lede', due.length ? due.length + (due.length === 1 ? ' invoice is' : ' invoices are') + ' waiting for payment.' : 'Everything is paid. Thank you.'));
    else out.appendChild(h('p.lede', 'No invoices yet.'));
    out.append.apply(out, byMonth(rows, function (list) {
      return h('ul.rows', list.map(function (v) {
        var link = h('span');
        if (v.file_path) api.fileUrl(v.file_path).then(function (u) { if (u) link.appendChild(h('a.tlink', { href: u, target: '_blank', rel: 'noopener' }, 'Open invoice')); }).catch(function () {});
        return h('li', h('div', h('b', money(v.amount, v.currency)), h('p.note', [v.number, v.description, v.status === 'paid' ? 'Paid ' + day(v.paid_on) : v.due_date ? 'Due ' + day(v.due_date) : null].filter(Boolean).join(' · '))),
          h('div.row-end', link,
            v.status === 'due' && safeLink(v.pay_link) ? h('a.btn.btn-solid.btn-sm', { href: v.pay_link, target: '_blank', rel: 'noopener' }, 'Pay now') : null,
            admin ? h('button.btn.btn-line.btn-sm', { type: 'button', onclick: function () { redo(api.setInvoice(v.id, v.status === 'paid' ? 'due' : 'paid')); } }, v.status === 'paid' ? 'Mark as due' : 'Mark as paid') : null,
            pill(v.status)));
      }));
    }));
    return out;
  }

  // admin: a folded form built from a field list: [name, label, type | [options], required]
  function adminForm(title, fields, save) {
    var msg = formMsg(), els = {};
    var rows = fields.map(function (f) {
      var id = 'a-' + title.length + '-' + f[0], el;
      if (Array.isArray(f[2])) el = h('select', { id: id }, f[2].map(function (o) { return h('option', { value: o }, STATUS[o] ? STATUS[o][0] : o); }));
      else if (f[2] === 'textarea') el = h('textarea', { id: id });
      else el = h('input', { id: id, type: f[2], step: f[2] === 'number' ? '0.01' : null, min: f[2] === 'number' ? '0' : null });
      if (f[2] === 'month') el.value = thisMonth().slice(0, 7);
      els[f[0]] = el;
      return field(f[1] + (f[3] ? ' *' : ''), el);
    });
    var btn = h('button.btn.btn-solid.btn-sm', { type: 'submit' }, 'Save');
    return h('details.admin-form', h('summary', '+ ' + title), h('form.form', { novalidate: true, onsubmit: function (e) {
      e.preventDefault();
      var vals = {}, file = null, missing = null;
      fields.forEach(function (f) {
        if (f[2] === 'file') file = els[f[0]].files[0] || null; else vals[f[0]] = els[f[0]].value.trim();
        if (f[3] && !vals[f[0]] && !missing) missing = f[1];
      });
      if (missing) return fail(msg, { message: 'Please fill in: ' + missing + '.' });
      if (vals.pay_link && !safeLink(vals.pay_link)) return fail(msg, { message: 'The payment link must start with https://' });
      busy(btn, true);
      save(vals, file).then(render).catch(function (err) { busy(btn, false); fail(msg, err); });
    } }, rows, msg, btn));
  }

  function leadsTab(body) {
    api.leads().then(function (rows) {
      body.replaceChildren(rows.length ? h('ul.rows', rows.map(function (l) {
        return h('li', h('div', h('b', [l.name, l.company].filter(Boolean).join(' · ')),
          h('p.note', [day(l.created_at), l.email, l.phone, (l.currency || '') + ' ' + (l.budget || ''), l.need, 'sent by ' + l.channel].filter(Boolean).join(' · ')),
          l.message ? h('p.caption', l.message) : null));
      })) : h('p.lede', 'No enquiries saved yet.'));
    }).catch(function (e) { body.replaceChildren(h('p.err', e.message)); });
  }

  function peopleTab(body) {
    Promise.all([api.users(), api.clients()]).then(function (r) {
      clients = r[1];
      var name = input('a-client', 'text'), msg = formMsg();
      body.replaceChildren(h('div.stack',
        h('section', h('h2.lbl', 'Clients'),
          h('ul.rows', clients.map(function (c) { return h('li', h('b', c.name)); })),
          h('form.form.inline', { onsubmit: function (e) { e.preventDefault(); if (!name.value.trim()) return fail(msg, { message: 'Type the client’s name.' }); redo(api.addClient(name.value.trim()).then(function (c) { cid = c.id; }), msg); } },
            field('New client name', name), h('button.btn.btn-solid.btn-sm', { type: 'submit' }, 'Add client'), msg)),
        h('section', h('h2.lbl', 'Logins'),
          h('p.note', 'Create a login in Supabase (Authentication → Users → Invite user). It appears here; then choose which client it belongs to.'),
          h('ul.rows', r[0].map(function (u) {
            return h('li', h('div', h('b', u.email || u.id), h('p.note', u.role === 'admin' ? 'Admin' : 'Client login')),
              u.role === 'admin' ? null : h('select', { 'aria-label': 'Client for ' + u.email, onchange: function (e) { redo(api.assign(u.id, e.target.value)); } },
                [h('option', { value: '' }, 'Not linked')].concat(clients.map(function (c) { return h('option', { value: c.id, selected: c.id === u.client_id }, c.name); }))));
          })))));
    }).catch(function (e) { body.replaceChildren(h('p.err', e.message)); });
  }

  // ── go ──
  api = DEMO ? demoApi() : supabaseApi();
  start();
})();
