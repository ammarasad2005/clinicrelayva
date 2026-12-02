/* ClinicRelay VA — shared behaviour */
(function () {
  window.__cr = true;
  var root = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Mobile menu
  var mb = document.querySelector('.menu-btn'), menu = document.getElementById('menu');
  if (mb && menu) {
    mb.addEventListener('click', function () {
      var o = menu.classList.toggle('open');
      mb.setAttribute('aria-expanded', o);
    });
  }

  // Header state + reading progress
  var header = document.querySelector('header'), bar = document.querySelector('.progress');
  function onScroll() {
    var y = window.scrollY, h = document.documentElement.scrollHeight - innerHeight;
    if (header) header.classList.toggle('scrolled', y > 8);
    if (bar && !reduce) bar.style.transform = 'scaleX(' + (h > 0 ? y / h : 0) + ')';
  }
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Hero headline: words rise in on load
  if (!reduce) {
    document.querySelectorAll('[data-words]').forEach(function (el) {
      var n = 0;
      el.innerHTML = el.textContent.trim().split(/\s+/).map(function (w) {
        return '<span class="word"><span style="--w:' + (n++) + '">' + w + '</span></span>';
      }).join(' ');
    });
  }

  // Stagger children of [data-stagger]
  document.querySelectorAll('[data-stagger]').forEach(function (g) {
    Array.prototype.forEach.call(g.children, function (c, i) {
      c.setAttribute('data-reveal', c.getAttribute('data-reveal') || '');
      c.style.setProperty('--i', i % 6);
    });
  });

  // Reveal on scroll
  var targets = document.querySelectorAll('[data-reveal], .img-reveal');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { threshold: 0.15, rootMargin: '0px 0px -40px 0px' });
    targets.forEach(function (t) {
      // clip-path hides an element from the observer, so watch its parent instead
      if (t.classList.contains('img-reveal')) {
        var po = new IntersectionObserver(function (es) {
          if (es[0].isIntersecting) { t.classList.add('in'); po.disconnect(); }
        }, { threshold: 0.1 });
        po.observe(t.parentElement);
      } else { io.observe(t); }
    });
  } else {
    targets.forEach(function (t) { t.classList.add('in'); });
  }

  // Parallax images + process line
  var par = document.querySelectorAll('[data-parallax]');
  var lines = document.querySelectorAll('.steps-line i');
  var ticking = false;
  function frame() {
    ticking = false;
    var vh = innerHeight;
    par.forEach(function (img) {
      var r = img.parentElement.getBoundingClientRect();
      if (r.bottom < 0 || r.top > vh) return;
      var p = (r.top + r.height / 2 - vh / 2) / vh;
      img.style.transform = 'translateY(' + (p * -60 - 30) + 'px)';
    });
    lines.forEach(function (l) {
      var r = l.parentElement.getBoundingClientRect();
      var p = Math.min(1, Math.max(0, (vh * 0.8 - r.top) / (vh * 0.45)));
      l.style.transform = 'scaleX(' + p + ')';
    });
  }
  if (!reduce && (par.length || lines.length)) {
    addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }, { passive: true });
    frame();
  } else {
    lines.forEach(function (l) { l.style.transform = 'scaleX(1)'; });
  }

  // Count-up numbers
  document.querySelectorAll('[data-count]').forEach(function (el) {
    if (reduce || !('IntersectionObserver' in window)) return;
    var to = +el.dataset.count, suf = el.dataset.suffix || '';
    var co = new IntersectionObserver(function (es) {
      if (!es[0].isIntersecting) return;
      co.disconnect();
      var t0 = performance.now();
      (function step(t) {
        var k = Math.min(1, (t - t0) / 1800);
        el.textContent = Math.round(to * (1 - Math.pow(1 - k, 3))) + suf;
        if (k < 1) requestAnimationFrame(step);
      })(t0);
    });
    co.observe(el);
  });

  // Savings calculator (pricing page)
  var calc = document.getElementById('calc');
  if (calc) {
    var type = 'en';
    var fmt = function (n) { return '$' + Math.round(n).toLocaleString('en-US'); };
    var run = function () {
      var h = Math.max(0, parseFloat(document.getElementById('hours').value) || 0);
      var c = Math.max(0, parseFloat(document.getElementById('cost').value) || 0);
      var full = h >= 40;
      var r = type === 'en' ? (full ? 7 : 8) : (full ? 11.5 : 12.5);
      var mh = h * 52 / 12;
      document.getElementById('inhouse').textContent = fmt(c * mh);
      document.getElementById('ours').textContent = fmt(r * mh);
      document.getElementById('rate').textContent = '$' + (r % 1 ? r.toFixed(2) : r) + '/hour';
      document.getElementById('save').textContent = fmt(Math.max(0, (c - r) * mh));
    };
    calc.querySelectorAll('.seg button').forEach(function (b) {
      b.addEventListener('click', function () {
        calc.querySelectorAll('.seg button').forEach(function (x) { x.setAttribute('aria-pressed', 'false'); });
        b.setAttribute('aria-pressed', 'true'); type = b.dataset.type; run();
      });
    });
    ['hours', 'cost'].forEach(function (id) { document.getElementById(id).addEventListener('input', run); });
    run();
  }

  // Contact form: checks the required fields, then lets Netlify Forms receive the submission
  var form = document.getElementById('lead-form');
  if (form) {
    form.addEventListener('submit', function (e) {
      var f = form, msg = document.getElementById('form-msg');
      var ok = f.name.value.trim() && f.practice.value.trim() && /^\S+@\S+\.\S+$/.test(f.email.value.trim());
      if (!ok) {
        e.preventDefault();
        msg.style.color = '#B42318';
        msg.textContent = 'Please enter your name, practice name and a valid email.';
      }
    });
  }

  // Cursor spotlight on cards (pointer devices only)
  if (!reduce && window.matchMedia('(hover: hover)').matches) {
    document.addEventListener('pointermove', function (e) {
      var c = e.target.closest && e.target.closest('.card');
      if (!c) return;
      var r = c.getBoundingClientRect();
      c.style.setProperty('--mx', (e.clientX - r.left) + 'px');
      c.style.setProperty('--my', (e.clientY - r.top) + 'px');
    }, { passive: true });
  }

  // FAQ: open the question named in the address (faq.html#pricing etc.)
  if (location.hash) {
    var t = document.querySelector(location.hash);
    if (t && t.tagName === 'DETAILS') t.open = true;
  }
})();
