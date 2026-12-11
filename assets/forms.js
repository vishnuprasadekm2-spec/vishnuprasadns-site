// Shared rules for every enquiry form on the site: a real name, a real email,
// a phone number that fits its country, and a ticked consent box.
(function () {
  // [label, dialling code, digits allowed (min, max), optional pattern]
  var COUNTRIES = [
    ['India', '91', 10, 10, /^[6-9]/],
    ['UAE', '971', 9, 9, /^5/],
    ['Saudi Arabia', '966', 9, 9, /^5/],
    ['Qatar', '974', 8, 8],
    ['Kuwait', '965', 8, 8],
    ['Oman', '968', 8, 8],
    ['Bahrain', '973', 8, 8],
    ['USA / Canada', '1', 10, 10],
    ['UK', '44', 10, 10],
    ['Singapore', '65', 8, 8],
    ['Australia', '61', 9, 9],
    ['Malaysia', '60', 9, 10],
    ['Other country', '', 8, 15]
  ];
  var EMAIL = /^[^\s@]+@[^\s@]+\.[A-Za-z]{2,}$/;

  function country(form) {
    var sel = form.querySelector('select[data-cc]');
    return COUNTRIES[sel ? sel.selectedIndex : 0] || COUNTRIES[0];
  }

  function setup(form) {
    var sel = form.querySelector('select[data-cc]'), tel = form.querySelector('input[data-phone]');
    if (!sel || !tel) return;
    COUNTRIES.forEach(function (c) {
      var o = document.createElement('option');
      o.textContent = c[1] ? c[0] + ' +' + c[1] : c[0];
      sel.appendChild(o);
    });
    var fit = function () {
      var c = country(form);
      tel.maxLength = c[3];
      tel.placeholder = c[1] ? c[2] + '-digit mobile number' : 'Country code and number, digits only';
      tel.value = tel.value.replace(/\D/g, '').slice(0, c[3]);
    };
    sel.addEventListener('change', fit);
    tel.addEventListener('input', fit);   // digits only, never longer than the country allows
    fit();
  }

  // Returns { bad: [elements], message: 'first problem', phone: '+91 9876543210' }
  function validate(form) {
    var bad = [], msgs = [];
    var mark = function (el, wrong, msg) {
      if (!el) return;
      el.classList.toggle('bad', wrong);
      el.setAttribute('aria-invalid', wrong ? 'true' : 'false');
      if (wrong) { bad.push(el); msgs.push(msg); }
    };
    var name = form.querySelector('input[data-name]');
    mark(name, !name || name.value.trim().replace(/[^A-Za-zÀ-ɏऀ-ൿ]/g, '').length < 2, 'Please enter your name.');
    var email = form.querySelector('input[type="email"]');
    mark(email, !email || !EMAIL.test(email.value.trim()), 'Please enter a valid email address.');
    var tel = form.querySelector('input[data-phone]'), c = country(form), digits = tel ? tel.value.replace(/\D/g, '') : '';
    var telBad = digits.length < c[2] || digits.length > c[3] || (c[4] && !c[4].test(digits)) || /^(\d)\1+$/.test(digits);
    mark(tel, telBad, c[1]
      ? 'Please enter a valid ' + c[2] + '-digit mobile number for ' + c[0] + '.'
      : 'Please enter your number with its country code, digits only.');
    form.querySelectorAll('[required]').forEach(function (el) {
      if (el === name || el === email || el === tel || el.type === 'checkbox') return;
      mark(el, !String(el.value).trim(), 'Please fill in the highlighted fields.');
    });
    var consent = form.querySelector('input[data-consent]');
    mark(consent, !consent || !consent.checked, 'Please tick the box to agree to be contacted.');
    return { bad: bad, message: msgs[0] || '', phone: '+' + c[1] + (c[1] ? ' ' : '') + digits };
  }

  window.VNSForm = { setup: setup, validate: validate };
  document.querySelectorAll('form[data-vns]').forEach(setup);
})();
