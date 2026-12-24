# Project notes (status as of 11 Dec 2026)

Live: https://l904tech.github.io/T5cockpit_simulator/ (published by GitHub Actions on every push to main).
The version label in the bottom panel ("Version 10 Dec 21:30") shows which build is loaded; bump it with each change.
If the headset shows an old version, add ?v=NNNN to the address.

## What's in it
- Quest 3 mixed reality: real T5 cockpit via passthrough, sim outside. Mask follows the T5 instrument panel
  (raised main flight panel in the centre, panel A1 either side, lower consoles). Setup has 5 steps.
- Press B: restart from the beginning (re-centre stick, fresh scramble). Hold B: full cockpit setup.
- QRA twin-bay hangar at the start of runway 03 at RAF Binbrook, built from the owner's photos; split concertina doors.
  Second Lightning in bay 2 = owner's model (models/lightning.bin, converted with tools/convert_obj.py) with a shader livery.
- Engine start timed to the owner's recording (audio/startup2.mp3): pumps 2 s, air pump 12 s, starter 1 15 s,
  No.1 lit 20 s, starter 2 32 s, No.2 lit 38 s, both at 20% at 64 s. RPM readout climbs to 20%.
- Throttle sound: idle2 / mid / full loops; reheat light + roar from the take-off recording (100% at 0:30, reheat 0:40).
- Flight: quaternion attitude, rolls up to 160°/s, loops and inverted flight, no auto-level. Atmosphere + transonic drag:
  ~M0.9 at low level, Mach 2.3 at ~40,000 ft with reheat. Sonic boom at Mach 1: stick kick + double low thump, no message.
- Cirrus at ~59,000 and ~61,000 ft. Real Sentinel-2 imagery built by the workflow (tools/build_imagery.py).
- Offline: "Download for offline" caches everything on the headset. Installable manifest + icons added.

## Added 11 Dec
- Waits silently in the shed (doors shut, no sound, beacons off) until A is pressed; B returns there. Desktop: Scramble button / Enter.
- Start-up trimmed: air pump 3 s after A, both engines at 20% at 55 s (audio/startup3.mp3).
- Controller drop-outs: last stick held 2 s then eased to centre; small yellow C on the readout; faint keep-alive vibration every 10 s.
- Amber beacons flash above our bay's doors (outside only) while on the ground near the shed.
- Airfield lighting: edge, centreline, threshold/end bars, approach lights with cross bars, working PAPI (3°).
- Wheel brakes on the side (grip) trigger, progressive, red B on readout; no auto-brake at idle. Desktop: Space.
- Original brass fanfare on touchdown after 20 s+ airborne.

## Added 11 Dec evening
- LPG welcome screen on every visit (Start simulator / Visit the LPG website, donation link). Logo and banner photo are
  downloaded from lightningpreservationgroup.co.uk by the build into site/lpg/ (not stored in the repo).
- A VR-only Quest 2 version lives in L904tech/T5cockpit_simulatorQ2 (see its PROJECT_NOTES.md).

## Added 12 Dec: modelled T5 cockpit from the owner's photos
- New shared cockpit block in index.html (identical in both repositories: buildCockpitT5 / updateCockpitT5, between
  "virtual T5 cockpit (modelled on photos" and "buildCockpitT5(); }"). Change it in both.
- Layout from photos of a real T5 cockpit: OR946 group (strip-speed I.A.S./Mach with moving pointer and sliding Mach tape,
  attitude display with cream sky and ring reticle + slip ball, navigation display with compass card, bearing pointer and
  range counter to Binbrook, counter altimeter with 1005 mb window, rate of climb), standard warning panel (GEN/HYD captions
  light during the start), armament select, UHF and autopilot controllers, tank lights on the coaming, standby instruments,
  RPM/JPT/fuel (fuel burns), services and hydraulic pressure, oxygen doll's eyes, radar display and hood top left, gunsight
  with reflector glass, instructor's radar visor, two sticks with Lightning grips, brown leather seats with striped handles.
- Worn, chipped paint drawn once into canvas textures; 3D parts get baked shading; static parts merged by material.
- Built in a fixed default frame and fitted to the calibration by cpRoot (fitCockpit).
- Quest 3: shown on the flat screen and in plain VR; hidden in mixed reality (the real cockpit shows through).

## Added 12 Dec evening: Binbrook as it was in the Lightning years (owner's photos)
- Airfield picture drawn over the satellite imagery (airfieldTex / BB in index.html, identical in both repos): mown grass inside
  the perimeter track (half see-through), perimeter track, the closed wartime runways 08/26 and 14/32 (1280 x 46 m, weathered,
  white crosses near each end), spectacle dispersal pans, ORP beside the 03 threshold, paved undershoot with white arrows,
  curved technical-site apron. Alpha-blended without touching framebuffer alpha; no longer hidden when imagery loads.
- Technical site in 3D (buildTechSite): four C-type hangars (dark green, gable roofs, doors in the ends), control tower with
  glazed room and lattice mast, workshop block. Positions are estimates (photos + Brookenby village position); nudge BB.O/BB.tech.
- QRA shed moved beside the south end of 03 (QRA_AT, 165 m right of the centreline, doors facing a taxiway onto the runway);
  the start now taxis out and turns right onto 03.
- Runway numbers fixed: 03 reads upright from the south, 21 from the north.

## Added 12 Dec 21:25: landmarks (buildLandmarks, identical in both repos)
- Grimsby Dock Tower at 53.5831, -0.0703: 94 m red brick, 8.5 m square tapering to 7.9 m, arcaded crown with crenellations,
  slimmer upper stage, octagonal lantern and spire; plus the 1892 accumulator tower ~46 m to the north-west.
- Cleethorpes Pier at 53.5611, -0.0267, bearing 060: 102 m on iron piles, walkway out to the white pavilion (Papa's) with green
  arched roof and the arched front facing the shore, shelter at the promenade end.

## Added 12 Dec 21:30: testing shortcut
- Trigger (index finger) skips the engine start: doors open, both engines at 20%, ready to taxi (skipStart). Works while
  waiting in the shed (acts like A, then skips) and during the start-up; ignored once the engines are running.

## Removed at owner's request
- Canopy frame spars (code still present in buildSpars(), not called).

## Open ideas / next steps
- Higher-resolution ground (parked by owner): z14 everywhere would be ~200 MB download and needs near-only loading
  (~250–300 MB GPU); Sentinel-2 is 10 m native so gain is modest. Real detail needs licensed aerial imagery.
- Quest Browser has no PWA install button. Option: package as APK with Meta's Bubblewrap
  (@meta-quest/bubblewrap-cli) on GitHub Actions; needs developer mode + Digital Asset Links at the origin root
  (a L904tech.github.io repo, or the NAS).
- Owner may self-host on a Synology DS223j over Tailscale (Web Station + `tailscale serve`); each build also uploads
  a "T5cockpit-site-for-own-server" artifact (complete site incl. imagery) for copying to the NAS.
- Owner may make the repos private later (free plan would unpublish Pages).

## Added 13 Dec 16:20: strip speed as the real instrument (owner's description and photo)
- Shared cockpit block, identical in both repos. IAS scale fixed; a white tape grows left to right and its leading edge
  reads IAS on the scale above and Mach on the sliding tape below (Mach tape moves right to left as height increases).
- Strip and standby ASI now show indicated (calibrated) airspeed from Mach and ISA pressure (iasKt), not true airspeed,
  so IAS falls with height for the same Mach. The text readout still shows true airspeed.
- Orange dot at the top centre of the window is the power-off flag: showing until an engine passes 15% (GEN caption out),
  tape at its stop and the Mach tape parked with 2·0 under 500 kt, as in the photo. The old moving round pointer is gone.
- Removed the big box over the right of the coaming: on the real aircraft those are rubber boots, not instruments.
- 13 Dec 16:30: Mach labels below 1 now read 0·4, 0·5 ... as on the owner's second photo. The round mark seen on one
  strip (about 340 kt) is not on the other, so it is left out. The Mach tape's rest position differs between the two
  photos (2·0 under ~500 kt on one, 0·6 under ~300 kt on the other); here it parks with 2·0 under 500 kt at load and
  otherwise stays where it was when power went.
- 13 Dec 16:35: at load the Mach tape now parks like the owner's second strip, 0·6 under 300 kt (was 2·0 under 500 kt).

## Added 13 Dec 16:50: radar screens animated (owner's video, rotated upright)
- Shared cockpit block (radarInit / radarDraw, identical in both repos). One canvas texture shown on the pilot's radar
  screen (top left) and the instructor's hood on the right; visible once the instruments have power.
- Graticule: range 0–10 up the left, azimuth 40–0–40 along the bottom, elevation scale -40 to -10 on the right with a
  marker, horizon bars with end triangles and centre tick, short lines above centre, the circle. A band of dots sweeps
  left and right across about ±37° at the video's rate (about 1.4 s for a full back-and-forth). 256 px and every other
  frame on Quest, 512 px every frame on desktop.

## 13 Dec (from the PictureWall-project chat)
- Mach strip tape redrawn at double resolution with anisotropic filtering (was blurry at an angle).
- Runway/approach lights at 50% brightness, PAPI 75%.
- Performance tuned to owner's figures: DRAG 7.47e-5, thrust dry 7.0 + reheat 7.6, lapse rho^0.7 (x stratosphere factor),
  DRAG_M [[0,1],[.85,1],[1.05,1.6],[1.3,1.0],[1.6,.8],[2.0,.66],[2.2,.6],[2.35,1.0],[2.6,3]] →
  ~M1.04 at sea level, ~50,000 ft/min initial climb, 36,000 ft in ~1.75–2.5 min, ~M2.2 at 40,000 ft.
- Quest 3 version has an "Enter VR (modelled cockpit)" button next to mixed reality.
- QRA shed position confirmed correct by owner.

## 13 Dec 22:50: maximum satellite detail test (Quest 3 version only)
- build_imagery.py now also builds the whole Binbrook–Whitby corridor at zoom 14 ("fine" in manifest.json, ~104 chunks of
  2048 px, roughly +120 MB on the site). Zoom 14 is ~5.6 m/pixel here; Sentinel-2 is 10 m native, so this is the maximum
  worth having. FINE_Z=0 in the workflow environment skips it.
- App streams zoom 14 chunks within 12 km (unloaded at 19 km) over the zoom 13 layer (still 30 km); the separate Binbrook
  picture isn't used when the fine layer is present. Chunks load nearest-first, 2 at a time.
- Readout has a second line while testing: fps, frames over 20 ms per second ("slow"), worst frame, chunks loaded and
  approx. GPU MB (22 MB per chunk). ?perf=0 hides it; ?detail=13 returns to the previous imagery setup for comparison.
- Quest 2 repo unchanged (its index.html ignores the "fine" list).

## Added 13 Dec 23:30: Humber Bridge and Spurn lighthouse (buildLandmarks, identical in both repos)
- Humber Bridge: main span centre 53.7064 N, 0.4502 W, bearing 359. Towers 155.5 m (two tapering concrete legs, four
  portal beams, piers), main span 1410 m, side spans 280 m (Hessle, north) and 530 m (Barton, south), deck 28.5 m wide,
  30 m at the towers rising to 33 m mid-span, anchorage blocks, parabolic main cables, hangers every 18 m (one LineSegments).
- Spurn lighthouse (1895) at 53.578996 N, 0.118325 E: 39 m tapered round tower, black with one white band ~10 m deep in
  the middle, white gallery, lantern and dome. Disused since 1985, so unlit.
- 13 Dec 23:40: lighthouse moved to 53.5755 N, 0.1110 E (about 560 m south-west along the spit), the middle of the bulb at
  the end of Spurn in the imagery, at the owner's request. Estimated from a headset screenshot; nudge if still off.

## 16 Dec
- Airbrakes: in flight the wheel-brake control (side trigger / Space) runs the airbrakes out (about 1.5 s, proportional to
  the squeeze) and back in when released (about 1.2 s); they stow on the ground. Extra drag = 0.7 x the clean drag
  coefficient (about 0.5 g at 600 kt low level). Readout shows AB in yellow while they are out.
- Engine sound is spatial: roar, reheat, whine, recorded loops, start-up and reheat light-up go through an HRTF
  PannerNode fixed 6 m behind the cockpit centre (cockpit frame); the AudioListener follows the head pose in that frame
  each frame (updateListener). Wind stays non-spatial; sonic boom and fanfare go straight out.

## 17 Dec: own airframe, windscreen glass, Bear intercept (shared block "own airframe, windscreen, Bear intercept", identical in both repos)
- Own airframe (buildAirframe / fitAirframe, in the cockpit frame so it shows in mixed reality too): T5 nose lofted from
  stations (intake lip at ~4.3 m ahead of the eye, metal lip ring, dark duct, shock cone), fuselage sides that leave the rail
  just outside the cockpit wall and bulge out below it, rear fuselage, 60° wings, Red Top missiles (white, glass nose, canards,
  tail wings) on pylons low on the forward fuselage. Leaning forward shows the nose; leaning over the side shows the fuselage
  falling away and the missiles. Grey upper / light grey lower; lit by the world sun. Hidden during calibration.
- Cockpit tub mask now goes down to 1.6 m below the eye (was 2.5 m) so it stays inside the fuselage.
- Windscreen glass (buildWindscreen, modelled cockpit only, so not in mixed reality): lofted from the coaming to the old
  canopy-arch line, same tint as the gunsight glass, brighter at grazing angles, soft sheen bands that move with the head.
  No frame (frame removed earlier at the owner's request).
- Bear: Tu-95 (lathe fuselage, 35° wings, 4 nacelles, contra-rotating props as one instanced mesh, fin red stars, tail
  turret that turns to watch you, dark dot at long range). Racetrack centred 54.31 N 0.30 E (~25 nm off Scarborough),
  legs 340/160, 36 km legs, 6.2 km turns, 30,000 ft, 185 m/s. ?bear=0 removes it.
- GCI: once airborne, Binbrook GCI gives a vector with lead (message + spoken via speechSynthesis if the browser has it;
  ?voice=0 mutes), updates every ~28 s or on a big change, a blue GCI line under the readout. Radar paints the target as the
  scan passes (20 nm scale, 10 nm inside 9 nm). Within 6 km: tally-ho. Hold within 300 m beside it (not behind), within
  35 kt, for 5 s: identified, time from scramble, fanfare. 25 s later the Bear turns for home (040). Close behind it: wake
  bumps. Hitting it: crash. Reset (B / crash) puts it back on the racetrack.

## 17 Dec (pm): hangar view, tail, wing notch, Red Top noses, Bear speck, even sea
- Airframe now shows in the shed too: it was hidden whenever xr.cal was set, which includes waiting for A in the shed;
  now hidden only during full calibration steps 1-4.
- Rear fuselage closes into a spine behind the seats (no flat deck), runs to 16.2 m with a closed end and two stacked jet
  pipes. Flat-topped T5 fin, low all-moving tailplane, wings with the square-cut aileron tip and the notch in the trailing
  edge between flap and aileron.
- Red Top noses red.
- Bear long-range speck: soft round point, 2 px, fades out by 45 km (was a hard 3 px square).
- seaEven(): imagery materials repaint dark bluish pixels one even sea colour (linear .021,.058,.092), so the sea no
  longer shows as blocks of different shades.

- 17 Dec 16:45: wing notch moved to the leading edge (about two thirds out, outer leading edge slightly proud), owner's photo of XR726; trailing edge straight again.

- 17 Dec 19:50: the "–" button now collapses the info panel to a slim title bar at the bottom (+ expands it). Far sea (seaFar mesh and the drawn map sea) recoloured #284455 to match the even imagery sea, so there is no line where the imagery ends.

- 17 Dec 21:15: radar scope redrawn from the owner's photo of the real AI.23 scope and his rscope13.py: amber filter over the tube; scales on the bezel (left outer 4-8 and inner 0-4 = tens of nm, right 0-10 nm and elevation -10..40 with a white marker box, azimuth 40-0-40, W E I W lamps). Search scan; within 80 nm the acquisition circle follows the target and the scan narrows round it; at 10 nm automatic lock-on (track display: target line with range kink and blob, aiming circle, steering dot, range-to-go arc, breakaway cross under 0.5 nm, W lamps lit), attitude bar turns with bank. GCI line keeps STEER all the way in, LOCK shown once locked. Sea: blurred land mask from COAST_S/N paints everything more than ~2-4 km offshore one even colour (fades in, no line), on top of the dark-bluish-pixel rule.

- 17 Dec 21:30: scope bezel scales amber (lit through the filter); only the range scale in use is lit (40-80 outer left with no target or beyond 40 nm, 0-40 inner left, 0-10 right once locked). Ground grain layer (60 km square, fog off) now fades out beyond 3-12 km and towards its edges, so no square shows from afar.

## 18 Dec 2026 - windscreen lowered
- Windscreen top now 30 cm above the coaming (was 62 cm), per measurement on the real T5. Side posts lowered to match, rake slightly reduced (top 24 cm aft of base line instead of 34).

## 18 Dec 2026 - three-piece windscreen and surround
- Rebuilt buildWindscreen() from photos of the Farnborough T5: flat front panel (base 54 cm, top 70 cm wide, centred slightly left of the cockpit centreline) between two black posts that lean outwards, curved quarter panels down to the sills, top 30 cm above the coaming.
- Black surround: canopy-front arch band over the top and sides with a rubber seal lip, two posts with brass edging strips, thin bead along the coaming. Opaque parts are static and get merged.

## 18 Dec 2026 - windscreen rake
- Base of the windscreen moved 27 cm forward onto the nose (zb = DF - .34, yb = DC - .015), top kept 30 cm above the coaming: glass now slopes at about 30 degrees from horizontal, matching side-on photos of a T5.

## 18 Dec 2026 - main panel, part 1 (from the Farnborough photos and tape measurements)
- Pupil's second gauge row is now JPT 1, JPT 2, RAM AIR TEMP (0-150 C), VENTRAL (LB x100, 0-22) and hydraulic P.S.I. x1000 (0-4). The g-meter is no longer on the panel (it lives on the coaming; to be modelled there). New SCALE entries ram, vent, psi4.
- Live: ram air temp is total air temperature from ISA static temperature and Mach; a 2,000 lb ventral pack (cpDyn.vent) burns first, then the mains; hydraulic gauge follows engine rpm.
- Standard warning panel captions are the real ones: OIL 1/2, FUEL 1/2, TTC 1/2, TURB, A.C., HYD 1/2, CAN, GEN, blank, ICE, PUMP P/S. GEN, HYD 1/2 and OIL 1/2 light during the start until each engine winds up.
- Armament select reads OFF, RB, GUNS, GW.
- Lower switch panel right of the pupil's stick (LSW table): fuel transfer, emergency ventral transfer (guarded), fuel test, T/E tank; UHF aerial/normal/power/set, tele-briefing lamp, intercom; channel A UHF standby (guarded), ILS/VP IND, VP meter sensitivity, nav light, taxi light, MRG lamp, fast erect; DIM PORT/CENTRE/STBD knobs. Painted labels + 3D levers, guards, lamp caps, knobs.
- Starter panel left of the instructor's stick (SSW table): liquid-oxygen contents pair, Nos 1/2 engine cocks with red/green flags, fuel pumps, ganged bar, instrument/engine masters, pitot, windscreen heat port/side/stbd, battery, cabin air, isolate, engine start buttons, rudder bar adjust T-handle.
- Centre pedestal widened to 8.5 cm with its own face texture (pedestalTex): C lamp, T button, 14-lamp box with UNLOCK cover, F1/F2 fire buttons in striped rings, jettison panel (O/WING TANK guarded switch, ILS VOL, ILS MASTER, striped drop-tank handle), A-L selector.

## 19 Dec 2026 - radar indicators from photos of a real AI.23 indicator
- New scopeModel(cx, cy, s): black crackle drum (r 9.5 cm, 6 cm deep) tapering back into the coaming, rounded front edge and seam band, square open hood (15 x 12.8 cm, 5 cm deep) offset slightly inboard and down, dark inner bezel, screen 11.8 x 10.2 cm, small aluminium plate on the outboard hood wall, copper knurled knob on a stem at the upper outboard edge angled outwards, mounting block on top, face screws.
- Pilot's and instructor's indicators are identical and mirrored about the cockpit centre (SCOPES: x -0.13 and 0.68), both sitting on top of the coaming (SCOPE_Y -0.09). The old square instructor's box is gone; the radar picture shows on both (cpDyn.radar from SCOPES).
- Instructor's flight instruments moved down/left to clear the new indicator.

## 19 Dec 2026 - radar indicators lowered, shallow hoods
- SCOPE_Y back to -0.15 so the drums sit down into the coaming as in the owner's photo from the seat; hood depth 5 cm -> 2 cm.
- Coaming shroud segments are now cut away where each indicator sits (SCOPES), with a black lip curving round under each drum.

## 19 Dec 2026 - undercarriage indicator and red cockpit lighting
- U/C indicator redrawn from the owner's photo (UCI): round black face, UNDERCARRIAGE round the top, three red UNLOCKED lamps, green P and S slots, green LOCKED DOWN slot, NIGHT/DAY knob. Greens when down and locked; for 6 s after the gear state changes the reds light and the greens go out (gear travelling).
- Red cockpit lighting: soft additive red glows (cpDyn.red) over the pupil's and instructor's gauges, centre panel, lower switch panel, starter panel and pedestal, lit whenever there is electrical power.
- T5x.ac exposed for testing.

## 19 Dec 2026 - LFS sighthead and lit gyro sight marker
- Gunsight rebuilt from photos of an LFS Sighthead Type 2 Mk 6: black body, I.A.S. HIGH/LOW range dial on the face towards the pilot (iasFaceTex) with the bar knob, collimating lens on top, reflector glass hinged at the forward edge of the lens and leaning back 40 degrees towards the pilot, with the U-shaped cut-out in its top edge (was facing the wrong way).
- Lit marker (gunsightUpdate, called from the Bear update): two wing bars, broken outer ring, inner brackets and centre dot, warm white with an amber glow, drawn additively 30 m ahead along the line from the eye through the glass so it is collimated. Fades in when airborne with engines running and the Bear within 9 km. Gyro-stabilised: leads by about half a second of the measured turn and pitch rates (clamped), smoothed.

## 19 Dec 2026 - gunsight glass angle
- Reflector glass now at 45 degrees with its top towards the pilot (rotation.x +PI/4), so it reflects the image projected up from the lens to the eye. It was leaning the other way.

## 19 Dec 2026 - sight marker through the glass only
- Marker now drawn where the boresight ray from the current eye meets the reflector glass, scaled for an outer ring of about 1.1 degrees radius, and clipped by four planes through the eye and the glass edges (renderer.localClippingEnabled), so it is only seen through the glass and still stays on the target as the head moves. Marker mesh is in the scene root.

## 19 Dec 2026 - control sticks from photos
- Both sticks rebuilt: S-bent black column with silver wear (gripW), grey fabric gaiter with ribs and hose clip, cast black grip with forward-overhanging head, engraved trim cross on top (trimTopTex), ringed thumb button (ringsTex) and knurled rollers on the pilot side, FD/OFF/AP selector on the right, trigger, chrome brake lever on its pivot. Still tilt with the stick input.

## 19 Dec 2026 - consoles, throttles, g-meter, compass, instructor's panel, lower-left panel
- buildConsoles(): throttle boxes on both consoles (engraved plates HP COCKS / OPEN / OFF / THROTTLE IDLING and REHEAT / FAST IDLE STOP RELEASE, two slots), chrome levers with worn black handles following the throttle (cpDyn.thr), AIR BRAKES switch and FAST IDLE plate; pupil's AI hand controller on its purple box, GEN / A/C RESET and AI23B O/RIDE buttons, seat raise / oxygen / rudder trim box on the wall, yellow oxygen hose and Hymatic lever; instructor's leather map pocket with zip, PUPIL/INSTR'R AI changeover, sill floodlight dimmer, UHF switch, oxygen valve. consoleTex() makes the engraved plates.
- g-meter on the coaming (gMeterTex, SCALE.gm -4..+10): live needle plus a maximum-g hand, reset when the engines stop. E2B standby compass hanging under the windscreen arch, card drum turning with heading (e2bTex).
- Instructor's right-hand panel: cabin temperature selector, cabin altimeter (cabalt), two oxygen converter gauges (oxyc), flaps indicator and lever, second undercarriage indicator (UCI2, lamps gN2/uR2x driven with the pupil's), voltmeter (volt, 28 V with power, 24 on battery), hydraulic P.S.I. x1000 with red/orange bands (hyd6), OXY FLOW and A.I. RECORDER lamps, C.R.T./L.F.S. DOWN switch, clock. HYD 1/2 pair replaced by one SERVICES gauge.
- Pupil's lower-left panel: U/C selector gate with red-knobbed lever, IFF control unit (MODE 3/A/B and MODE 1 code wheels, pale blue switches, mode knob), IFF FAILURE lamp, CHUTE JETT button by the U/C indicator. Trim indicator face redrawn (RUD / TAIL / AIR BRAKE / AIL). Armament row labels ARMED/SAFE, PAIRS/SINGLES, CAMERA MASTER, DULL/BRIGHT, G.W. FIRE RESET. Placeholder switch rows removed.

## Headset emulator testing (19 Dec)
The sim can be tested in an emulated headset: Meta IWER (npm iwer, metaQuest3 / metaQuest2 presets) plus @iwer/sem room captures, injected with Playwright before the page loads (installRuntime({forceInstall:true}), installSEM). Controller buttons are pressed with __dev.controllers.right.updateButtonValue('a-button'|'trigger', 1/0). Checked: Q3 VR, Q3 mixed reality and Q2 VR all enter, run setup and start engines with no page errors.

## 20 Dec 2026 - Victor K2 tanker and air-to-air refuelling (owner's photos and request)
- buildVictor(): Handley Page Victor K2 in hemp over light grey, about 35 m long and 35 m span: crescent wing (about 50/40/30 degree
  sweep), thick roots with the intakes, tall fin with the dihedral tailplane on top, glazed nose with its own probe,
  low-vis roundels. Mk 20B pods under the outer wings (x +/-13.4) each trail a hose (14 instanced segments, re-laid each
  frame on a curve) to a drogue basket about 20 m behind and 4 m below the pod; pod lights amber (ready) / green (fuel flowing).
- Loiters off Mablethorpe (centre 53.42N 0.52E), racetrack along 330/150 with 60 km legs and 7 km turns, 20,000 ft,
  150 m/s (290 kt); it flies the track by pure pursuit and holds its heading while the player is astern or in contact.
- Lightning probe on the airframe (addProbe, called from buildAirframe): from under the port wing (-2.6, -1.58, 6.3) to a tip at
  (-2.9, -0.8, -5.0) in the airframe frame, ahead of the intake, seen through the left quarter panel.
- Made easier (owner: "quite a difficult manoeuvre"): inside the box astern a basket (260 m back, +/-30 m across, +/-25 m
  up/down) the speed is matched with a slow closing rate (faster when lined up, held back when not), stick rates x0.4,
  attitude eases towards the tanker's when the stick is centred, a gentle pull onto the basket inside 40 m / 6 m, and
  contact within 1 m of the basket centre. GCI line shows PORT/STBD BASKET range and LEFT/RIGHT/UP/DOWN in metres.
  Throttle to idle or reheat turns the assist off.
- Contact: held in formation with the tanker (pose stored in its frame), basket follows the probe, counter to 6,500 lb
  over 25 s, then "Throttle back to disconnect"; throttle back 12% (or airbrakes, or reheat) disconnects, then 5 s of
  dropping back before it can catch again. Just the hook-up for now; no fuel model yet (owner: add later).
- "Start at the tanker" button (or ?start=tanker): every scramble/restart puts you 200 m behind the port basket, 6 m low.
  After a Bear intercept GCI also gives a steer to the tanker. ?tanker=0 hides it.
- Collision with the Victor crashes you back to the shed.

- 20 Dec 18:15: drogue basket turned round (narrow at the coupling, rim aft towards the probe, spokes from coupling to rim); Victor wing roundels moved down onto the wing's top surface (y -0.235).
- 21 Dec 11:00: Victor navigation lights (red port tip, green starboard tip, white tail) and double-flashing red beacons above and below, as fixed-size glow points (lightMat) visible far off. Tanker steer on the GCI line inside 20 km always, and out to 45 km unless the Bear intercept is vectoring. Probe fixing moved fully under the port wing (wing y -1.58..-1.42; tube base y -1.73; fairing -1.585..-1.725). Sea carried on beyond the drawn map/imagery (SEA_SOUTH: the Wash, Norfolk, Suffolk, Thames, Kent; SEA_NORTH: Durham, Northumberland to the Forth) so it reaches the horizon.
- 21 Dec 16:10: Victor reshaped to the owner's photos (owner: "the profile of the victor is a bit wrong, especially the tail plane"). Fuselage slimmer (r 1.72, about 3.4 m wide), nose drooping slightly, underside sweeping up behind the wing to a tail cone ending high (vertex offset on the lathe). Fin cut to about 4 m above the fuselage (tip y 6.0), LE swept about 50 deg from a small dorsal fillet. Tailplane: 14 m span, swept (tips at z 19.3-20.9, well aft of the tail cone), 15 deg dihedral as a roll about z applied after laying it flat (the old one was yawed by mistake, so it had none), each half built on its own side, not mirrored by a negative scale; hemp bullet fairing forward from the fin tip. Collision boxes, roundels, tail light and beacons moved to match.

## 21 Dec 2026 - terrain heights (owner: 2x exaggeration, both versions)
- tools/build_terrain.py (run by the Pages workflow; failure is non-fatal and leaves flat ground) downloads AWS Terrain Tiles
  (terrarium, zoom 10, about 95 m) and writes terrain/heights.bin (int16 metres, 460x480 lat/lon grid over 54.85-52.95N,
  1.70W-1.00E, row 0 north, sea 0) and terrain/meta.json.
- In the app (terrain block after updateImagery): heights x2 (?exag=1 for true), taken relative to Binbrook's own height
  near the airfield (blending out by about 24 km), dead level within 1.2-6 km of the runway and approach lights, faded
  to 0 over the last 9 km to the edge of the drawn map. ?terrain=0 keeps flat ground.
- The map-covering ground layers (drawn map, grain, satellite overview and close-ups) are rebuilt as grids on one shared
  lattice (every 2nd grid point here, every 3rd on the Quest 2), so all layers share one surface; they now write depth
  with polygonOffset (units 14 - renderOrder) so hills hide what is behind them and layers still paint in order.
  Base, sea, airfield, runway and QRA floors stay flat and depth-less as before. Picture layers get sun shading per
  vertex (slopes facing the sun lighter). Landmarks are lifted to the ground height. Flying into ground more than 3 m
  high is a crash (Flew into high ground).
- Tested only with made-up heights here; the real grid comes from the build.
- 21 Dec 13:15 flicker fix (owner saw slight flashing in the terrain on the Quest 3): the layers were 1 polygonOffset
  unit apart, less than the depth rounding far out with near 0.1 m. Now only the drawn map (mapMesh) writes depth
  (offset +1/+2); every other ground layer above it (pictures, grain, airfield, runway, QRA floors) only tests depth,
  pulled forward (-1/-4), and paints in renderOrder. Patch vertices use latticeH (the shared lattice's own triangles)
  so layer edges lie on the same surface as the layers under them.

## 21 Dec 2026 - more landmarks (buildLandmarks2, after lightMat)
- Lincoln Cathedral (147 m, crossing tower 83 m, west towers about 62 m), Belmont mast (351.7 m since 2010, guys, red
  lights), Whitby Abbey ruins (east end lancets, north choir and transept walls, nave footings), The Deep in Hull (wedge
  rising to its point over Sammy's Point), Drax (12 cooling towers 114 m in two groups of six, 259 m chimney, boiler
  house, turbine hall), Flamborough Head lighthouse (26.5 m, white, Fl(4) W 15s), RAF Fylingdales pyramid (about 40 m).
  Lifted onto the terrain like the earlier landmarks.
- Lighting fix: the hemisphere and sun lights now hang on skyRoot (rotation only) far out along their directions. On
  worldRoot they took their direction from Binbrook, so anything far from the airfield was lit from the side.

## 24 Dec 2026 - Christmas special: Father Christmas in place of the Bear (temporary, identical in both repos)
- buildSanta() (just before bearPath) returns the same object shape as buildBear(), so the racetrack, GCI, radar, gunsight and
  identification all work unchanged. Extra hooks: tick() animates it, hit() is its collision shape. TGT holds the messages/voice.
- SANTA switch: on until 7 Jan 2027, then the Bear returns by itself. ?target=bear or ?target=santa forces either.
- Life size x 2.7 (about 50 m long, like the Bear). Nine instanced reindeer, Rudolph leading; about 44k triangles, 9 meshes.
  Fairy dust is 1,700 points moved in a shader. Santa turns to look at you and waves. The far-off speck is Rudolph's nose.
- To remove: delete from the "Christmas special" comment to the end of TGT, and restore the Bear messages in updateIntercept.
- 24 Dec 09:25: 'Start 1 mile behind Father Christmas' button (targetStart, AAR.bStart, or ?start=santa): 1 nm astern, 60 m right, closing
  at about 60 kt, throttle trimmed to hold speed. Exclusive with 'Start at the tanker'. Says 'the Bear' once the Bear is back.
- 24 Dec 09:25: mixed reality switched off for now (owner). Only VR is offered; ?mr=1 brings the button back, or set MR_ON to true.
- 24 Dec 10:00: that start is now 1/4 nautical mile (463 m) astern, closing at about 30 kt (owner's request), 90 m right so the windscreen pillar does not hide him.
