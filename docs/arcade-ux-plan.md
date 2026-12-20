# Invader Radar: an arcade-inspired experience

A plan for giving Invader Radar (`index.html`) the feel of the 1978 arcade shooter that Invader's mosaics come from,
without turning a map you use on the street into something harder to read.

## 1. What the arcade game does, and why it works

| Element | What the original does | Why it lands |
|---|---|---|
| **Black field, white sprites, coloured bands** | The monitor was black and white. Strips of coloured film on the glass tinted whatever passed under them: red/magenta across the top (the mystery ship), green across the bottom (the player's cannon, shields and lives). | Colour carries *meaning by zone* rather than decoration. There are very few hues and lots of black. |
| **Hard pixels** | Each sprite is a tiny 1-bit bitmap (about 8×8 to 16×8). It has no anti-aliasing and no rounded corners. | Shapes read instantly, even small. |
| **Two-frame "march"** | Every invader swaps between two poses (legs in and out) with each step of the formation. | The whole screen breathes at once. It feels alive while costing almost nothing. |
| **Stepped motion** | The formation moves in discrete jumps, not smooth glides. When it reaches the edge, the whole formation drops one row. | The motion feels mechanical and deliberate. |
| **Tempo rises as the formation thins** | Fewer invaders means faster steps. A four-note descending bass loop speeds up with them. | Tension builds out of your own progress. The famous rising heartbeat was an accident of the hardware. |
| **Explosions** | A hit invader becomes a short-lived starburst sprite (a few frames), then disappears. The player's cannon flickers between two wreck frames. | The feedback is immediate and lasts about a quarter of a second, so it never blocks you. |
| **Mystery ship** | A saucer crosses the top band now and then, with a warbling siren. Hitting it shows a points value in its place. | It's a rare, optional bonus that you notice by sound before sight. |
| **Eroding shields** | Bunkers lose pixels where they're hit. | Damage shows as a visible, lasting change in state. |
| **HUD** | A top header with `SCORE<1>  HI-SCORE  SCORE<2>` in a blocky monospaced font. A ground line, lives as tiny cannon icons and `CREDIT 00` at the bottom. | Everything that matters is always visible, all in one typeface and all uppercase. |
| **Attract mode** | Text types itself out one letter at a time. A "score advance table" introduces each sprite and its points value. Then a demo plays. | It teaches the rules without a single paragraph. |
| **CRT glass** | Phosphor glow, faint scanlines, slight bloom on bright pixels. | Warmth. The bright pixels feel like light, not ink. |

## 2. How that maps onto the app

The app already has the raw material:

- **Pixel font**: Silkscreen as `--pixel`.
- **Hand-drawn 11×8 sprite**: `GLYPH`, plus damaged, destroyed, hidden and unknown variants in `GLYPHS`.
- **Points per invader**: `v.pts`.
- **Statuses**: `S_NAME` / `S_COLOR`.
- **A "flash" action**: `setFlashed`.
- **A walk-past detector**: `showPassby`.
- **Turn-by-turn navigation**: `renderNav`.
- **An intro**: `showIntro`.

The game's ideas translate like this:

| Arcade idea | In Invader Radar |
|---|---|
| Score | Points of everything you've flashed (sum of `v.pts`) |
| Hi-score | Your best single day (or best route). This is stored locally next to the flashed list. |
| Wave / formation | A city: the invaders left to flash in it |
| Formation speeds up as it thins | The march tempo of a city's sprites, plus the nav heartbeat, rise as you near the end |
| Shooting an invader | **Mark as flashed** |
| Mystery ship | The "you're walking past one" banner: rare, sudden, worth a detour |
| Eroding shields | The damaged/destroyed glyphs already do this. Keep them and lean in. |
| Lives | Not used. There's no failure state in the app, so don't invent one. |
| Attract mode + score table | The first-run intro and the legend |
| Coloured film bands | **Pink** for targets and actions (the top band). **Green** for "you" and "done" (the bottom band: flashed ticks, your progress, the ground line). **White** for neutral. |

## 3. Guard-rails

1. **It's a map first.** Keep map labels, roads and the route line legible. Arcade styling goes on the *chrome* and the *sprites*, never as an overlay on the map tiles. Don't put scanlines over the map.
2. **Direct manipulation stays smooth.** Dragging the sheet or drawer, panning, and pinch keep their current smooth easing. Use stepped motion (`steps()`) only for decorative or state-change moments: sprite frames, popups, typewriter text and blinking cursors.
3. **Opt-in noise.** Sound is off by default. Every animation has a `prefers-reduced-motion` fallback (the app already has two such blocks at lines 382 and 457; extend them).
4. **Own the art.** Take inspiration from the genre's conventions, not its assets.
   - Draw the second march frame for the app's own `GLYPH`.
   - Synthesise every sound in WebAudio.
   - Don't use the arcade's actual sprites, sound samples, logo or name.
5. **Readable body text.** Silkscreen is for headings, numbers, IDs, labels and buttons. Hints, help text and long copy stay in the system font.
6. **Battery.** Sprite animation runs at about 1–2 Hz, pauses when the page is hidden, and stops below the zoom level where individual sprites show.

## 4. The plan, in phases

Each phase can ship on its own and gets a version bump (`APP_VERSION`) and a "What's new" entry.

### Phase 1: Arcade theme tokens (foundation)

- Add an **Arcade** appearance option to the settings sheet, next to the map-style segment. Ship it opt-in. Once it has settled, decide whether it becomes the default for dark mode.
- New token set under `:root[data-theme=arcade]`:
  - `--canvas:#000`, `--bg:#0a0a0a`, `--raised:#141414`
  - `--ink:#f4f4f4` (phosphor white), `--ink-2:#8c8c8c`
  - `--pink:#ff44e9` stays as the top-band accent. Add `--phosphor-green:#3dff6e` for the bottom band.
  - `--line:rgba(255,255,255,.14)`. No soft drop shadows: replace `--shadow` with a 1px hard outline.
  - `--r-sm/md/lg: 0–4px`. Corners become square or *stepped*: a `clip-path` polygon that knocks one pixel off each corner, like a sprite.
- Typography:
  - Silkscreen, uppercase, with `letter-spacing:.06em`, for sheet titles (`.sh-head h2`), buttons, chips, `.sect` headers, distances, counts and the progress number.
  - Keep `--ui` for `.hint`, `.small` and paragraphs.
- Buttons:
  - The primary button is black with a 2px pink border and pink text. When pressed it inverts (pink fill, black text) and drops 2px, with no easing.
  - The ghost button is white text with a 1px white border.
- Pixel glow: `text-shadow:0 0 4px currentColor` on Silkscreen text in the arcade theme only.
- Map: in the arcade theme, default to the `dark` basemap. Restyle the paint properties: background `#000`, water a very dark green, roads `#1c1c1c`. Recolour the route line to `--phosphor-green` with a black casing.

### Phase 2: Living sprites (the march)

- Draw a **second frame** for each glyph in `GLYPHS`: the same body with the legs and arms swapped. Add `GLYPHS_B` next to `GLYPHS` (`index.html:798`).
- `addSprites()` (`index.html:851`) registers `inv-{s}-{f}-a` and `inv-{s}-{f}-b`.
- A single global `march` timer flips the `inv` layer's `icon-image` between `…-a` and `…-b` with `map.setLayoutProperty`. Every sprite on screen steps together, like the formation.
  - Only run it at zoom ≥ 13, while the page is visible and without reduced motion.
  - Destroyed (`s=2`) and flashed sprites **don't** march. They're "dead", which makes what's left stand out.
- **Tempo from progress:** the interval is `lerp(900ms, 350ms, flashedInCity / flashableInCity)` for the city in view. Finishing a city literally speeds it up.
- Animate the sheet header sprite (`.sh-head canvas`) and the search results icons (`.row .ico`) on the same tick.
- Cluster badges (`.cl`):
  - Square with stepped corners, black fill, pink Silkscreen count, and a 2px white pixel border instead of the soft ring.
  - `.mostly-gone` clusters turn grey and stop.

### Phase 3: Hit feedback (the big payoff)

- **Mark as flashed** (`openInvader` → `setFlashed`, `index.html:1000/1110`):
  1. The sheet's sprite swaps to an original 3-frame **pixel explosion** over about 240 ms, using `steps(3)`.
  2. A **score popup** (`+30`) in pink Silkscreen rises 12px, holds, and vanishes after 600 ms, also stepped.
  3. The map marker gets the same explosion through a short-lived DOM marker at its coordinates, then the layer redraws with the flashed sprite.
  4. A 30 ms vibration where supported (`navigator.vibrate`; it's a no-op on iOS).
  5. If sound is on (Phase 5), a short noise burst.

  Unmarking just reverts quietly, with no fanfare.
- **City cleared:** when the last flashable invader in a city is flashed, a full-width banner types out `CITY CLEARED` and then `<CITY> 100%`, with a 2-frame screen-edge flash in green. It's dismissible and shows once per city.
- **Toasts** (`toast()`, `index.html:971`): Silkscreen, uppercase, typed out at about 25 ms per character with a blinking block cursor. Under reduced motion they appear instantly.
- **Walk-past banner** (`showPassby`, `index.html:2543`) becomes the **mystery ship**. It slides in from the side along the top band in pink, with a stepped slide (`steps(8)`) and its own warble tone (Phase 5). Flashing from it shows the points like the saucer's mystery score.

### Phase 4: HUD and attract mode

- **Score header in the drawer** (`openDrawer`, `index.html:1380`) and the settings progress block (`index.html:1302`):
  ```
  SCORE        HI-SCORE
  04 310       00 870
  ```
  - `SCORE` is the sum of points flashed, and `HI-SCORE` is your best day.
  - Below the header goes a pink progress bar made of 4px pixel blocks instead of a smooth bar, then a green **ground line**.
  - Count digits up on open (stepped, about 400 ms).
- **Intro as attract mode** (`showIntro`, `index.html:2841`):
  - Page 1 types out `INVADER RADAR`, with a blinking cursor.
  - The legend page becomes a **score advance table**: each status sprite (marching), then `= OK`, `= DAMAGED`, `= DESTROYED`, `= HIDDEN`, `= ?`, typed one row at a time.
  - The points chips (`PT_KEYS`) can reuse the same table layout: sprite `= 10 PTS`, `= 20 PTS` and so on.
  - Keep the existing spotlight page for the buttons. It's functional, not decorative.
- **Settings legend** (`.legend`, `index.html:1328`) gets the same score-table layout.
- **Empty states**, for example nothing nearby (`openNearby`):
  - Text such as `NO INVADERS IN RANGE`, followed by the one real action (widen the distance).
  - Use `GAME OVER`-style typing only where nothing is wrong. Never use it for errors. Errors keep plain, helpful copy.

### Phase 5: Sound (opt-in) and haptics

- Add a new setting, **Arcade sounds**, off by default. Store it in `prefs`.
- Build one `AudioContext`, unlocked on the first tap (iOS requires a user gesture). All sounds are synthesised with oscillators and noise buffers, with no audio files:
  - **Flash:** a 120 ms white-noise burst through a falling low-pass filter.
  - **Mystery ship / walk-past:** a square wave with a fast vibrato (LFO about 8 Hz) for 1.2 s.
  - **City cleared:** a rising four-note square-wave arpeggio.
  - **Proximity heartbeat during navigation** (`navTick`, `index.html:2650`): a four-note descending bass pulse. Its tempo is mapped to the distance to the next stop, so it's slow at 300 m and fast at 20 m. This is the arcade's march-speed-up turned into a hot/cold signal. It's opt-in separately, because it plays continuously. It ducks under spoken directions (`speakTransitStep`).
- Haptics: short pulses mirror the heartbeat on Android when sound is muted.

### Phase 6: CRT polish (optional, last)

- Scanlines: a `repeating-linear-gradient` at 3px pitch and 6% opacity on **panels only** (`#sheet`, `#drawer`, the modal), never on the map.
- Bloom: the Phase 1 glow, a touch stronger on pink.
- Boot flicker: when the app opens in the arcade theme, the UI fades in with a 2-frame opacity flicker (about 120 ms). It's skipped under reduced motion.
- Optional pixel-art loading state: a single sprite marching across the dock while `invaders.json` loads, instead of a spinner. Show it only if the load takes over 1 s.

## 5. Touch points in `index.html`

| Area | Where |
|---|---|
| Tokens / theme switch | `:root` at line 82, dark block at line 101, settings segment around line 1287 |
| Sprites and second frame | `GLYPH`/`GLYPHS`/`drawInvader` (lines 794–826), `addSprites` (851), `addLayers` symbol layer (881) |
| Clusters | `.cl` CSS (308), `updateClusters` (906) |
| Flash feedback | `setFlashed` (1000), `openInvader` (1083) |
| Toasts | `#toast` CSS (214), `toast()` (971) |
| Walk-past banner | CSS (408), `showPassby` (2543) |
| Navigation heartbeat | `navTick` (2650), `alertUser` (2505) |
| HUD / progress | `openSettings` (1284), `openDrawer` (1380) |
| Intro / legend | `showIntro` (2841), `.legend` |
| Reduced motion | lines 382 and 457 |
| Map paint | `STYLES` (784), layer paints in `addLayers` |

`invaders.html` is the older standalone version. Leave it as it is unless we decide to retire it.

## 6. Open decisions

1. **Theme default:** keep Arcade as an opt-in theme, make it the dark-mode default, or make it the only look? I recommend opt-in first.
2. **Hi-score definition:** best day, best route, or best city percentage?
3. **Heartbeat during navigation:** is it worth shipping at all, or does it compete with spoken directions too much? I recommend shipping it behind its own toggle and trying it on a real walk.
4. **Sprite march at low zoom:** is it OK to stop entirely below zoom 13, or keep a slower pulse on the cluster badges?

## 7. Verifying each phase

- Run headless Chromium screenshots at 390×844 (iPhone) and 1280×800 in light, dark and arcade, before and after each phase.
- Contrast check on every token pair in the arcade theme (Silkscreen at small sizes needs ≥ 7:1 to stay legible).
- With reduced motion emulated, confirm that nothing marches, types or flickers.
- Measure CPU with the march timer running at zoom 15 over Paris (about 1,500 sprites). Target: no frame drops while panning.
