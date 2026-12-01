import lenses from './exode-glass.generated.json';
import './header-glass.css';

const channelMasks = [
  '1 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 1 0',
  '0 0 0 0 0  0 1 0 0 0  0 0 0 0 0  0 0 0 1 0',
  '0 0 0 0 0  0 0 0 0 0  0 0 1 0 0  0 0 0 1 0',
];

function glassFilter(name, { maps, strength }) {
  // The ExodeUI ray maps remap each colour channel separately for the 0.35 dispersion.
  const channels = maps.map((map, i) => `
    <feImage href="${map}" width="100%" height="100%" preserveAspectRatio="none" result="lens${i}"/>
    <feDisplacementMap in="SourceGraphic" in2="lens${i}" scale="${strength}" xChannelSelector="R" yChannelSelector="G"/>
    <feColorMatrix type="matrix" values="${channelMasks[i]}" result="channel${i}"/>`);
  return `<filter id="exode-glass-${name}" x="0%" y="0%" width="100%" height="100%" color-interpolation-filters="sRGB">
    ${channels.join('')}
    <feBlend in="channel0" in2="channel1" mode="screen" result="redGreen"/>
    <feBlend in="redGreen" in2="channel2" mode="screen"/>
  </filter>`;
}

export function enhanceHeaderGlass() {
  const frame = document.querySelector('.header-frame');
  if (!frame) return;

  for (const [name, { rim }] of Object.entries(lenses)) {
    frame.style.setProperty(`--exode-rim-${name}`, `url("${rim}")`);
  }

  // Safari and Firefox use the same ExodeUI highlight over CSS frost.
  if (!navigator.userAgentData?.brands?.some(({ brand }) => brand === 'Chromium')) return;
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  svg.setAttribute('class', 'glass-defs');
  svg.setAttribute('aria-hidden', 'true');
  svg.innerHTML = `<defs>${Object.entries(lenses).map(([name, lens]) => glassFilter(name, lens)).join('')}</defs>`;
  frame.prepend(svg);
  frame.dataset.exodeRefraction = '';
}
