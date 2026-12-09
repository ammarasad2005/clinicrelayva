/* ClinicRelay VA — shared behaviour (v3). Plain JS, no dependencies. */
(function () {
  'use strict';
  window.__cr = true;
  var doc = document, root = doc.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function $(s, c) { return (c || doc).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || doc).querySelectorAll(s)); }
  function store(kind) { try { var s = window[kind]; s.setItem('__t', '1'); s.removeItem('__t'); return s; } catch (e) { return null; } }
  var local = store('localStorage'), session = store('sessionStorage');

  /* ---------- analytics hook (off until a tool is loaded; see build.py ANALYTICS) ---------- */
  function track(name, props) {
    try {
      if (typeof window.plausible === 'function') window.plausible(name, props ? { props: props } : undefined);
      if (typeof window.clarity === 'function') window.clarity('event', name);
    } catch (e) { /* never break the page for analytics */ }
  }
  window.crTrack = track;

  /* ---------- lead source: first and latest touch, kept on this device only ---------- */
  var params = new URLSearchParams(location.search);
  var utm = {};
  ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content', 'gclid'].forEach(function (k) { if (params.get(k)) utm[k] = params.get(k).slice(0, 120); });
  var ref = '';
  try { if (doc.referrer && new URL(doc.referrer).host !== location.host) ref = doc.referrer.slice(0, 300); } catch (e) { }
  var touch = { landing: location.pathname, ref: ref, utm: utm, at: new Date().toISOString().slice(0, 10) };
  if (local) {
    try {
      if (!local.getItem('cr_first')) local.setItem('cr_first', JSON.stringify(touch));
      if (ref || Object.keys(utm).length) local.setItem('cr_last', JSON.stringify(touch));
    } catch (e) { }
  }
  function readTouch(k) { try { return JSON.parse((local && local.getItem(k)) || 'null'); } catch (e) { return null; } }
  function label(t) {
    if (!t) return 'direct';
    if (t.utm && t.utm.utm_source) return t.utm.utm_source + (t.utm.utm_medium ? ' / ' + t.utm.utm_medium : '');
    if (t.utm && t.utm.gclid) return 'google / cpc';
    if (t.ref) { try { return new URL(t.ref).host.replace(/^www\./, ''); } catch (e) { return 'referral'; } }
    return 'direct';
  }

  /* ---------- CTA clicks: remember the last one, send an event ---------- */
  doc.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('[data-track]');
    if (!a) return;
    var name = a.getAttribute('data-track');
    if (session) try { session.setItem('cr_cta', name + ' @ ' + location.pathname); } catch (err) { }
    track('CTA click', { cta: name, page: location.pathname });
  });

  /* ---------- mobile menu ---------- */
  var mb = $('.menu-btn'), menu = $('#menu');
  if (mb && menu) {
    var close = function () { menu.classList.remove('open'); mb.setAttribute('aria-expanded', 'false'); mb.setAttribute('aria-label', 'Open menu'); };
    mb.addEventListener('click', function () {
      var o = menu.classList.toggle('open');
      mb.setAttribute('aria-expanded', String(o));
      mb.setAttribute('aria-label', o ? 'Close menu' : 'Open menu');
    });
    doc.addEventListener('keydown', function (e) { if (e.key === 'Escape' && menu.classList.contains('open')) { close(); mb.focus(); } });
    $$('a', menu).forEach(function (a) { a.addEventListener('click', close); });
  }

  /* ---------- header shadow + sticky mobile CTA ---------- */
  var header = $('.site-header'), sticky = $('.sticky-cta'), hero = $('main > section');
  var lines = $$('.journey-wrap > .line');
  var ticking = false;
  function frame() {
    ticking = false;
    var y = window.scrollY, vh = window.innerHeight;
    if (header) header.classList.toggle('scrolled', y > 8);
    if (sticky) {
      var past = hero ? hero.getBoundingClientRect().bottom < 0 : y > 600;
      var nearEnd = (root.scrollHeight - y - vh) < 420;
      sticky.classList.toggle('show', past && !nearEnd);
    }
    if (!reduce) lines.forEach(function (l) {
      var r = l.getBoundingClientRect();
      var p = Math.min(1, Math.max(0, (vh * 0.85 - r.top) / (vh * 0.4)));
      l.style.setProperty('--p', p.toFixed(3));
    });
  }
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }, { passive: true });
  frame();

  /* ---------- reveal on scroll ---------- */
  $$('[data-stagger]').forEach(function (g) {
    Array.prototype.forEach.call(g.children, function (c, i) {
      if (!c.hasAttribute('data-reveal')) c.setAttribute('data-reveal', '');
      c.style.setProperty('--i', i % 6);
    });
  });
  var targets = $$('[data-reveal]');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    targets.forEach(function (t) { io.observe(t); });
  } else {
    targets.forEach(function (t) { t.classList.add('in'); });
  }

  /* ---------- count-up figures ---------- */
  if (!reduce && 'IntersectionObserver' in window) {
    $$('[data-count]').forEach(function (el) {
      var to = +el.getAttribute('data-count'), suf = el.getAttribute('data-suffix') || '';
      var co = new IntersectionObserver(function (es) {
        if (!es[0].isIntersecting) return;
        co.disconnect();
        var t0 = performance.now();
        (function step(t) {
          var k = Math.min(1, (t - t0) / 1200);
          el.textContent = Math.round(to * (1 - Math.pow(1 - k, 3))) + suf;
          if (k < 1) requestAnimationFrame(step);
        })(t0);
      });
      co.observe(el);
    });
  }

  /* ---------- savings calculator (pricing page) ---------- */
  var calc = $('#calc');
  if (calc) {
    var type = 'en', used = false;
    var fmt = function (n) { return '$' + Math.round(n).toLocaleString('en-US'); };
    var run = function () {
      var h = Math.max(0, parseFloat($('#hours').value) || 0);
      var c = Math.max(0, parseFloat($('#cost').value) || 0);
      var full = h >= 40;
      var r = type === 'en' ? (full ? 7 : 8) : (full ? 11.5 : 12.5);
      var mh = h * 52 / 12;
      $('#inhouse').textContent = fmt(c * mh);
      $('#ours').textContent = fmt(r * mh);
      $('#rate').textContent = '$' + (r % 1 ? r.toFixed(2) : r) + '/hour';
      $('#save').textContent = fmt(Math.max(0, (c - r) * mh));
      var hl = $('#hours-out'); if (hl) hl.textContent = h + ' h';
    };
    var once = function () { if (!used) { used = true; track('Calculator used'); } };
    $$('.seg button', calc).forEach(function (b) {
      b.addEventListener('click', function () {
        $$('.seg button', calc).forEach(function (x) { x.setAttribute('aria-pressed', 'false'); });
        b.setAttribute('aria-pressed', 'true'); type = b.getAttribute('data-type'); run(); once();
      });
    });
    ['hours', 'cost'].forEach(function (id) { $('#' + id).addEventListener('input', function () { run(); once(); }); });
    run();
  }

  /* ---------- trial form: lead source fields + checks; Netlify Forms receives it ---------- */
  var form = $('#lead-form');
  if (form) {
    var first = readTouch('cr_first'), last = readTouch('cr_last') || first;
    var set = function (n, v) { var i = form.querySelector('[name="' + n + '"]'); if (i && v) i.value = String(v).slice(0, 300); };
    set('lead_source', label(last));
    set('first_source', label(first));
    set('landing_page', first && first.landing);
    set('referrer', (last && last.ref) || '');
    if (last && last.utm) { set('utm_campaign', last.utm.utm_campaign); set('utm_term', last.utm.utm_term); }
    set('cta', session && session.getItem('cr_cta'));
    set('form_page', location.pathname);
    var started = false;
    form.addEventListener('focusin', function () { if (!started) { started = true; track('Form started'); } });
    form.addEventListener('submit', function (e) {
      var msg = $('#form-msg');
      var ok = form.elements.name.value.trim() && form.elements.practice.value.trim() && /^\S+@\S+\.\S+$/.test(form.elements.email.value.trim());
      if (!ok) {
        e.preventDefault();
        msg.textContent = 'Please enter your name, practice name and a valid email.';
        var bad = ['name', 'practice', 'email'].map(function (n) { return form.elements[n]; }).filter(function (i) { return !i.value.trim(); })[0];
        if (bad) bad.focus();
        return;
      }
      track('Trial request', { source: label(last) });
    });
  }

  /* ---------- FAQ: open the question named in the address ---------- */
  if (location.hash) {
    try { var t = $(location.hash); if (t && t.tagName === 'DETAILS') t.open = true; } catch (e) { }
  }
})();
