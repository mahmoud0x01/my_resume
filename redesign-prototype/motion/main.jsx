import { useEffect, useRef, useState } from 'react';
import { createRoot } from 'react-dom/client';
import { ArrowDownToLine } from 'lucide-react';
import { Highlight, HighlightItem } from '@animate-ui/react/primitives/effects/highlight';
import { ScrollProgress, ScrollProgressProvider, useScrollProgress } from '@animate-ui/react/primitives/scroll-progress';
import { useMotionValueEvent, useReducedMotion } from 'motion/react';
import Spotlight from './Spotlight.jsx';
import GlareHover from './vendor/GlareHover.jsx';
import { enhanceArticleImages, revealCardRows, revealPortrait } from './enhancements.jsx';
import { animateProofCounts, decryptTagline } from './ReactBits.jsx';
import '@fontsource-variable/manrope';
import '@fontsource-variable/onest';
import '@fontsource/ibm-plex-mono/latin-400.css';
import '@fontsource/ibm-plex-mono/cyrillic-400.css';
import { blurReveal, dotField, linkHeadings, magnetize, trackContents } from './reading.jsx';
import './site.css';
import { enhanceHeaderGlass } from './header-glass.js';
import { enhanceWriteupCarousel } from './writeups.js';
import './reading.css';
import './writeups.css';

function SectionLinks({ links }) {
  const home = document.body.classList.contains('portfolio-home');
  const reducedMotion = useReducedMotion();
  const [current, setCurrent] = useState(home ? null : 'writing');
  const [pointed, setPointed] = useState(null);
  const [focused, setFocused] = useState(null);

  useEffect(() => {
    if (!home) return;
    const sections = links.map(({ id }) => document.getElementById(id)).filter(Boolean)
      .sort((a, b) => a.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING ? -1 : 1);
    let frame = 0;
    const locate = () => {
      frame = 0;
      const edge = Math.min(255, innerHeight * 0.32);
      setCurrent(sections.findLast((section) => section.getBoundingClientRect().top < edge)?.id ?? null);
    };
    const schedule = () => { if (!frame) frame = requestAnimationFrame(locate); };
    locate();
    window.addEventListener('scroll', schedule, { passive: true });
    window.addEventListener('resize', schedule, { passive: true });
    return () => {
      window.removeEventListener('scroll', schedule);
      window.removeEventListener('resize', schedule);
      cancelAnimationFrame(frame);
    };
  }, [home, links]);

  useEffect(() => {
    for (const link of document.querySelectorAll('.mobile-navigation nav a')) {
      if (link.hash.slice(1) === current) link.setAttribute('aria-current', 'location');
      else link.removeAttribute('aria-current');
    }
  }, [current]);

  return (
    <Highlight mode="parent" containerClassName="nav-rail" controlledItems value={focused ?? pointed ?? current} className="nav-highlight" exitDelay={100}
      transition={reducedMotion ? { duration: 0 } : { type: 'spring', stiffness: 440, damping: 36 }}>
      {links.map(({ href, id, label }) => (
        <HighlightItem key={id} value={id} asChild>
          <a href={href} aria-current={id === current ? 'location' : undefined}
            onPointerEnter={(event) => { if (event.pointerType !== 'touch') setPointed(id); }}
            onPointerLeave={() => setPointed(null)}
            onFocus={(event) => { if (event.currentTarget.matches(':focus-visible')) setFocused(id); }}
            onBlur={() => setFocused(null)}>{label}</a>
        </HighlightItem>
      ))}
    </Highlight>
  );
}

enhanceHeaderGlass();
const nav = document.querySelector('[data-nav-links]');
if (nav) {
  const links = [...nav.querySelectorAll('a')].map((link) => ({ href: link.getAttribute('href'), id: link.hash.slice(1), label: link.textContent }));
  createRoot(nav).render(<SectionLinks links={links} />);
}

const cards = [...document.querySelectorAll('[data-spotlight]')];
if (cards.length) createRoot(document.createDocumentFragment()).render(<Spotlight cards={cards} />);

function ReadingProgress({ label }) {
  const { progress } = useScrollProgress();
  const bar = useRef(null);
  useMotionValueEvent(progress, 'change', (value) => {
    bar.current?.setAttribute('aria-valuenow', String(Math.round(value * 100)));
  });
  return <ScrollProgress ref={bar} id="scroll-progress-bar" className="progress-bar" mode="scaleX"
    role="progressbar" aria-label={label} aria-valuemin={0} aria-valuemax={100} aria-valuenow={0} />;
}

const progress = document.querySelector('.blog-progress');
if (progress) {
  const label = progress.getAttribute('aria-label');
  createRoot(progress).render(<ScrollProgressProvider global><ReadingProgress label={label} /></ScrollProgressProvider>);
}

const allowMotion = matchMedia('(prefers-reduced-motion: no-preference)');
if (allowMotion.matches) {
  revealPortrait(allowMotion);
  revealCardRows(allowMotion);
  animateProofCounts();
  decryptTagline(allowMotion);
  blurReveal('.recruiter-section-heading h2, .contact-card h2', allowMotion);
  magnetize('.hero-action-secondary, .contact-link-primary');
  const glare = document.querySelector('[data-glare-action]');
  const link = glare?.querySelector('a');
  if (link) {
    const href = link.getAttribute('href');
    const label = link.textContent;
    createRoot(glare).render(
      <GlareHover glareOpacity={0.38} transitionDuration={580} rimGlint={false} className="cv-glare" glareAngle={-34}>
        <a className="hero-action hero-action-primary" href={href} download>
          <ArrowDownToLine size={17} strokeWidth={1.7} aria-hidden="true" />{label}
        </a>
      </GlareHover>
    );
  }
}

enhanceArticleImages();
dotField('.hero-stage');
enhanceWriteupCarousel();
linkHeadings();
trackContents();

const themeButton = document.querySelector('[data-theme-button]');
const page = document.documentElement;
const preference = matchMedia('(prefers-color-scheme: dark)');
const updateTheme = (dark) => {
  page.dataset.theme = dark ? 'dark' : 'light';
  themeButton?.setAttribute('aria-pressed', String(dark));
};
const storedTheme = () => { try { return localStorage.getItem('pref-theme'); } catch { return null; } };
updateTheme(page.dataset.theme === 'dark');
preference.addEventListener('change', (event) => { if (!storedTheme()) updateTheme(event.matches); });
themeButton?.addEventListener('click', () => {
  const dark = page.dataset.theme !== 'dark';
  updateTheme(dark);
  try { localStorage.setItem('pref-theme', page.dataset.theme); } catch { /* Private storage can be unavailable. */ }
});

const mobileNav = document.querySelector('.mobile-navigation');
mobileNav?.addEventListener('click', (event) => { if (event.target.closest('a')) mobileNav.open = false; });
document.addEventListener('click', (event) => { if (mobileNav?.open && !mobileNav.contains(event.target)) mobileNav.open = false; });
document.addEventListener('keydown', (event) => {
  if (event.key === 'Escape' && mobileNav?.open) {
    mobileNav.open = false;
    mobileNav.querySelector('summary').focus();
  }
});

const backToTop = document.querySelector('#topScroll');
if (backToTop) {
  const update = () => { backToTop.dataset.visible = String(window.scrollY > 500); };
  window.addEventListener('scroll', update, { passive: true });
  backToTop.addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'auto' }));
  update();
}

const readTime = document.getElementById('readingTime');
if (readTime) {
  const words = document.querySelector('.blog-prose').innerText.trim().split(/\s+/);
  readTime.textContent = `${Math.ceil(words.length / 225)} ${readTime.textContent.trim()}`;
}
