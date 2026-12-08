# Portfolio: working notes

Personal portfolio for Shaan Merchant. Astro 7 static site, deployed on Vercel. Every push to `main` redeploys the live site in about a minute. Shaan prefers changes pushed straight to `main` once approved, no PRs.

## Layout

- `src/data/site.js`: name, tagline, contact links, resume path.
- `src/data/projects.js`: every project. Fields: `slug`, `title`, `org`, `nda`, `ndaNote`, `summary`, `card`, `timeline`, `tags`, `sections` (`{label, text}`), `media`, `links`. Array order is display order.
- `src/pages/index.astro`: hero (typed tagline), About, Highlights, Projects grid, contact.
- `src/pages/projects/[slug].astro`: project detail page. `projects/index.astro`: grid of all projects.
- `src/pages/resume.astro`, PDF at `public/files/Shaan-Merchant-Resume.pdf` (replace the file, same name).
- `src/layouts/Base.astro`: head, nav, footer, Vercel Web Analytics script (`/_vercel/insights/script.js`, enabled in the Vercel dashboard).
- `src/styles/global.css`: all styles.

## Design system

- Fonts: Geist Mono for body (`--font`), IBM Plex Sans for headings (`--font-head`).
- Accent: navy `#1f3a93` (light), `#8fa8ff` (dark mode).
- Highlights timeline is styled as a PCB: navy mask `#13285e`, hole `#0a1638`, copper `#c98a4b`, silkscreen `#eef1f8`, TP labels, green LEDs on "Present" entries, silkscreen line art, J1 contact header.

## Project card thumbnails

NDA projects use generated SVG cards instead of photos. Style: 800x500, gradient `#1a3373` to `#0f2150`, copper mounting holes in the four corners, silkscreen strokes, monospace footer caption.

Generators live in `tools/thumbnails/` and write the SVG to the path given:

```sh
python3 tools/thumbnails/gimbal.py public/images/gimbal-card.svg          # angled 3D view, big disc motors
python3 tools/thumbnails/drone-payload.py public/images/drone-payload-card.svg  # angled hexacopter, M1 to M6, payload below
python3 tools/thumbnails/can.py public/images/can-card.svg                # FC chip, GPS, 6 ESCs on CAN_H / CAN_L bus
python3 tools/thumbnails/daignose.py public/images/daignose-card.svg a   # model accuracy bars (b: features, neural net, risk gauge)
node tools/thumbnails/render.cjs "$PWD/public/images/can-card.svg" /tmp/can.png  # PNG preview (needs playwright)
```

`drone-payload.py` and `gimbal.py` also take an optional frame time `t` in [0,1) as a second argument (props spin, gimbal sways). The card videos `public/videos/drone-payload-card.mp4` and `gimbal-card.mp4` are 60 frames (t = i/60) rendered to PNG and encoded at 30 fps with ffmpeg.

The angled ones use a small 3D projection (`P(x,y,z)` with `YAW`/`PIT`) and draw shapes back to front.

## Content rules

- Projects with `nda: true` must not gain any detail beyond what is already in `projects.js`. Ask Shaan before adding anything to them.
- Keep the technical keywords and tags; Shaan likes them.
- Writing style: use commas rather than dashes.

## Workflow

```sh
npm install
npm run dev     # http://localhost:4321
npm run build   # dist/
git push origin main   # deploys
```
