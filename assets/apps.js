/* Private downloads: files in /apps/data/ are encrypted (AES-256-CBC, key from PBKDF2-SHA256).
   The password never leaves this page; it is used here to decrypt what was fetched. */
(function () {
  var form = document.getElementById('unlock');
  if (!form || !window.crypto || !crypto.subtle) return;
  var ITER = 600000, DATA = '/apps/data/';
  var pw = '', msg = document.getElementById('unlock-msg'), list = document.getElementById('app-list'), btn = form.querySelector('button');

  function say(t, bad) { msg.textContent = t; msg.hidden = !t; msg.className = bad ? 'form-err' : 'note'; }

  async function decrypt(buf, password) {
    var u = new Uint8Array(buf);
    if (u.length < 32 || String.fromCharCode.apply(null, u.subarray(0, 8)) !== 'Salted__') throw new Error('format');
    var km = await crypto.subtle.importKey('raw', new TextEncoder().encode(password), 'PBKDF2', false, ['deriveBits']);
    var bits = new Uint8Array(await crypto.subtle.deriveBits({ name: 'PBKDF2', salt: u.subarray(8, 16), iterations: ITER, hash: 'SHA-256' }, km, 384));
    var key = await crypto.subtle.importKey('raw', bits.subarray(0, 32), 'AES-CBC', false, ['decrypt']);
    return crypto.subtle.decrypt({ name: 'AES-CBC', iv: bits.subarray(32, 48) }, key, u.subarray(16));
  }
  async function sha256(buf) {
    return Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', buf))).map(function (b) { return b.toString(16).padStart(2, '0'); }).join('');
  }
  async function get(name) {
    var r = await fetch(DATA + name, { cache: 'no-store' });
    if (!r.ok) throw new Error(r.status === 404 ? 'missing' : 'network');
    return r.arrayBuffer();
  }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text) e.textContent = text; return e; }
  function mb(n) { return (n / 1048576).toFixed(n < 10485760 ? 1 : 0) + ' MB'; }

  function show(apps) {
    list.textContent = '';
    apps.forEach(function (a) {
      var li = el('li', 'app');
      var head = el('div', 'app-head');
      head.appendChild(el('b', '', a.name));
      head.appendChild(el('span', 'lbl', a.platform + (a.version ? ' · ' + a.version : '') + (a.size ? ' · ' + mb(a.size) : '')));
      li.appendChild(head);
      if (a.note) li.appendChild(el('p', 'note', a.note));
      if (a.bin) {
        var b = el('button', 'btn btn-solid', 'Download for ' + a.platform);
        b.type = 'button';
        var status = el('p', 'note'); status.hidden = true; status.setAttribute('role', 'status');
        b.addEventListener('click', async function () {
          b.disabled = true; status.hidden = false; status.className = 'note'; status.textContent = 'Downloading and unlocking…';
          try {
            var plain = await decrypt(await get(a.bin), pw);
            if (await sha256(plain) !== a.sha256) throw new Error('check');
            var url = URL.createObjectURL(new Blob([plain], { type: a.type || 'application/octet-stream' }));
            var link = el('a'); link.href = url; link.download = a.download_as || 'app'; document.body.appendChild(link); link.click(); link.remove();
            setTimeout(function () { URL.revokeObjectURL(url); }, 60000);
            status.textContent = 'Saved as ' + (a.download_as || 'app') + '. Open it from your downloads to install.';
          } catch (e) {
            status.className = 'form-err';
            status.textContent = e.message === 'network' ? 'The download failed. Check your connection and try again.' : 'This file could not be unlocked. Ask Vishnu for a fresh link.';
          }
          b.disabled = false;
        });
        li.appendChild(b); li.appendChild(status);
      } else if (a.link) {
        var l = el('a', 'btn btn-solid', 'Open for ' + a.platform); l.href = a.link; l.target = '_blank'; l.rel = 'noopener'; li.appendChild(l);
      }
      list.appendChild(li);
    });
    document.getElementById('gate').hidden = true;
    document.getElementById('unlocked').hidden = false;
    document.getElementById('unlocked').querySelector('h2').focus();
  }

  form.addEventListener('submit', async function (ev) {
    ev.preventDefault();
    var input = form.querySelector('input'), value = input.value;
    input.classList.remove('bad');
    if (!value) { input.classList.add('bad'); say('Enter the password you were given.', true); return; }
    btn.disabled = true; say('Checking…');
    try {
      var data = JSON.parse(new TextDecoder('utf-8', { fatal: true }).decode(await decrypt(await get('index.bin'), value)));
      if (data.v !== 1 || !Array.isArray(data.apps)) throw new Error('bad');
      var want = location.hash.slice(1), mine = data.apps.filter(function (x) { return x.slug === want; });
      pw = value; input.value = ''; say(''); show(mine.length ? mine : data.apps);
    } catch (e) {
      if (e.message === 'missing') say('Nothing is available to download right now.', true);
      else if (e.message === 'network') say('Could not reach the site. Check your connection and try again.', true);
      else { input.classList.add('bad'); say('That password is not right. Check it and try again.', true); }
    }
    btn.disabled = false;
  });

  document.getElementById('lock-again').addEventListener('click', function () {
    pw = ''; list.textContent = '';
    document.getElementById('unlocked').hidden = true; document.getElementById('gate').hidden = false;
    form.querySelector('input').focus();
  });
})();
