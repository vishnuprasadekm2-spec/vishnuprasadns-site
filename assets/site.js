(function () {
  var root = document.documentElement;
  var btn = document.getElementById('theme-btn');
  if (btn) {
    var label = function () { btn.textContent = root.dataset.theme === 'dark' ? 'Light' : 'Dark'; };
    label();
    btn.addEventListener('click', function () {
      root.dataset.theme = root.dataset.theme === 'dark' ? 'light' : 'dark';
      try { localStorage.setItem('vns-t', root.dataset.theme); } catch (e) {}
      label();
    });
  }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (x) {
      if (x.isIntersecting) { x.target.classList.add('on'); io.unobserve(x.target); }
    });
  }, { threshold: 0.06, rootMargin: '0px 0px -40px 0px' });
  document.querySelectorAll('.rv').forEach(function (el) { io.observe(el); });
})();
