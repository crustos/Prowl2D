# SciFi: a mad science lab that never stops

Everything here is drawn by the music-video assets of `artlib/` (the "acid" look): no other sample is needed.

- **The stage** (left): a mad scientist between two tanks of specimens, an android behind each of three consoles, reactor cores, tesla coils sparking, a portal, a robot arm and a floating atom.
- **The lab floor** (right): a crowd of dancing scientists, hazmat suits, mad ones, androids and the experiments that got out (zombies), under a long bench of glassware, microscopes, cells, viruses and helixes, with screens, signs, sirens, fans and gears on the wall, and drones, walkers and robot heads watching.
- **Rooms** above the stage that the camera cuts to: a grinning face in a tunnel, the view down a microscope, a robot head on a sunburst, a specimen tank on glitch, three helixes over a retro grid, an atom on a checkerboard (`rooms=` in `chaos()`).

```
python3 make_assets.py
python3 ../../tools/levelang export-html stage.lvl -o scifi_chaos.html
```

Open the page and it plays take after take by itself; `r` skips to the next seed, `#chaos=7` starts at seed 7, `&clean` hides the label, `#grid=3x2&chaos=100` shows six takes at once. `python3 ../../tools/levelang scene stage.lvl --sheet /tmp/stage.png --at 0,10,13,15,19,22` draws a contact sheet.
