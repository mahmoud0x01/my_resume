(() => {
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

  for (const demo of document.querySelectorAll('.ctf-fx')) {
    const controls = demo.querySelector('.ctf-controls');
    const button = controls.querySelector('button');
    const label = button.querySelector('.ctf-control-label');
    const progress = controls.querySelector('progress');
    const wallet = demo.querySelector('.ctf-wallet');
    const amount = wallet?.querySelector('.ctf-wallet-amount strong');
    const beats = [...demo.querySelectorAll('[data-start]')]
      .map(node => ({
        node,
        start: Number(node.dataset.start),
        balance: node.dataset.balance === undefined ? undefined : Number(node.dataset.balance),
      }))
      .sort((previous, next) => previous.start - next.start);

    if (beats.length === 0) continue;

    const duration = beats.at(-1).start + 670;
    const balances = beats.filter(beat => beat.balance !== undefined).map(beat => beat.balance);
    const walletMaximum = Math.max(1, ...balances);
    let frame;
    let activeEntry;
    let walletTransition;

    function displayBalance(value) {
      amount.textContent = Math.round(value);
      wallet.style.setProperty('--ctf-balance', value / walletMaximum);
    }

    function showAll() {
      window.cancelAnimationFrame(frame);
      frame = undefined;
      activeEntry?.removeAttribute('aria-current');
      demo.classList.remove('is-playing');
      for (const { node } of beats) node.classList.remove('is-visible');
      if (wallet) displayBalance(balances.at(-1));
      progress.value = 100;
      label.textContent = button.dataset.replay;
    }

    function play() {
      const start = performance.now();
      let nextBeat = 0;
      activeEntry = undefined;
      walletTransition = undefined;
      if (wallet) displayBalance(balances[0]);
      demo.classList.add('is-playing');
      label.textContent = button.dataset.stop;

      function tick(now) {
        const elapsed = now - start;
        while (nextBeat < beats.length && elapsed >= beats[nextBeat].start) {
          const beat = beats[nextBeat++];
          beat.node.classList.add('is-visible');
          if (beat.balance !== undefined) {
            activeEntry?.removeAttribute('aria-current');
            activeEntry = beat.node;
            activeEntry.setAttribute('aria-current', 'step');
            walletTransition = { from: Number(amount.textContent), to: beat.balance, start: beat.start };
          }
        }
        if (walletTransition) {
          const fraction = Math.min(1, (elapsed - walletTransition.start) / 490);
          const eased = 1 - (1 - fraction) ** 3;
          displayBalance(walletTransition.from + (walletTransition.to - walletTransition.from) * eased);
          if (fraction === 1) walletTransition = undefined;
        }
        progress.value = Math.max(0, Math.min(100, elapsed / duration * 100));
        if (elapsed < duration) frame = window.requestAnimationFrame(tick);
        else showAll();
      }

      tick(start);
    }

    button.addEventListener('click', () => {
      if (frame !== undefined || reducedMotion.matches) showAll();
      else play();
    });
    reducedMotion.addEventListener('change', () => {
      if (reducedMotion.matches && frame !== undefined) showAll();
    });
    if (wallet) displayBalance(balances.at(-1));
    controls.hidden = false;
  }
})();
