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
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var lines = [f.dataset.wa, ''];
      new FormData(f).forEach(function (v, k) { if (String(v).trim()) lines.push(k + ': ' + String(v).trim()); });
      window.open('https://wa.me/918075706171?text=' + encodeURIComponent(lines.join('\n')), '_blank', 'noopener');
      var ok = f.querySelector('.form-ok');
      if (ok) ok.hidden = false;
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
