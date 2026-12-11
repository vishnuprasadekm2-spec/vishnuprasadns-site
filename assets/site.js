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
