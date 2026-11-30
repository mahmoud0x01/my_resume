// Reading-page and text effects. Plain DOM, one-shot, and skipped under reduced motion.
const ease = 'cubic-bezier(.22, 1, .36, 1)';

// Adapted from React Bits Blur Text: each word resolves from blur, in order.
// The visual words are hidden from assistive tech; the heading keeps its original name.
export function blurReveal(selector, preference, { step = 55, rootMargin = '0px 0px -8% 0px' } = {}) {
  const headings = [...document.querySelectorAll(selector)].filter((heading) => heading.childElementCount === 0 && heading.textContent.trim());
  if (!headings.length || !preference.matches) return;
  const observer = new IntersectionObserver((entries) => {
    for (const { target, isIntersecting } of entries) {
      if (!isIntersecting) continue;
      observer.unobserve(target);
      if (!preference.matches) continue;
      const text = target.textContent.trim();
      const words = text.split(/\s+/);
      target.setAttribute('aria-label', text);
      target.replaceChildren(...words.flatMap((word, index) => {
        const span = document.createElement('span');
        span.className = 'blur-word';
        span.setAttribute('aria-hidden', 'true');
        span.textContent = word;
        span.animate([
          { opacity: 0, filter: 'blur(9px)', translate: '0 .35em' },
          { opacity: .55, filter: 'blur(3px)', translate: '0 -.06em', offset: .6 },
          { opacity: 1, filter: 'blur(0)', translate: '0 0' },
        ], { duration: 640, delay: index * step, easing: ease, fill: 'backwards' });
        return index < words.length - 1 ? [span, document.createTextNode(' ')] : [span];
      }));
    }
  }, { rootMargin });
  headings.forEach((heading) => observer.observe(heading));
}

// Adapted from React Bits Magnet: a small pull toward the pointer on fine pointers.
export function magnetize(selector) {
  const fine = matchMedia('(hover: hover) and (pointer: fine) and (prefers-reduced-motion: no-preference)');
  if (!fine.matches) return;
  for (const element of document.querySelectorAll(selector)) {
    const pull = 0.14;
    element.addEventListener('pointermove', (event) => {
      const { left, top, width, height } = element.getBoundingClientRect();
      const x = (event.clientX - (left + width / 2)) * pull;
      const y = (event.clientY - (top + height / 2)) * pull;
      element.style.translate = `${x.toFixed(1)}px ${y.toFixed(1)}px`;
    });
    element.addEventListener('pointerleave', () => { element.style.translate = ''; });
    element.style.transition = `translate 320ms ${ease}`;
  }
}

// Table of contents: the section being read is marked, and the rail fills as you go.
export function trackContents() {
  const toc = document.querySelector('.article-toc');
  const prose = document.querySelector('.blog-prose');
  if (!toc || !prose) return;
  const links = [...toc.querySelectorAll('a[href^="#"]')];
  const byId = new Map(links.map((link) => [decodeURIComponent(link.hash.slice(1)), link]));
  const headings = [...prose.querySelectorAll('h2[id], h3[id], h4[id]')].filter((heading) => byId.has(heading.id));
  if (!headings.length) return;
  const details = toc.querySelector('details');
  const wide = matchMedia('(min-width: 1051px)');
  details.open = wide.matches;
  wide.addEventListener('change', (event) => { details.open = event.matches; });
  let frame = 0;
  let active = null;
  const locate = () => {
    frame = 0;
    const edge = innerHeight * 0.28;
    const current = headings.findLast((heading) => heading.getBoundingClientRect().top < edge) ?? headings[0];
    if (current !== active) {
      byId.get(active?.id)?.removeAttribute('aria-current');
      active = current;
      const link = byId.get(current.id);
      link.setAttribute('aria-current', 'location');
      const box = toc.getBoundingClientRect();
      const row = link.getBoundingClientRect();
      if (wide.matches && details.open && toc.scrollHeight > toc.clientHeight) {
        if (row.top < box.top) toc.scrollTop += row.top - box.top;
        else if (row.bottom > box.bottom) toc.scrollTop += row.bottom - box.bottom;
      }
    }
    const index = headings.indexOf(active);
    toc.style.setProperty('--toc-fill', `${((index + 1) / headings.length * 100).toFixed(1)}%`);
  };
  const schedule = () => { if (!frame) frame = requestAnimationFrame(locate); };
  addEventListener('scroll', schedule, { passive: true });
  addEventListener('resize', schedule, { passive: true });
  locate();
}

// A quiet anchor beside each heading that copies its link.
export function linkHeadings() {
  const language = document.documentElement.lang;
  const label = language === 'ru' ? 'Скопировать ссылку на раздел' : 'Copy link to section';
  const done = language === 'ru' ? 'Ссылка скопирована' : 'Link copied';
  for (const heading of document.querySelectorAll('.blog-prose h2[id], .blog-prose h3[id]')) {
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'heading-anchor';
    button.setAttribute('aria-label', label);
    button.textContent = '#';
    button.addEventListener('click', async () => {
      const url = `${location.origin}${location.pathname}#${heading.id}`;
      history.replaceState(null, '', `#${heading.id}`);
      try { await navigator.clipboard.writeText(url); } catch { return; }
      button.dataset.copied = 'true';
      button.setAttribute('aria-label', done);
      setTimeout(() => { delete button.dataset.copied; button.setAttribute('aria-label', label); }, 1400);
    });
    heading.append(button);
  }
}

// Fine dot field behind the hero and article header, drawn once (React Bits Dot Grid, without the render loop).
export function dotField(selector) {
  for (const host of document.querySelectorAll(selector)) {
    host.classList.add('has-dot-field');
  }
}

// Adapted from React Bits Click Spark: a brief radial burst where an action fired.
// DOM lines on one fixed layer, no canvas and no render loop.
export function clickSpark(selector, preference) {
  const targets = document.querySelectorAll(selector);
  if (!targets.length || !preference.matches) return;
  const layer = document.createElement('div');
  layer.className = 'click-spark-layer';
  layer.setAttribute('aria-hidden', 'true');
  document.body.append(layer);
  const burst = (x, y) => {
    if (!preference.matches) return;
    const count = 9;
    const turn = Math.random() * .4;
    for (let index = 0; index < count; index++) {
      const angle = (index / count) * Math.PI * 2 + turn;
      const spark = document.createElement('span');
      spark.className = 'click-spark';
      spark.style.left = `${x}px`;
      spark.style.top = `${y}px`;
      layer.append(spark);
      spark.animate([
        { transform: `rotate(${angle}rad) translateX(6px) scaleX(1)`, opacity: 1 },
        { transform: `rotate(${angle}rad) translateX(30px) scaleX(.15)`, opacity: 0 },
      ], { duration: 520, easing: 'cubic-bezier(.15, .7, .3, 1)', fill: 'both' }).finished
        .then(() => spark.remove(), () => spark.remove());
    }
  };
  for (const target of targets) {
    target.addEventListener('click', (event) => {
      const box = target.getBoundingClientRect();
      // Keyboard activations report no pointer position, so the burst comes from the control.
      const keyboard = event.detail === 0;
      burst(keyboard ? box.left + box.width / 2 : event.clientX, keyboard ? box.top + box.height / 2 : event.clientY);
    });
  }
}

// Adapted from React Bits Decrypted Text with its "view" trigger: the label scrambles, then settles left to right.
// Assistive tech reads the original text throughout; only the visual copy changes.
export function decryptOnView(selector, preference, { step = 30 } = {}) {
  const hosts = [...document.querySelectorAll(selector)];
  if (!hosts.length || !preference.matches) return;
  const alphabet = '01#<>[]{}?/';
  const observer = new IntersectionObserver((entries) => {
    for (const { target, isIntersecting } of entries) {
      if (!isIntersecting) continue;
      observer.unobserve(target);
      if (!preference.matches) continue;
      const walker = document.createTreeWalker(target, NodeFilter.SHOW_TEXT);
      let node = walker.nextNode();
      while (node && !node.textContent.trim()) node = walker.nextNode();
      if (!node) continue;
      const original = node.textContent;
      const glyphs = Array.from(original);
      const real = document.createElement('span');
      real.className = 'blog-sr-only';
      real.textContent = original;
      const visual = document.createElement('span');
      visual.setAttribute('aria-hidden', 'true');
      node.replaceWith(real, visual);
      let settled = 0;
      const render = () => {
        visual.textContent = glyphs.map((glyph, index) => index < settled || /\s/.test(glyph)
          ? glyph : alphabet[Math.floor(Math.random() * alphabet.length)]).join('');
      };
      render();
      const timer = setInterval(() => {
        settled += 1;
        if (settled < glyphs.length && preference.matches) { render(); return; }
        clearInterval(timer);
        visual.remove();
        real.replaceWith(document.createTextNode(original));
      }, step);
    }
  }, { threshold: .6 });
  hosts.forEach((host) => observer.observe(host));
}
