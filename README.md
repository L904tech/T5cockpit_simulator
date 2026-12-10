# T5cockpit_Simulator

A mixed-reality flight experience for the Meta Quest 3, made to be used sitting in a real English Electric Lightning T5 cockpit. The real cockpit and instruments stay visible through passthrough. Everything outside the canopy becomes a sunny, cloudless sky over North Lincolnshire: you take off from RAF Binbrook and can fly north over Grimsby and the Humber, up the Yorkshire coast to Whitby.

It runs in the Quest Browser as a WebXR page and needs no install.

## Controls (Quest 3)

| Control | Action |
|---|---|
| Right controller, taped to the real stick | Tilt to fly: back = climb, forward = dive, left or right = bank |
| Right thumbstick forward / back | More or less power |
| A | Reheat on or off |
| Thumbstick click | Show or hide the small speed and altitude readout |
| Hold B for 1.5 s | Re-run the cockpit setup |

Each flight starts as a QRA scramble. You're parked in one bay of the twin-bay shed at the start of runway 03, with the other QRA Lightning beside you. The doors slide open (brakes stay on until they're fully open), then you throttle up, taxi straight out onto the runway and go. High cirrus at about 30,000 and 36,000 ft gives a sense of attitude and speed.

The flight model is deliberately forgiving. Rotate at about 150 knots; the aircraft can't stall or spin. Centre the stick and the wings level themselves. Land gently on any flat ground to touch down. A hard impact resets you to the runway.

## Cockpit setup (first run)

1. Sit normally, look straight along the nose, centre the stick and press **A**. This sets "forward" and the stick's centre. It's repeated at the start of every session.
2. **Left canopy rail:** use the thumbstick to move the orange outline until the sky starts exactly at the rail, then press **A**.
3. **Right canopy rail:** do the same on the right-hand side.
4. **Instrument panel shroud:** set the height and distance of the top of the coaming, then press **A** to fly.

Everything below those lines stays as live passthrough, and the settings are remembered on the headset.

## Publishing (GitHub Pages)

1. Push this folder to a GitHub repository.
2. In the repository, go to **Settings → Pages** and set **Source** to **GitHub Actions**.
3. The **Build imagery and publish** workflow downloads the satellite imagery (about 50–60 MB) and publishes the site. The first run takes several minutes; later runs reuse the cached tiles.
4. Open the Pages address in the Quest Browser.

## Offline use in the hangar

At home on good Wi-Fi, open the app in the Quest Browser and tap **Download for offline**. This saves the app and all the imagery on the headset, so it starts and flies with no connection. Imagery for areas you fly over is also saved automatically.

## Credits

- Imagery: [Sentinel-2 cloudless – https://s2maps.eu](https://s2maps.eu) by EOX IT Services GmbH (Contains modified Copernicus Sentinel data 2024). It's free for non-commercial use with this attribution; commercial use needs a licence from EOX.
- 3D: [three.js](https://threejs.org) (MIT licence), bundled in `vendor/`.
- The drawn fallback map, the airfield layout and the hangars are approximate.
