export function enhanceWriteupCarousel() {
  const carousel = document.querySelector('[data-writing-carousel]');
  if (!carousel) return;
  const track = carousel.querySelector('.writing-featured-grid');
  const slides = [...track.children];
  const media = slides.map((slide) => slide.querySelector('.writing-card-media'));
  if (slides.length !== 3 || media.some((cover) => !cover)) return;

  const controls = carousel.querySelector('.writing-carousel-controls');
  const dots = [...controls.querySelectorAll('[data-slide]')];
  const status = carousel.querySelector('[data-writing-status]');
  const stage = document.createElement('div');
  stage.className = 'writing-prism';
  const covers = media.map((cover, index) => {
    const button = document.createElement('button');
    const image = cover.querySelector('img');
    if (image) image.draggable = false;
    button.className = 'writing-prism-cover';
    button.type = 'button';
    button.setAttribute('aria-label', dots[index].getAttribute('aria-label'));
    button.setAttribute('aria-controls', track.id);
    button.addEventListener('click', () => select(index));
    button.append(cover);
    stage.append(button);
    return button;
  });
  track.before(stage, controls);
  carousel.dataset.prism = 'ready';
  controls.hidden = false;

  let active = -1;
  function select(index) {
    const next = (index + slides.length) % slides.length;
    if (next === active) return;
    if (active >= 0) stage.dataset.changed = '';
    active = next;
    stage.dataset.tone = String(active);
    slides.forEach((slide, step) => {
      const current = step === active;
      const cover = covers[step];
      const offset = (step - active + slides.length) % slides.length;
      cover.dataset.position = ['center', 'right', 'left'][offset];
      cover.setAttribute('aria-disabled', String(current));
      if (current) dots[step].setAttribute('aria-current', 'true');
      else dots[step].removeAttribute('aria-current');
      slide.inert = !current;
      slide.toggleAttribute('data-current', current);
    });
    if ('changed' in stage.dataset) status.textContent = `${dots[active].getAttribute('aria-label')} (${active + 1} / ${slides.length})`;
  }

  controls.querySelector('[data-previous]').addEventListener('click', () => select(active - 1));
  controls.querySelector('[data-next]').addEventListener('click', () => select(active + 1));
  dots.forEach((dot, index) => dot.addEventListener('click', () => select(index)));
  carousel.addEventListener('keydown', (event) => {
    if (!stage.contains(event.target) && !controls.contains(event.target)) return;
    const moves = { ArrowLeft: active - 1, ArrowRight: active + 1, Home: 0, End: slides.length - 1 };
    if (event.key in moves) {
      event.preventDefault();
      select(moves[event.key]);
    }
  });

  let start;
  let ignoreClickUntil = 0;
  stage.addEventListener('pointerdown', (event) => {
    if (event.isPrimary && event.button === 0) start = { id: event.pointerId, x: event.clientX, y: event.clientY };
  });
  stage.addEventListener('pointercancel', () => { start = undefined; });
  stage.addEventListener('pointerup', (event) => {
    if (start?.id !== event.pointerId) return;
    const x = event.clientX - start.x;
    const y = event.clientY - start.y;
    start = undefined;
    if (Math.abs(x) < 38 || Math.abs(x) < Math.abs(y) * 1.3) return;
    ignoreClickUntil = performance.now() + 300;
    select(active + (x < 0 ? 1 : -1));
  });
  stage.addEventListener('click', (event) => {
    if (event.detail && performance.now() < ignoreClickUntil) event.stopPropagation();
  }, true);

  select(0);
}
