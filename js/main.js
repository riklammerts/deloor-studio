/* De Loor Studio — main.js (vanilla, geen afhankelijkheden) */
(() => {
  const d = document, root = d.documentElement;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Oude ankers van de vorige site doorsturen (#startshoot, #tarieven) */
  const legacy = { '#startshoot': '/diensten/#startshoot', '#tarieven': '/diensten/#tarieven' };
  if (legacy[location.hash] && (location.pathname === '/' || location.pathname.endsWith('/index.html'))) {
    location.replace(legacy[location.hash]);
  }

  /* Header: solide na scroll, verbergen bij omlaag scrollen */
  const hd = d.querySelector('.hd'), pill = d.querySelector('.pill');
  let lastY = scrollY;
  const onScroll = () => {
    const y = scrollY;
    hd && hd.classList.toggle('solid', y > 40);
    if (hd && !root.classList.contains('menu-open')) hd.classList.toggle('hide', y > 400 && y > lastY + 4);
    if (hd && y < lastY - 4) hd.classList.remove('hide');
    pill && pill.classList.toggle('show', y > innerHeight * .7 && (innerHeight + y) < d.body.scrollHeight - 300);
    lastY = y;
  };
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  /* Mobiel menu */
  const mb = d.querySelector('.menu-btn');
  if (mb) {
    const toggle = (open) => {
      root.classList.toggle('menu-open', open);
      mb.setAttribute('aria-expanded', open);
      mb.querySelector('b').textContent = open ? 'Sluit' : 'Menu';
    };
    mb.addEventListener('click', () => { const o = !root.classList.contains('menu-open'); toggle(o); if (o) { const f = d.querySelector('.drawer a'); if (f) setTimeout(() => f.focus(), 60); } });
    d.querySelectorAll('.drawer a').forEach(a => a.addEventListener('click', () => toggle(false)));
    addEventListener('keydown', e => {
      if (!root.classList.contains('menu-open')) return;
      if (e.key === 'Escape') { toggle(false); mb.focus(); return; }
      if (e.key === 'Tab') { /* focus blijft in het open menu */
        const f = [mb, ...d.querySelectorAll('.drawer a')].filter(x => x.offsetParent !== null), i = f.indexOf(d.activeElement);
        e.preventDefault(); f[(i + (e.shiftKey ? -1 : 1) + f.length) % f.length].focus();
      }
    });
  }

  /* Reveal bij scrollen */
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { rootMargin: '0px 0px -8% 0px', threshold: .08 });
  d.querySelectorAll('.rv, .ln-wrap').forEach(el => io.observe(el));

  /* Zoeker in de hero: wisselt tussen film en web */
  const finder = d.querySelector('.finder');
  if (finder) {
    const slides = [...finder.querySelectorAll('.slide')];
    const cap = finder.querySelector('.finder-cap'), mode = finder.querySelector('.finder-mode');
    const tc = finder.querySelector('.tc');
    let i = 0, t0 = performance.now();
    const show = (n) => {
      slides.forEach((s, k) => {
        s.classList.toggle('on', k === n);
        const v = s.querySelector('video');
        if (v) { if (k === n && !reduce) { v.currentTime = 0; v.play().catch(() => {}); } else v.pause(); }
      });
      const s = slides[n];
      finder.classList.toggle('mode-web', s.classList.contains('web'));
      cap.textContent = s.dataset.cap; mode.textContent = s.dataset.mode; t0 = performance.now();
      const fn = finder.querySelector('.finder-n'); if (fn) fn.textContent = String(n + 1).padStart(2, '0') + ' / ' + String(slides.length).padStart(2, '0');
    };
    show(0);
    if (!reduce && slides.length > 1) setInterval(() => { i = (i + 1) % slides.length; show(i); }, 4200);
    const pad = n => String(n).padStart(2, '0');
    const tick = () => {
      const ms = performance.now() - t0, s = Math.floor(ms / 1000), f = Math.floor((ms % 1000) / 40);
      tc.textContent = `00:00:${pad(s)}:${pad(f)}`;
      requestAnimationFrame(tick);
    };
    if (!reduce) requestAnimationFrame(tick); else tc.textContent = '00:00:00:00';
  }

  /* De lijn: vult mee met scrollen */
  const rail = d.querySelector('.lijn-rail');
  if (rail) {
    const fill = rail.querySelector('.fill'), stops = [...rail.querySelectorAll('.stop')];
    const wide = matchMedia('(min-width: 1100px)');
    const upd = () => {
      const r = rail.getBoundingClientRect(), vh = innerHeight;
      const p = Math.min(1, Math.max(0, (vh * .75 - r.top) / (r.height + vh * .1)));
      if (wide.matches) { fill.style.width = (p * 100) + '%'; fill.style.height = ''; }
      else { fill.style.height = (p * 100) + '%'; fill.style.width = ''; }
      stops.forEach((s, k) => s.classList.toggle('lit', p >= (k / stops.length) + .02));
    };
    addEventListener('scroll', upd, { passive: true }); addEventListener('resize', upd); upd();
  }

  /* Werk-index: filters + beeldpreview */
  const idx = d.querySelector('.index');
  if (idx) {
    const rows = [...idx.querySelectorAll('.row')];
    d.querySelectorAll('.filters button').forEach(b => b.addEventListener('click', () => {
      d.querySelectorAll('.filters button').forEach(x => x.setAttribute('aria-pressed', x === b));
      const f = b.dataset.f;
      rows.forEach(r => { r.hidden = f !== 'all' && !r.dataset.f.split(' ').includes(f); });
    }));
    const peek = d.querySelector('.peek');
    if (peek && matchMedia('(hover: hover)').matches) {
      rows.forEach(r => {
        if (!r.dataset.img) return;
        r.addEventListener('mouseenter', () => { peek.style.backgroundImage = `url("${r.dataset.img}")`; peek.classList.add('on'); });
        r.addEventListener('mouseleave', () => peek.classList.remove('on'));
        r.addEventListener('mousemove', e => { peek.style.left = (e.clientX + 170) + 'px'; peek.style.top = e.clientY + 'px'; });
      });
    }
  }

  /* Dienstennavigatie: actieve pil */
  const dn = d.querySelector('.dnav');
  if (dn) {
    const links = [...dn.querySelectorAll('a')];
    const secs = links.map(a => d.querySelector(a.getAttribute('href'))).filter(Boolean);
    const so = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) links.forEach(a => a.classList.toggle('on', a.getAttribute('href') === '#' + e.target.id));
    }), { rootMargin: '-40% 0px -55% 0px' });
    secs.forEach(s => so.observe(s));
  }

  /* Contactformulier: stelt een bericht op, verstuurt niets zelf */
  const form = d.querySelector('#contactform');
  if (form) {
    const build = () => {
      const fd = new FormData(form);
      const topics = fd.getAll('onderwerp').join(', ') || 'Iets anders';
      return `Hoi Rik,\n\nIk ben ${fd.get('naam') || '...'}${fd.get('bedrijf') ? ' van ' + fd.get('bedrijf') : ''}.\nWaar het over gaat: ${topics}.\n\n${fd.get('bericht') || ''}`.trim();
    };
    form.addEventListener('submit', e => {
      e.preventDefault();
      if (!form.reportValidity()) return;
      track('contact_whatsapp');
      open('https://wa.me/31641730319?text=' + encodeURIComponent(build()), '_blank', 'noopener');
    });
    const mail = d.querySelector('#mailbtn');
    mail && mail.addEventListener('click', e => {
      e.preventDefault();
      if (!form.reportValidity()) return;
      track('contact_mail');
      location.href = 'mailto:hello@deloor.studio?subject=' + encodeURIComponent('Nieuw project via deloor.studio') + '&body=' + encodeURIComponent(build());
    });
  }

  /* Analytics-haak: stuurt events door als er een tool is geladen (Plausible of GA4) */
  function track(name) {
    try {
      if (window.plausible) window.plausible(name);
      else if (window.gtag) window.gtag('event', name);
    } catch (_) {}
  }
  d.addEventListener('click', e => { const t = e.target.closest('[data-ev]'); t && track(t.dataset.ev); });

  /* Lokale tijd in de header */
  const clock = d.querySelector('[data-clock]');
  if (clock) {
    const fmt = new Intl.DateTimeFormat('nl-NL', { hour: '2-digit', minute: '2-digit', timeZone: 'Europe/Amsterdam' });
    const set = () => clock.textContent = fmt.format(new Date());
    set(); setInterval(set, 20000);
  }
  d.querySelectorAll('[data-year]').forEach(el => el.textContent = new Date().getFullYear());
})();
