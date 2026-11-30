export function enhanceWriteupCarousel() {
  const carousel = document.querySelector('[data-writing-carousel]');
  if (!carousel) return;
  const track = carousel.querySelector('.writing-featured-grid');
  const slides = [...track.children];
  const controls = carousel.querySelector('.writing-carousel-controls');
  const previous = controls.querySelector('[data-previous]');
  const next = controls.querySelector('[data-next]');
  const dots = [...controls.querySelectorAll('[data-slide]')];
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  let active = -1;
  let frame = 0;

  function select(index) {
    if (active === index) return;
    active = index;
    previous.setAttribute('aria-disabled', String(index === 0));
    next.setAttribute('aria-disabled', String(index === slides.length - 1));
    dots.forEach((dot, step) => {
      if (step === index) dot.setAttribute('aria-current', 'true');
      else dot.removeAttribute('aria-current');
    });
    slides.forEach((slide, step) => { slide.inert = step !== index; });
  }

  function update() {
    frame = 0;
    const index = slides.reduce((nearest, slide, step) =>
      Math.abs(slide.offsetLeft - track.scrollLeft) < Math.abs(slides[nearest].offsetLeft - track.scrollLeft) ? step : nearest, 0);
    select(index);
  }

  function go(index) {
    const slide = slides[index];
    if (slide) track.scrollTo({ left: slide.offsetLeft, behavior: reduced.matches ? 'instant' : 'smooth' });
  }

  previous.addEventListener('click', () => go(active - 1));
  next.addEventListener('click', () => go(active + 1));
  dots.forEach((dot, index) => dot.addEventListener('click', () => go(index)));
  track.addEventListener('keydown', (event) => {
    if (event.target !== track) return;
    const moves = { ArrowLeft: active - 1, ArrowRight: active + 1, Home: 0, End: slides.length - 1 };
    if (event.key in moves) {
      event.preventDefault();
      go(moves[event.key]);
    }
  });
  track.addEventListener('scroll', () => { if (!frame) frame = requestAnimationFrame(update); }, { passive: true });
  controls.hidden = false;
  update();
}
