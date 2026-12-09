# 404 page + Netlify security headers. Executed from build.py.
nf = f'''{page_hero('Page not found','Error 404','We couldn&rsquo;t find that page.','The link may be old or mistyped. Try one of these instead.','waiting-room','A quiet, empty clinic waiting room', btns=False)}
<section class="s-paper sec-sm"><div class="wrap"><div class="btns" style="margin-top:0"><a href="/" class="btn btn-dark">Back to home {ARROW}</a><a href="/services.html" class="btn btn-outline">Our services</a><a href="/contact.html" class="btn btn-cta">Start free trial</a></div></div></section>'''
page('404.html','Page Not Found | ClinicRelay VA','The page you were looking for could not be found.',nf,'<meta name="robots" content="noindex">\n<base href="/">\n')

open(os.path.join(OUT,'_headers'),'w').write('''/*
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=()
  Strict-Transport-Security: max-age=31536000; includeSubDomains
  Cross-Origin-Opener-Policy: same-origin
''')
