(function () {
  var root = document.documentElement;
  var btn = document.getElementById('theme-btn');
  if (btn) {
    var label = function () {
      var dark = root.dataset.theme === 'dark';
      btn.setAttribute('aria-pressed', dark ? 'true' : 'false');
      btn.title = dark ? 'Switch to light' : 'Switch to dark';
    };
    label();
    btn.addEventListener('click', function () {
      root.dataset.theme = root.dataset.theme === 'dark' ? 'light' : 'dark';
      try { localStorage.setItem('vns-t', root.dataset.theme); } catch (e) {}
      label();
    });
  }
  // Forms hand off to WhatsApp: nothing is sent until the visitor presses send there.
  document.querySelectorAll('form[data-wa]').forEach(function (f) {
    f.noValidate = true; // we show our own message, so a missed field is never a silent failure
    var err = f.querySelector('.form-err'), ok = f.querySelector('.form-ok'), link = f.querySelector('.wa-link');
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var bad = [];
      f.querySelectorAll('[required]').forEach(function (el) {
        var miss = !String(el.value).trim();
        el.classList.toggle('bad', miss);
        el.setAttribute('aria-invalid', miss ? 'true' : 'false');
        if (miss) bad.push(el);
      });
      if (err) err.hidden = !bad.length;
      if (bad.length) { if (ok) ok.hidden = true; bad[0].focus(); return; }
      var lines = [f.dataset.wa, ''];
      new FormData(f).forEach(function (v, k) { if (String(v).trim()) lines.push(k + ': ' + String(v).trim()); });
      var url = 'https://wa.me/918075706171?text=' + encodeURIComponent(lines.join('\n'));
      if (link) link.href = url;
      if (ok) ok.hidden = false;
      var w = window.open(url, '_blank');
      if (w) { w.opener = null; } else { window.location.href = url; } // pop-up blocked: open in this tab
    });
  });
  // A chosen path pre-fills the "I am" field and draws the eye to the form.
  var who = document.getElementById('i-who'), card = document.querySelector('.form-card');
  if (who && card) {
    var pick = function (match) {
      Array.prototype.forEach.call(who.options, function (o, n) { if (match(o)) who.selectedIndex = n; });
      card.classList.remove('flash'); void card.offsetWidth; card.classList.add('flash');
    };
    var what = document.getElementById('i-what');
    var pickWhat = function (slug) {
      if (what) Array.prototype.forEach.call(what.options, function (o, n) { if (o.dataset.in === slug) what.selectedIndex = n; });
    };
    var go = function () {
      card.scrollIntoView({ behavior: 'smooth', block: 'start' });
      var first = document.getElementById('i-name');
      if (first) first.focus({ preventScroll: true });
    };
    var q = new URLSearchParams(location.search);
    if (q.get('in')) pickWhat(q.get('in'));
    if (q.get('as')) pick(function (o) { return o.dataset.as === q.get('as'); });
    document.querySelectorAll('a.way[data-pick]').forEach(function (a) {
      a.addEventListener('click', function (e) {
        e.preventDefault();
        pick(function (o) { return o.text === a.dataset.pick; });
        go();
      });
    });
    document.querySelectorAll('a.row[data-in]').forEach(function (a) {
      a.addEventListener('click', function (e) {
        e.preventDefault();
        pickWhat(a.dataset.in);
        pick(function (o) { return o.dataset.as === 'investor'; });
        go();
      });
    });
  }
  var nav = document.querySelector('.nav');
  if (nav) {
    var onScroll = function () { nav.classList.toggle('scrolled', window.scrollY > 8); };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }
  if (!('IntersectionObserver' in window)) {
    document.querySelectorAll('.rv').forEach(function (el) { el.classList.add('on'); });
    return;
  }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (x) {
      if (x.isIntersecting) { x.target.classList.add('on'); io.unobserve(x.target); }
    });
  }, { threshold: 0.06, rootMargin: '0px 0px -40px 0px' });
  document.querySelectorAll('.rv').forEach(function (el) { io.observe(el); });
})();
