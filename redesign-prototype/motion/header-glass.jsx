import { useLayoutEffect, useState } from 'react';
import { createRoot } from 'react-dom/client';
import GlassSurface from './GlassSurface.tsx';
import './liquid-glass-utilities.css';
import './header-glass.css';

function HeaderGlass({ layer }) {
  const [size, setSize] = useState(() => ({ width: layer.clientWidth, height: layer.clientHeight }));
  useLayoutEffect(() => {
    const observer = new ResizeObserver(([entry]) => {
      const { width, height } = entry.contentRect;
      setSize((current) => current.width === width && current.height === height ? current : { width, height });
    });
    observer.observe(layer);
    return () => observer.disconnect();
  }, [layer]);

  useLayoutEffect(() => {
    // The engine replaces its SVG filter when the measured navbar size changes.
    // Sample the live page once, on the full navbar, instead of inside the warp span.
    const syncRefraction = () => {
      const filter = layer.querySelector('svg filter');
      if (filter) layer.style.setProperty('--header-refraction', `url("#${filter.id}")`);
      else layer.style.removeProperty('--header-refraction');
    };
    const observer = new MutationObserver(syncRefraction);
    observer.observe(layer, { childList: true, subtree: true });
    syncRefraction();
    return () => {
      observer.disconnect();
      layer.style.removeProperty('--header-refraction');
    };
  }, [layer]);

  return (
    <GlassSurface
      className="header-glass-surface"
      radius={20}
      padding="0px"
      mode="prominent"
      style={size}
      glass={{ displacementScale: 54, aberrationIntensity: 1, elasticity: 0 }}
    >
      <span className="header-glass-spacer" style={size} />
    </GlassSurface>
  );
}

export function enhanceHeaderGlass() {
  const layer = document.querySelector('[data-header-glass]');
  if (layer) createRoot(layer).render(<HeaderGlass layer={layer} />);
}
