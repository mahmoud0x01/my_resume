import { createRoot } from 'react-dom/client';
import CountUp from './vendor/CountUp.jsx';

export function animateProofCounts() {
  const locale = document.documentElement.lang === 'ru' ? 'ru-RU' : 'en-US';
  for (const slot of document.querySelectorAll('[data-proof-count]')) {
    const text = slot.textContent;
    const precision = text.includes(',') || text.includes('.') ? text.length - text.search(/[.,]/) - 1 : 0;
    const value = Number(text.replace(',', '.'));
    const start = Number((value * .65).toFixed(precision));
    slot.style.minInlineSize = `${text.length}ch`;
    createRoot(slot).render(<CountUp from={start} to={value} locale={locale} duration={.64} />);
  }
}

// A compact sequential variant of React Bits Decrypted Text for the existing tagline.
export function decryptTagline(preference) {
  const line = document.querySelector('#hero-typewriter');
  if (!line) return;
  const original = line.textContent;
  const glyphs = Array.from(original);
  const alphabet = '01#<>[]{}?';
  const visual = document.createElement('span');
  visual.setAttribute('aria-hidden', 'true');
  line.setAttribute('aria-label', original);
  line.removeAttribute('aria-live');
  line.replaceChildren(visual);
  let settled = 0;
  const render = () => {
    visual.textContent = glyphs.map((glyph, index) => index < settled || /\s/.test(glyph)
      ? glyph : alphabet[Math.floor(Math.random() * alphabet.length)]).join('');
  };
  render();
  const timer = setInterval(() => {
    settled += 1;
    if (settled >= glyphs.length || !preference.matches) {
      clearInterval(timer);
      visual.textContent = original;
      return;
    }
    render();
  }, 32);
}
