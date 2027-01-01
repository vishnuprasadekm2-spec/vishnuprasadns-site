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

  // Enquiry form: checks the fields, then opens WhatsApp with the details written in.
  var form = document.getElementById('audit-form');
  if (!form || !window.VNSForm) return;
  var budget = form.querySelector('#f-budget'), other = form.querySelector('#f-budget-other');
  budget.addEventListener('change', function () {
    var on = budget.value === 'other';
    other.hidden = !on; other.required = on;
    if (on) other.focus(); else { other.value = ''; other.classList.remove('bad'); }
  });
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
    var b = budget.value === 'other' ? other.value.trim() : budget.value;
    var lines = [
      'Hi Vishnu, I would like to talk about working together.',
      '',
      'Name: ' + v('#f-name'),
      v('#f-company') ? 'Company: ' + v('#f-company') : null,
      v('#f-site') ? 'Website: ' + v('#f-site') : null,
      'Email: ' + v('#f-email'),
      'Phone: ' + r.phone,
      'Monthly ad budget: ' + b,
      'Need help with: ' + v('#f-need'),
      '',
      v('#f-problem')
    ].filter(function (x) { return x !== null; });
    window.open('https://wa.me/' + form.dataset.wa + '?text=' + encodeURIComponent(lines.join('\n')), '_blank', 'noopener');
    ok.hidden = false;
  });
})();
