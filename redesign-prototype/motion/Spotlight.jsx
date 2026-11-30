import { useEffect } from 'react';

// Adapted from React Bits Spotlight Card by David Haz. See React-Bits-LICENSE.md.
// The host remains Hugo HTML so its native links work before the motion loads.
export default function Spotlight({ cards }) {
  useEffect(() => {
    const input = matchMedia('(hover: hover) and (pointer: fine) and (prefers-reduced-motion: no-preference)');
    const bindings = cards.map((card) => {
      const move = (event) => {
        if (!input.matches || event.pointerType === 'touch') return;
        const { left, top } = card.getBoundingClientRect();
        card.style.setProperty('--spotlight-x', `${event.clientX - left}px`);
        card.style.setProperty('--spotlight-y', `${event.clientY - top}px`);
        card.dataset.spotlight = 'active';
      };
      const leave = () => { card.dataset.spotlight = ''; };
      card.addEventListener('pointermove', move, { passive: true });
      card.addEventListener('pointerleave', leave);
      return () => {
        card.removeEventListener('pointermove', move);
        card.removeEventListener('pointerleave', leave);
      };
    });
    return () => bindings.forEach((unbind) => unbind());
  }, [cards]);
  return null;
}
