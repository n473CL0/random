# Changelog

Everything that changed in Invader Radar since [lfairclo's version 2.8.0](https://github.com/lfairclo/random) (12 December 2026), newest first.

## 2.12.0 (29 December 2026)

### Added
- **Driving.** Choose Walk or Drive in Routes. Driving routes are planned around parking: drive to a spot, walk to the invaders close by, walk back to the car, drive on. It works for suggested routes (which cover bigger areas by car), generated ones and ones you pick yourself, and saved routes remember it.
  - Times allow 5 minutes to park each time. They don't know about traffic.
  - Directions switch between car and foot. Tap **Parked** and they take you the rest of the way on foot. A car marker shows where you left it.
  - Walk-past alerts stay quiet while you're at the wheel.
- "Drive" in Open in Maps. The Directions button on an invader opens driving directions while Drive is chosen.

### Changed
- "Public transport" in Open in Maps is now called "Transit", so all four choices fit.

### Fixed
- Directions no longer re-plan on long straight roads when you haven't left the route.
- The voice no longer says "In 10 metres, arrive at…" when you're already there.
## 2.11.1 (29 December 2026)

### Changed
- **Every route starts at its first invader**: suggested ones, ones you make and ones you pick. Loops finish there too. When you tap Start, directions still lead you there from where you are.
- "Near me" still looks for invaders around you and leaves time to get to the first one. The time shown on the route starts at that invader.
- Saved routes that began where you were, or at a station, now begin at their first invader.

### Removed
- The "Start from" choice on suggested routes.

## 2.11.0 (26 December 2026)

### Added
- **Address search.** Type a street, address or place into the search bar to jump there. A red pin marks the spot. Lookups use [Photon](https://photon.komoot.io) (OpenStreetMap data), which gets the text you type and roughly where the map is, not your location. Invader IDs aren't sent.
- This changelog.

### Changed
- **Groups break up much earlier.** Every invader is shown by itself from zoom 8, about a whole city on a phone. Before, that started at zoom 13. Icons get smaller as you zoom out.
- **Groups show two numbers again**, as in 2.8.0: pink for invaders still up, grey for destroyed.
- Tapping a group fits all of its invaders on the screen.
- What's new no longer opens by itself after an update. It's in the menu when you want it.
- Tapping a spot where several icons overlap zooms in there instead of opening one of them at random.

### Fixed
- **Invaders no longer disappear when you change the map style** (Streets, Light, Dark, Satellite). Routes and your location stay too. This bug was also in 2.8.0.
- Picking two map styles in quick succession ends on the second one.
- Screen readers read out a group's numbers again instead of "Map marker".

## 2.10.6 to 2.10.10 (20 December 2026)

### Added
- Opening Routes outlines all of the city's suggested routes on the map. Tap an outline to find it in the list.
- Small arcade touches: the open invader "breathes", marking one as flashed plays a short pixel burst, the Nearby arrows snap to 16 directions, and an invader walks across the search bar if loading is slow. They all stop when the device is set to reduce motion.

### Changed
- The 7-page intro is now three short panels.
- Flashed invaders have a big green tick across the whole icon.
- The search bar sits just above the keyboard, with the results above it.
- The Home Screen app is called "Radar".
- New README.

### Fixed
- The empty strip at the bottom of the iPhone Home Screen app after a cold start.

### Removed
- The nearest-station lookup (Overpass). Routes start at the first invader or where you are, so they open without waiting for it.
- `invaders.html`, an older copy of the app that nothing used.

## 2.10.0 to 2.10.5 (19 December 2026)

### Added
- **Statuses refresh every day.** A GitHub Action (`.github/workflows/update-invaders.yml`) runs `scripts/update_invaders.py`, which updates `invaders.json` from [pnote.eu](https://pnote.eu/projects/invaders/). The app loads that file and falls back to its built-in copy. The first refresh corrected 448 invaders.

### Changed
- Panels follow the curve of iPhone screen corners.
- Groups became circles with one number (undone in 2.11.0).
- While you search, there's a clear button inside the field, and Cancel takes the place of the location button.

### Fixed
- The iPhone Home Screen app fills the whole screen, including on iOS 26.
- The compass lines up with the menu button and is readable in dark mode.
- Tapping a group while the map style was loading no longer causes an error.

## 2.9.0 and 2.9.1 (17 to 19 December 2026)

### Added
- **Reworked suggested routes:**
  - Every invader you haven't flashed in a city is on exactly one route.
  - Areas stay put as you flash, and show how many are left.
  - Choose a length (about 1 hour, 2 hours or half a day) and where to start, and loop back if you like.
  - Sort by invaders or points per hour.
  - Take any stop off a route before you start or save it.
  - Times count the transport you ticked.
- A side menu with your progress, saved routes, importing, settings and help.

### Changed
- **New look:** hot pink on charcoal, solid panels, one set of line icons and a neutral dark mode.
- The map starts in the Light style instead of Streets, unless the device is in dark mode.
- The search bar, location button, Nearby and Routes are at the bottom of the screen, in reach of your thumb.
- The invader panel has one main button, with Directions, Photos and Copy location below it.
- Photos opens the invader's Instagram hashtag. It replaces the Wikimedia Commons photos that were shown in the app.
