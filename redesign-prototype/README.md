# Local portfolio redesign

The prototype builds a static site from the portfolio’s current Hugo templates and content. The English and Russian homepages, archive, article pages, résumé downloads and taxonomy routes use the new presentation. Hugo writes its intermediate output to `.cache/source`. The preview builds into `dist` and is served on loopback.

## Open locally

Use Node 22 or later and a Hugo release compatible with the parent site. The prototype was built with Hugo 0.170.1.

```sh
npm ci
npm run build
npm run preview
```

Open [localhost:4190](http://localhost:4190/). Set `HUGO_BIN` to an executable path if Hugo is outside `PATH`. Run the build again after editing the prototype or the parent site’s content.

## Static hosting

`dist` is the complete static artifact, including the real URLs for archives and individual articles. The default build uses the portfolio’s custom domain for canonical URLs. To test a GitHub Pages project URL or another base path, pass the same environment variable to the build and the preview.

```sh
PORTFOLIO_BASE_URL=https://owner.github.io/repository/ npm run build
PORTFOLIO_BASE_URL=https://owner.github.io/repository/ npm run preview
```

Animate UI powers the navigation highlight, article image zoom, and reading progress. The portrait uses a one-time 2D canvas reveal inspired by [React Bits Halftone Reveal](https://reactbits.dev/c/animations). The card lighting adapts [React Bits Spotlight Card](https://github.com/DavidHDev/react-bits/tree/main/src/content/Components/SpotlightCard). The résumé button uses [React Bits Glare Hover](https://github.com/DavidHDev/react-bits/tree/0835b1161d4562f3993640108bda6b6f351a1fe4/src/content/Animations/GlareHover). The React Bits license is included in `motion/React-Bits-LICENSE.md`. The effects respect reduced motion.

The proof numbers use [React Bits Count Up](https://github.com/DavidHDev/react-bits/tree/1eeb6f105c68b964289d85dabbe84a1d551f3797/src/content/TextAnimations/CountUp), with the original decimal separator in each language. The three featured writeups use a CSS coverflow inspired by [React Bits Prism Carousel](https://pro.reactbits.dev/docs/components/prism-carousel). The other writeups are listed below the carousel in archive order. The contact grid adapts the layered faces of [Glass Icons](https://github.com/DavidHDev/react-bits/tree/1eeb6f105c68b964289d85dabbe84a1d551f3797/src/content/Components/GlassIcons) to native links. The terminal tagline uses a small [Decrypted Text](https://reactbits.dev/text-animations/decrypted-text)-inspired animation.

The sticky navigation mounts the Liquid Glass skill’s GlassSurface as a decorative layer behind the static controls. [Liquid Glass React](https://github.com/rdev/liquid-glass-react) supplies refraction in Chromium. Other browsers receive a translucent, frosted surface.
