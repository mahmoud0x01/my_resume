(() => {
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

  for (const trace of document.querySelectorAll('.ctf-fx')) {
    const controls = trace.querySelector('.ctf-controls');
    const button = controls.querySelector('button');
    const progress = controls.querySelector('progress');
    const steps = [...trace.querySelectorAll('.ctf-step')];
    let timer;
    let visibleSteps = 0;

    function showAll() {
      window.clearTimeout(timer);
      timer = undefined;
      trace.classList.remove('is-playing');
      for (const step of steps) step.classList.remove('is-revealed');
      progress.value = steps.length;
      button.textContent = button.dataset.replay;
    }

    function revealNext() {
      steps[visibleSteps].classList.add('is-revealed');
      visibleSteps += 1;
      progress.value = visibleSteps;
      if (visibleSteps < steps.length) {
        timer = window.setTimeout(revealNext, 850);
      } else {
        timer = window.setTimeout(showAll, 280);
      }
    }

    button.addEventListener('click', () => {
      if (timer !== undefined) {
        showAll();
        return;
      }

      visibleSteps = 0;
      trace.classList.add('is-playing');
      button.textContent = button.dataset.stop;
      revealNext();
    });

    reducedMotion.addEventListener('change', () => {
      if (reducedMotion.matches && timer !== undefined) showAll();
    });
    controls.hidden = steps.length === 0;
  }
})();
