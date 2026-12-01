import { ExodeUIEngine } from 'exodeui';

const preset = {
  refraction: .75,
  dispersion: .35,
  surface: 'squircle',
  ior: 1.5,
  lightAngle: -80,
  specular: .82,
  radius: 0,
  opacity: 0,
  saturation: 1,
};

function surface(width, height) {
  const canvas = document.createElement('canvas');
  canvas.width = width;
  canvas.height = height;
  return canvas.getContext('2d', { willReadFrequently: true });
}

function ramp(width, height, coordinate) {
  const ctx = surface(width, height);
  const image = ctx.createImageData(width, height);
  for (let y = 0; y < height; y++) {
    for (let x = 0; x < width; x++) {
      const offset = (y * width + x) * 4;
      const shade = coordinate(x, y);
      image.data.set([shade, shade, shade, 255], offset);
    }
  }
  ctx.putImageData(image, 0, 0);
  return ctx.canvas.toDataURL();
}

async function paint({ width, height, radius, bezel }, backdrop, material) {
  const engine = new ExodeUIEngine();
  const ctx = surface(width, height);
  engine.setLayout('Fill', 'Center');
  engine.load({
    name: 'Portfolio Clear Squircle',
    width,
    height,
    backgroundColor: 'transparent',
    backgroundVisible: false,
    backgroundImage: backdrop,
    animations: [],
    objects: [{
      id: 'glass',
      name: 'Clear Squircle',
      type: 'Shape',
      transform: { x: width / 2, y: height / 2, rotation: 0, scale_x: 1, scale_y: 1 },
      geometry: { type: 'Rectangle', width, height, cornerRadius: radius },
      style: { effects: [{ type: 'BackgroundBlur', variant: 'liquid', bezel, ...preset, ...material }] },
    }],
  });
  // ExodeUI starts loading the ramp on its first render.
  engine.render(ctx, width, height);
  if (backdrop) {
    for (let frame = 0; frame < 60 && ctx.getImageData(0, 0, 1, 1).data[3] === 0; frame++) {
      await new Promise(requestAnimationFrame);
      engine.render(ctx, width, height);
    }
    if (!ctx.getImageData(0, 0, 1, 1).data[3]) throw new Error('ExodeUI did not load the calibration ramp');
  }
  return ctx;
}

export async function makeLens(shape) {
  const { width, height } = shape;
  // Two phases let each pixel use the horizontal ramp with room on both sides.
  const phases = [0, 128];
  const rampX = (x, phase) => (x * 2 + phase) % 256;
  const rampY = (_, y) => y * 4;
  const noLight = { specular: 0 };
  const renders = await Promise.all([
    ...phases.map(phase => paint(shape, ramp(width, height, x => rampX(x, phase)), noLight)),
    paint(shape, ramp(width, height, rampY), noLight),
    paint(shape),
  ]);
  const [x0, x1, vertical] = renders.map(ctx => ctx.getImageData(0, 0, width, height).data);
  const maps = [surface(width, height), surface(width, height), surface(width, height)];
  const fields = maps.map(ctx => ctx.createImageData(width, height));
  const strength = 64;
  let maximum = 0;
  let colorSplit = 0;
  // SVG interprets the two map channels as signed offsets centered at 0.5.
  const encode = delta => 128 + delta * 255 / strength;
  for (let y = 0; y < height; y++) {
    for (let x = 0; x < width; x++) {
      const offset = (y * width + x) * 4;
      const phase = rampX(x, 0) >= 64 && rampX(x, 0) <= 192 ? 0 : 1;
      const base = rampX(x, phases[phase]);
      const input = phase === 0 ? x0 : x1;
      for (let channel = 0; channel < 3; channel++) {
        const dx = (input[offset + channel] - base) / 2;
        const dy = (vertical[offset + channel] - rampY(x, y)) / 4;
        maximum = Math.max(maximum, Math.abs(dx), Math.abs(dy));
        colorSplit = Math.max(colorSplit, Math.abs(input[offset] - input[offset + 2]));
        fields[channel].data.set([encode(dx), encode(dy), 128, 255], offset);
      }
    }
  }
  if (maximum < 2 || maximum > strength / 2 || colorSplit < 1) {
    throw new Error(`ExodeUI produced an invalid lens (shift=${maximum}, dispersion=${colorSplit})`);
  }
  return {
    strength,
    rim: renders[3].canvas.toDataURL(),
    maps: maps.map((ctx, i) => {
      ctx.putImageData(fields[i], 0, 0);
      return ctx.canvas.toDataURL();
    }),
  };
}
