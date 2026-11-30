# AlienAbduction: a night on a muddy farm

Everything is drawn by the music-video assets of `artlib/` (the "acid" look), plus the mud of NIN2.

- **The stage** (left): the barn's stage. A cyclops sings under a saucer's beam, and a band of a grey, a tall one and a blob plays the consoles. A silo, a windmill, a scarecrow, a dead tree and fire barrels stand behind.
- **The field** (right): villagers, greys, tall ones, blobs, cyclops and dancing cows in the mud and the corn, a crop circle glowing under them. Saucers beam up a cow, a farmer and a bale of hay while a floating cow drifts by, and a mothership and a swarm of bats hang in the stars.
- **Rooms** above the stage that the camera cuts to: big alien faces (a grey, the cyclops, the blob) and a huge chewing cow on hypnotic backgrounds, the mothership over a planet with a cow in its beam, the eye scene flipping to the close-up eye, lips and teeth to a fast beat, three saucers over a galaxy. Six more rooms show what happens to the cows inside the mothership: a grey probing one on a steel table, one floating in a tank of glowing fluid with sparks, a conveyor feeding them into a burger machine, a row of cloning pods, a DJ cow on two spinning records, and a cow in a space helmet tumbling above the planet.
- **Mud**: it runs over the floors and the lip, is thrown by the crowd in volleys, cakes everybody, and drips over every close-up.

```
python3 make_assets.py
python3 ../../tools/levelang export-html stage.lvl -o alienabduction_chaos.html
```

Open the page and it plays take after take by itself; `r` skips to the next seed, `#chaos=7` starts at seed 7, `&clean` hides the label, `#grid=3x2&chaos=100` shows six takes at once. `python3 ../../tools/levelang scene stage.lvl --sheet /tmp/stage.png --at 0,10,13,15,19,22` draws a contact sheet.
