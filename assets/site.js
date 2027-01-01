// Public site behaviour: theme, menu, reveal on scroll, and the audit form.
(function () {
  var root = document.documentElement;
  root.classList.remove('no-js');

  // Theme: follows the device unless the visitor chose one.
  var saved = null;
  try { saved = localStorage.getItem('theme'); } catch (e) {}
  if (saved) root.setAttribute('data-theme', saved);
  var tb = document.getElementById('theme');
  if (tb) tb.addEventListener('click', function () {
    var dark = root.getAttribute('data-theme')
      ? root.getAttribute('data-theme') === 'dark'
      : matchMedia('(prefers-color-scheme: dark)').matches;
    var next = dark ? 'light' : 'dark';
    root.setAttribute('data-theme', next);
    try { localStorage.setItem('theme', next); } catch (e) {}
  });

  var nav = document.querySelector('.nav');
  if (nav) addEventListener('scroll', function () { nav.classList.toggle('scrolled', scrollY > 8); }, { passive: true });

  var mb = document.getElementById('menu-btn'), menu = document.getElementById('menu');
  if (mb && menu) {
    var setMenu = function (open) {
      menu.hidden = !open;
      mb.setAttribute('aria-expanded', String(open));
      document.body.style.overflow = open ? 'hidden' : '';
    };
    mb.addEventListener('click', function () { setMenu(menu.hidden); });
    menu.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
    addEventListener('keydown', function (e) { if (e.key === 'Escape') setMenu(false); });
  }

  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add('on'); io.unobserve(x.target); } });
    }, { threshold: 0.06, rootMargin: '0px 0px -40px 0px' });
    document.querySelectorAll('.rv').forEach(function (el) { io.observe(el); });
  } else {
    document.querySelectorAll('.rv').forEach(function (el) { el.classList.add('on'); });
  }

  // Analytics and ad tags (Google Analytics, Meta Pixel, Google Ads): loaded only after the visitor presses Allow.
  (function () {
    var bar = document.getElementById('consent');
    if (!bar) return;
    var id = bar.dataset.ga, fb = bar.dataset.fb, aw = bar.dataset.aw, choice = null, KEY = 'vns-consent2';
    try { choice = localStorage.getItem(KEY); } catch (e) {}
    function load() {
      window.dataLayer = window.dataLayer || [];
      window.gtag = function () { dataLayer.push(arguments); };
      gtag('js', new Date()); gtag('config', id);
      if (aw) gtag('config', aw);
      var s = document.createElement('script'); s.async = true;
      s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(id);
      document.head.appendChild(s);
      if (fb) {
        // Meta Pixel base code
        !function (f, b, e, v, n, t, s) { if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); };
          if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = '2.0'; n.queue = []; t = b.createElement(e); t.async = !0; t.src = v;
          s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s); }(window, document, 'script', 'https://connect.facebook.net/en_US/fbevents.js');
        fbq('init', fb); fbq('track', 'PageView');
      }
    }
    if (choice === 'yes') return load();
    if (choice === 'no') return;
    bar.hidden = false;
    bar.addEventListener('click', function (e) {
      var c = e.target.dataset && e.target.dataset.c;
      if (!c) return;
      try { localStorage.setItem(KEY, c); } catch (err) {}
      bar.hidden = true;
      if (c === 'yes') load();
    });
  })();

  // Enquiry form: checks the fields, then opens WhatsApp or the visitor's email app with the details written in.
  var form = document.getElementById('audit-form');
  if (!form || !window.VNSForm) return;
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var err = form.querySelector('#form-err'), ok = form.querySelector('#form-ok');
    var r = VNSForm.validate(form);
    if (r.bad.length) {
      err.textContent = r.message; err.hidden = false; ok.hidden = true;
      r.bad[0].focus();
      return;
    }
    err.hidden = true;
    var v = function (id) { var el = form.querySelector(id); return el ? el.value.trim() : ''; };
    var via = e.submitter && e.submitter.dataset.via === 'email' ? 'email' : 'whatsapp';
    var lead = { name: v('#f-name'), company: v('#f-company'), website: v('#f-site'), email: v('#f-email'), phone: r.phone,
      currency: v('#f-cur'), budget: v('#f-budget'), need: v('#f-need'), message: v('#f-problem'), channel: via, page: location.pathname };
    var text = [
      'Hi Vishnu, I would like to talk about working together.',
      '',
      'Name: ' + lead.name,
      lead.company ? 'Company: ' + lead.company : null,
      lead.website ? 'Website: ' + lead.website : null,
      'Email: ' + lead.email,
      'Phone: ' + lead.phone,
      'Monthly ad budget: ' + lead.currency + ' ' + lead.budget,
      'Need help with: ' + lead.need,
      '',
      lead.message
    ].filter(function (x) { return x !== null; }).join('\n');
    if (via === 'email') location.href = 'mailto:' + form.dataset.email + '?subject=' + encodeURIComponent('Working together') + '&body=' + encodeURIComponent(text);
    else window.open('https://wa.me/' + form.dataset.wa + '?text=' + encodeURIComponent(text), '_blank', 'noopener');
    if (window.gtag) gtag('event', 'generate_lead', { method: via });
    var note = document.getElementById('consent');
    if (window.gtag && note && note.dataset.aw && note.dataset.awl) gtag('event', 'conversion', { send_to: note.dataset.aw + '/' + note.dataset.awl });
    if (window.fbq) fbq('track', 'Lead', { content_name: via });
    ok.hidden = false;
  });
})();
