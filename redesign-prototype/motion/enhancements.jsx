import { Image, ImageZoom } from '@animate-ui/react/primitives/effects/image-zoom';
import { ZoomIn, ZoomOut } from 'lucide-react';
import { useState } from 'react';
import { createRoot } from 'react-dom/client';

const ease = 'cubic-bezier(.22, 1, .36, 1)';

// A one-shot 2D interpretation of the React Bits Halftone Reveal.
// Sampling once keeps the original image in place and avoids a render loop.
export async function revealPortrait(preference) {
  const photo = document.querySelector('.portrait-frame img');
  if (!photo) return;
  try { await photo.decode(); } catch { return; }
  if (!preference.matches) return;

  const cells = 29;
  const cellWidth = 6;
  const samples = document.createElement('canvas');
  const print = document.createElement('canvas');
  samples.width = samples.height = cells;
  print.width = print.height = cells * cellWidth;
  const sampler = samples.getContext('2d');
  const ink = print.getContext('2d');
  if (!sampler || !ink) return;
  const square = Math.min(photo.naturalWidth, photo.naturalHeight);
  sampler.drawImage(photo, (photo.naturalWidth - square) / 2, (photo.naturalHeight - square) / 2, square, square, 0, 0, cells, cells);
  const { data } = sampler.getImageData(0, 0, cells, cells);
  ink.fillStyle = '#e3ece0';
  ink.fillRect(0, 0, print.width, print.height);
  ink.fillStyle = '#214538';
  ink.beginPath();
  for (let index = 0; index < cells * cells; index++) {
    const offset = index * 4;
    const brightness = (data[offset] * .2126 + data[offset + 1] * .7152 + data[offset + 2] * .0722) / 255;
    const radius = 2.8 * Math.sqrt(1 - brightness);
    const x = (index % cells + .5) * cellWidth;
    const y = (Math.floor(index / cells) + .5) * cellWidth;
    ink.moveTo(x + radius, y);
    ink.arc(x, y, radius, 0, Math.PI * 2);
  }
  ink.fill();

  const frame = photo.parentElement;
  print.className = 'portrait-halftone';
  print.setAttribute('aria-hidden', 'true');
  frame.append(print);
  frame.dataset.portraitReveal = 'playing';
  const animation = print.animate([
    { opacity: 1, offset: 0 },
    { opacity: 1, offset: .27 },
    { opacity: 0, offset: 1 },
  ], { duration: 850, easing: 'ease-in-out', fill: 'both' });
  const onPreference = (event) => { if (!event.matches) animation.cancel(); };
  preference.addEventListener('change', onPreference);
  try { await animation.finished; } catch { /* The live motion preference changed. */ }
  preference.removeEventListener('change', onPreference);
  print.remove();
  frame.dataset.portraitReveal = 'complete';
}

export function revealCardRows(preference) {
  const cards = [...document.querySelectorAll('.disclosures-grid > .disclosure-card, .writing-featured-grid > .writing-card')];
  if (!cards.length) return;
  const pending = new Set(cards);
  const observer = new IntersectionObserver((entries) => {
    for (const { target, isIntersecting } of entries) {
      if (!isIntersecting || !pending.has(target)) continue;
      const row = [...target.parentElement.children].filter((card) => pending.has(card) && card.offsetTop === target.offsetTop);
      row.forEach((card, index) => {
        observer.unobserve(card);
        pending.delete(card);
        if (!preference.matches) return;
        const delay = row.length === 3 && index !== 1 ? 90 : 0;
        card.dataset.rowEntrance = String(delay);
        card.animate([{ opacity: .66, translate: '0 12px' }, { opacity: 1, translate: '0 0' }], { duration: 495, delay, easing: ease, fill: 'backwards' });
      });
    }
  }, { threshold: .14 });
  cards.forEach((card) => observer.observe(card));
}

function ZoomableArticleImage({ photo }) {
  const [zoomed, setZoomed] = useState(false);
  const language = document.documentElement.lang;
  const label = language === 'ru' ? 'Увеличение изображения' : 'Image zoom';
  const name = photo.alt ? `${label} — ${photo.alt}` : label;
  const toggleWithKeyboard = (event) => {
    if (!['Enter', ' ', 'Escape'].includes(event.key) || (event.key === 'Escape' && !zoomed)) return;
    event.preventDefault();
    if (event.repeat) return;
    const target = event.currentTarget;
    const { left, top, width, height } = target.getBoundingClientRect();
    target.dispatchEvent(new MouseEvent('click', { bubbles: true, clientX: left + width / 2, clientY: top + height / 2 }));
  };
  return <>
    <ImageZoom className="article-image-zoom" width="100%" height="auto" zoomScale={2.2} zoomOnHover={false}
      role="button" tabIndex={0} aria-label={name} aria-pressed={zoomed} onClick={() => setZoomed((value) => !value)} onKeyDown={toggleWithKeyboard}>
      <Image src={photo.getAttribute('src')} srcSet={photo.getAttribute('srcset') || undefined}
        sizes={photo.getAttribute('sizes') || undefined} width={photo.getAttribute('width') || undefined}
        height={photo.getAttribute('height') || undefined} alt="" objectFit="contain" loading={photo.loading} decoding={photo.decoding} />
    </ImageZoom>
    <span className="article-image-zoom-icon" aria-hidden="true">{zoomed ? <ZoomOut size={17} /> : <ZoomIn size={17} />}</span>
  </>;
}

export function enhanceArticleImages() {
  const photos = [...document.querySelectorAll('.blog-featured-image img, .blog-prose img')]
    .filter((photo) => {
      const paragraph = photo.closest('p');
      return !photo.closest('a, picture') && photo.hasAttribute('src') &&
        (!paragraph || (paragraph === photo.parentElement && paragraph.childElementCount === 1 && !paragraph.textContent.trim()));
    });
  if (!photos.length) return;
  const observer = new IntersectionObserver((entries) => {
    for (const { target: photo, isIntersecting } of entries) {
      if (!isIntersecting) continue;
      observer.unobserve(photo);
      const wrapper = document.createElement('div');
      wrapper.className = 'article-image-frame';
      if (photo.parentElement.matches('p')) photo.parentElement.replaceWith(wrapper);
      else photo.before(wrapper);
      wrapper.append(photo);
      createRoot(wrapper).render(<ZoomableArticleImage photo={photo} />);
    }
  }, { rootMargin: '260px' });
  photos.forEach((photo) => observer.observe(photo));
}
