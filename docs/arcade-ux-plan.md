# Invader Radar: subtle arcade touches

Invader Radar is a companion to the Flash Invaders app, a treasure map. People open it, find the next mosaic and switch back
to Flash Invaders to flash it. Scoring, sound and celebration all happen there. So this plan doesn't make the app a game.
It borrows a few details from the 1978 arcade original, so the map *feels* like it belongs to the same world.

## The test for every change

- **Glanceable first.** Each change has to keep the map, the sheet and the buttons at least as quick to read and use as today.
- **Mostly invisible.** Someone using the app for a week should notice it feels nicer, not that it changed.
- **No new modes, settings or sounds.** The current light and dark themes and pink accent stay.
- **Fast and calm.** Each touch is either cheap to draw or happens once, in response to a tap.
- **Reduced motion respected.** Every animation stops under `prefers-reduced-motion`.

## What to borrow from the arcade, and what to leave

| Borrow (subtly) | Leave out |
|---|---|
| Hard pixel edges on small things | Black CRT screen, scanlines, glow |
| Two-frame sprite "breathing" | A formation that speeds up |
| Movement in small steps, for tiny moments | Stepped motion for sheets, drawers or panning |
| Short pixel "pop" when a sprite changes | Explosions, score popups, banners |
| Blocky pixel numbers | Score, hi-score, lives, "CITY CLEARED" |
| Text that appears in a quick blink | Typewriter intros, attract mode, sound |

## The changes

### 1. Sprites that gently breathe

- Draw a second frame for the app's own `GLYPH` (`index.html:794`), with the legs and arms swapped.
- In the open invader sheet (`.sh-head canvas`), the sprite swaps frames about once a second.
- **On the map, only the selected invader breathes.** A thousand sprites moving at once would be noise on a map you're trying to read.
- Flashed, destroyed and hidden invaders stay still. Only what's left to find feels alive.

### 2. Pixel corners on small things

- Cluster badges (`.cl`, `index.html:308`) change from circles to small squares with one pixel clipped off each corner, like a sprite's outline. The colours stay as they are.
- Do the same for the chips (`.chip`), the points filter (`.ptchips`) and the route stop markers (`.stopm`).
- Sheets, the drawer, buttons and the search bar keep their current rounded corners. They're the comfortable, touchable surfaces.

### 3. A pixel block progress bar

- The "flashed" progress bar in settings (`index.html:1302`) is drawn as a row of small square blocks, filling left to right, instead of a smooth bar.
- When the sheet opens, the blocks fill in a few quick steps (`steps(6)`, about 300 ms).

### 4. A pixel "pop" on Mark as flashed

- Tapping **Mark as flashed** gives a two-frame pop on the sprite in the sheet, about 160 ms long: a quick pixel burst, then the faded flashed sprite with its green tick.
- The map marker just switches, as now.
- Unmarking switches back with no effect.
- This is the app's only "reward", and it stays small: the real one happens in Flash Invaders.

### 5. Stepped micro-motion

Use `steps()` timing, as the arcade's jerky motion did, but only for movements of a few pixels, where it reads as a crisp pixel snap rather than lag:

- The selected-marker ring appearing (`sel-ring`).
- The toast (`#toast`) dropping in: 3 steps instead of a smooth slide.
- The arrows in the Nearby list (`.near .arrow`) turning in 8 steps when the compass heading updates. This also stops them wobbling.
- Button press: a 1px nudge down, with no easing.

Leave smooth easing on everything the finger drags: the sheet, the drawer, the map.

### 6. Numbers in pixel type

The app already uses Silkscreen for invader IDs. Extend it, with tabular figures, to:

- Distances in Nearby (`.near .d`).
- Result counts (`.row .n`).
- The cluster badge counts.
- The progress number.
- The navigation distance (`.nav-dist`).

Headings, buttons and body text stay in the system font.

### 7. A tiny loading invader

If `invaders.json` takes longer than about a second to load, show a single sprite stepping across the dock instead of a spinner. Don't show anything for fast loads.

### 8. A blinking cursor in the empty search bar

The search placeholder gets a blinking block cursor, like the arcade's text prompt. It disappears as soon as you type.

## Order

Changes 1 to 3 give the strongest feel for the least risk. Then 6, 4 and 5. Changes 7 and 8 are optional.
Bump `APP_VERSION` with the release, and add one line to "What's new" ("A few pixel touches").

## Checking it

- Take before and after screenshots at 390×844 and 1280×800, in light and dark, and compare them side by side. The changes should look like the same app.
- With reduced motion emulated, confirm nothing breathes, pops or blinks.
- Check panning over Paris at zoom 15 still runs smoothly. The new cluster badge shape must not slow it.
