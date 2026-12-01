"use client"
/**
 * GlassSurface: a hardened wrapper around `liquid-glass-react` (rdev, MIT, v1.1.1).
 *
 * What it fixes (each one was measured or read from the library source, see references/source-notes.md):
 *  1. In-flow layout. The library renders ~6 sibling layers that all take flow space and
 *     centre themselves with translate(-50%,-50%). Here a hidden ghost copy of the content sizes an
 *     anchor box and the real glass is absolutely centred inside it, so GlassSurface behaves like a
 *     normal inline-block.
 *  2. Stale size. The library measures itself on mount + window resize only. A ResizeObserver on the
 *     ghost remounts the glass when the content size changes.
 *  3. Keyboard / screen readers. `onPress` renders a real <button> inside the glass.
 *  4. SSR + non-Chromium. The library reads `navigator` during render and its refraction only shows in
 *     Chromium. It is imported after mount, Chromium only; everything else gets a CSS-only glass.
 *  5. Reduced motion. Elasticity is forced to 0.
 *  6. Forced white 20px text. The library wraps children in `text-white` + `font: 500 20px/1 system-ui`;
 *     the content wrapper here resets both through --glass-fg / --glass-font.
 *
 * Also needs assets/liquid-glass-utilities.css (the library's Tailwind classes are not generated
 * from node_modules by default).
 */
import { useEffect, useRef, useState, type ComponentType, type CSSProperties, type ReactNode } from "react"

type GlassProps = {
  displacementScale?: number
  blurAmount?: number
  saturation?: number
  aberrationIntensity?: number
  elasticity?: number
}

export type GlassSurfaceProps = {
  children: ReactNode
  /** px. 999 = pill (controls). 24-32 for cards. */
  radius?: number
  /** "10px 18px" for controls, "20px 24px" for cards. Library default is "24px 32px". */
  padding?: string
  /** Renders a real <button> inside the glass. */
  onPress?: () => void
  /** aria-label for icon-only buttons. */
  label?: string
  overLight?: boolean
  mode?: "standard" | "polar" | "prominent" | "shader"
  /** Passed straight to LiquidGlass: displacementScale, blurAmount, saturation, aberrationIntensity, elasticity. */
  glass?: GlassProps
  className?: string
  /** Layout of the anchor box (margin, width, alignSelf...). */
  style?: CSSProperties
}

const buttonReset: CSSProperties = {
  all: "unset",
  cursor: "pointer",
  display: "inline-flex",
  alignItems: "center",
  gap: 8,
  borderRadius: "inherit",
}

const cssGlass = (radius: number, overLight: boolean): CSSProperties => ({
  borderRadius: radius,
  backdropFilter: `blur(${overLight ? 18 : 14}px) saturate(160%)`,
  WebkitBackdropFilter: `blur(${overLight ? 18 : 14}px) saturate(160%)`,
  background: `var(--glass-fallback-fill, ${overLight ? "rgba(255,255,255,.18)" : "rgba(255,255,255,.08)"})`,
  boxShadow:
    "var(--glass-fallback-shadow, inset 0 0 0 .5px rgba(255,255,255,.5), inset 0 1px 3px rgba(255,255,255,.25), 0 12px 40px rgba(0,0,0,.25))",
})

export function GlassSurface({
  children,
  radius = 999,
  padding = "10px 18px",
  onPress,
  label,
  overLight = false,
  mode = "standard",
  glass,
  className,
  style,
}: GlassSurfaceProps) {
  const [Engine, setEngine] = useState<ComponentType<any> | null>(null)
  const [reduced, setReduced] = useState(false)
  const [rev, setRev] = useState(0)
  const ghost = useRef<HTMLDivElement>(null)

  useEffect(() => {
    const mq = window.matchMedia("(prefers-reduced-motion: reduce)")
    const sync = () => setReduced(mq.matches)
    sync()
    mq.addEventListener("change", sync)
    const chromium = !!(navigator as any).userAgentData?.brands?.some((b: { brand: string }) => b.brand === "Chromium")
    let live = true
    if (chromium) import("liquid-glass-react").then((m) => {
      if (live) setEngine(() => m.default)
    }, () => { /* Keep the CSS surface if the engine cannot load. */ })
    return () => {
      live = false
      mq.removeEventListener("change", sync)
    }
  }, [])

  useEffect(() => {
    const el = ghost.current
    if (!el || !Engine) return
    let first = true
    const ro = new ResizeObserver(() => {
      if (first) {
        first = false
        return
      }
      setRev((r) => r + 1)
    })
    ro.observe(el)
    return () => ro.disconnect()
  }, [Engine])

  const content = (
    <div style={{ color: "var(--glass-fg, #fff)", font: "var(--glass-font, 500 15px/1.25 system-ui)" }}>
      {onPress ? (
        <button type="button" aria-label={label} onClick={onPress} style={buttonReset}>
          {children}
        </button>
      ) : (
        children
      )}
    </div>
  )

  return (
    <div className={className} data-glass-renderer={Engine ? "refractive" : "frosted"} style={{ position: "relative", display: "inline-block", ...style }}>
      {/* Ghost: sizes the anchor. Visible as the CSS glass when the library is not active. */}
      <div
        ref={ghost}
        aria-hidden={Engine ? true : undefined}
        style={{
          display: "inline-flex",
          alignItems: "center",
          padding,
          ...(Engine ? { visibility: "hidden", pointerEvents: "none", borderRadius: radius } : cssGlass(radius, overLight)),
        }}
      >
        {content}
      </div>
      {Engine && (
        <Engine
          key={rev}
          {...glass}
          mode={mode}
          overLight={overLight}
          cornerRadius={radius}
          padding={padding}
          elasticity={reduced ? 0 : (glass?.elasticity ?? 0.15)}
          style={{ position: "absolute", top: "50%", left: "50%", width: "max-content" }}
          onClick={onPress ? () => {} : undefined}
        >
          {content}
        </Engine>
      )}
    </div>
  )
}

export default GlassSurface
