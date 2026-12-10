# Project notes (status as of 10 Dec 2026)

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

## Removed at owner's request
- Canopy frame spars (code still present in buildSpars(), not called).

## Open ideas / next steps
- Quest Browser has no PWA install button. Option: package as APK with Meta's Bubblewrap
  (@meta-quest/bubblewrap-cli) on GitHub Actions; needs developer mode + Digital Asset Links at the origin root
  (a L904tech.github.io repo, or the NAS).
- Owner may self-host on a Synology DS223j over Tailscale (Web Station + `tailscale serve`); each build also uploads
  a "T5cockpit-site-for-own-server" artifact (complete site incl. imagery) for copying to the NAS.
- Owner may make the repos private later (free plan would unpublish Pages).
