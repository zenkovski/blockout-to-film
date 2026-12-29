# Blockout to film

[![tests](https://github.com/zenkovski/blockout-to-film/actions/workflows/tests.yml/badge.svg)](https://github.com/zenkovski/blockout-to-film/actions/workflows/tests.yml)

Build a scene from grey boxes in Blender. Let an AI video model turn it into a real shot. The camera does exactly what you planned.

[![Grey scenes in Blender change into finished film shots](docs/reel.webp)](https://github.com/zenkovski/blockout-to-film/raw/main/docs/reel.mp4)

*40 seconds, six shots, with music. GitHub does not play it with sound, so [download the video](https://github.com/zenkovski/blockout-to-film/raw/main/docs/reel.mp4) to hear it.*

**New to this? [Start here](START.md) · [Začni tady (česky)](START.cs.md).** You send one message to an AI agent. It installs Blender and builds the shot with you.

**Want to know everything? [The 3D bible](docs/bible.md):** models, environments, light, camera, motion, AI video, render, edit, and what to do when it looks wrong.

## Why
Words are a weak way to describe a camera. "Slow tracking shot" has no start point, no height and no speed, so every try comes out different. A plain grey video has all of it. The model only has to dress it up.

A mistake in the grey version costs nothing. The same mistake in a finished AI video costs money. So this repo builds the grey video from a short text file, checks it, and shows you the price before anything is paid.

## The way from idea to film
| Step | Tool | Cost |
|---|---|---|
| 0. See what is missing on your computer | `doctor.py` | free |
| 1. Describe the place in a JSON file | you, or an AI agent such as Claude Code | free |
| 2. Check it, build it, render the grey video | `blockout.py` in Blender | free |
| 3. Write the prompt from the same file | `prompt.py` | free |
| 4. Film it | `film.py` with HappyWan or Seedance 2.5 | about $0.50 to $1.30 |
| 5. Make it 4K with film grain | `upscale.sh` with Topaz Video AI | free if you own Topaz |
| 6. Check the film for frozen pictures, jerks and loudness | `check_film.py` | free |
| 7. Show before and after, or how it was built | `compare.py`, `montage.py`, `buildup.py` | free |

## What you need
- [Blender](https://www.blender.org/download/) 5 and Python 3.10 or newer. This is enough for steps 1 to 3.
- For step 4: a video model that takes a reference video. You can use [Higgsfield](https://higgsfield.ai?fpr=lukas-3bb8fc): upload the grey video there and paste the prompt from step 3. This is a referral link, so I may get a reward if you sign up through it.
- If you want to film from the command line with `film.py` instead: a Segmind key in the environment variable `SEGMIND_API_KEY`. Our shots and prices below were made this way.
- For steps 5 to 7: ffmpeg, an NVIDIA card (only for `upscale.sh` and `montage.py`), `pip install numpy pillow`, and Topaz Video AI on Windows for the 4K step.

## Give it to your AI agent
You do not have to read all of this. Send this to an agent that can run programs on your computer, for example Claude Code:
```
Read https://github.com/zenkovski/blockout-to-film and follow AGENTS.md.
I want this shot: a woman waits at a bus stop at night, the camera goes slowly around her, 5 seconds.
```
The agent builds the grey scene, checks it and shows it to you. It has to tell you the price before it pays for anything.

## Tutorial: one shot from start to end
We make the desert shot: the camera looks at the ground, walks, rises and stops at a face. The finished scene is in [`scenes/desert.json`](scenes/desert.json).

The same five moments, first the boxes, then the finished shot:

![Five moments of the desert shot in Blender and in the finished film](docs/desert-steps.jpg)

### 1. Start with a picture in your head
A film still, a photo or a picture you made yourself. Do not copy it. Write down what makes it work. For this one:

![The last frame of the desert shot](docs/frames/desert-last.jpg)

- **Place:** a flat desert, a person on a chair, a burning car behind them.
- **Colours:** everything is brown and grey, only the cap, the chair and the fire are strong.
- **Depth:** something close, something in the middle, something far away.
- **Movement:** what does the camera do, and what does the wind do?

You can practise with the first frames of our own shots. Pick one and build another camera move for it:

| Desert | Underpass |
|---|---|
| ![First frame, desert](docs/frames/desert-first.jpg) | ![First frame, underpass](docs/frames/underpass-first.jpg) |
| **Petrol station** | **Railway platform** |
| ![First frame, petrol station](docs/frames/fuel-first.jpg) | ![First frame, railway platform](docs/frames/station-first.jpg) |

### 2. Build it from boxes
Everything is a box with a place and a size in metres. The hero is always yellow, so the prompt can point at them.
```json
{ "name": "car", "at": [-0.3, 4.6], "size": [4.4, 1.7, 0.85] }
```
The camera gets a few points in time: second, place, and what it looks at.
```json
"path": [
  [0,  [-0.65, -7.7, 1.5],  [-0.6, -6.9, 0]],
  [5,  [-0.45, -4.4, 1.45], [-0.2, -1.2, 0.55]],
  [10, [-0.22, -1.15, 1.26], [0, 0, 1.23]]
]
```
Render it:
```
blender -b --factory-startup --python blockout.py -- scenes/desert.json
```
On Windows, `blender` is `"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe"`. The files land in `out/desert/`.

Add `--candy` at the end and you also get `candy.mp4`: the same shot with a pastel colour on every part. It is the look many Blender artists show before the finished film.

Do you want to see it being built? This opens Blender and adds the pieces one by one:
```
blender --factory-startup --python watch.py -- scenes/desert.json
```

### 3. Watch the grey video
If it is boring in grey, it will be boring in colour. This is the moment to fix it. In our underpass scene the man first stood sideways, so his open arms pointed at the camera and nobody could see them. We found that for free.

### 4. Write down what the shapes are
The `story` part of the scene says what each shape becomes, what the light is like and what happens. `prompt.py` puts it together with the numbers from the scene, so the words and the picture always agree:
```
python prompt.py scenes/desert.json --no-picture
```
The prompts we really used are in [`docs/prompts`](docs/prompts).

### 5. Look at the price, then film
```
python film.py scenes/desert.json
python film.py scenes/desert.json --yes
```
The first line only shows the price. The second one pays. Start with 480p, the next step makes it sharp. With `--picture hero.png` you can add a picture of your hero.

### 6. 4K and film grain
```
bash upscale.sh out/desert/film.mp4 out/desert/film-4k.mp4 5 3
```
The last two numbers are the amount and the size of the grain. We use the Topaz model Rhea. Proteus with strong sharpening painted small dots into dark places and wet ground.

### 7. Before and after
```
python compare.py out/slider.mp4 out/fuel out/station
python montage.py edits/reel.json out/reel.mp4
```
`compare.py` slides a line over one or more shots. `montage.py` cuts a whole film from an edit list: where each shot starts and ends, and when it jumps or slides between grey and finished. [`edits/reel.json`](edits/reel.json) is our first, slower cut with four shots. The film at the top of this page has faster cuts and was made with its own script.

## Our four shots
The desert plays as a film. In the other pictures left is Blender and right is the finished shot at the same second. Each one is the first and only try at 480p, then 4K in Topaz.

### Desert, our favourite
HappyWan, 10 s, $0.84. A camera that is carried by a walking person, strong wind, smoke, birds and one readable word on a cap. It has the most movement of all four.

![The finished desert shot](docs/desert.webp)

**Good:** the whole camera path, the word on the cap, the wind in hair and dress. **Not perfect:** the hair is a little soft where it moves fast.

### Underpass
HappyWan, 10 s, $0.84. Lamps that flicker, a slow zoom, a man who opens his arms.

![Underpass](docs/underpass.jpg)

**Good:** the lamps go off at the right second and the whole place gets dark with them, although only the lamps change in the grey video. **Not perfect:** one lamp at the back stays on.

### Petrol station
Seedance 2.5, 6 s, $0.78. Fog, glow and a slow camera in the hand.

![Petrol station](docs/fuel.jpg)

**Good:** light, reflections, cars and people in their places. **Not perfect:** the face is lost in the shadow of the hood, and a small sign shows nonsense.

### Railway platform
Seedance 2.5, 6 s, $0.81. Many people and a train that comes out of the fog.

![Railway platform](docs/station.jpg)

**Good:** almost everybody stands where they should, each in different clothes. **Not perfect:** the person closest to the lens was a plain cylinder without a visible face, and the model made a post out of it.

### Two newer shots
Both are in the film at the top, made with HappyWan at 480p. The person in them is real: the model got photos next to the grey video.

- **Graveyard.** 15 s, $1.26. A turn and shadow boxing. The punches land at the second we planned in Blender.
- **Garbage truck in Prague.** 10 s, $0.85. The camera flies through a gate, follows the truck and rises over the street.

For shots like these use `"body"`, `"poses"` and `"pictures"`, see the options below. The scene files and the photos are not in this repo.

## What we learned
1. **Give everybody their own clothes.** In our first test all strangers got the same blue raincoat, and the hero in yellow was there twice. Since we use `"as"` for each person, the hero was there once in every shot.
2. **People close to the lens need a head and arms.** Use `"figure": true`. A plain cylinder can become a post.
3. **Say it in the picture and in the words.** The lamps go dark in the grey video, and the prompt gives the second. Both together worked at the first try.
4. **Do not leave signs open.** Name the one text you want with `"text"`. Then ask for no other text.
5. **Pay for 480p.** Upscale only the shots you like.
6. **The grey video is billed too.** A 10 second shot costs 20 seconds. Make the grey video only as long as you need.

## HappyWan or Seedance?
| | HappyWan (Wan 4.0) | Seedance 2.5 |
|---|---|---|
| 10 s at 480p with a 10 s grey video | $0.84 | $1.29 |
| Waiting time in our tests | 7 to 15 minutes | about 3 minutes |
| Follows the grey video | yes | yes |

Prices are from Segmind in December 2026. We did not film the same scene with both, so this is not a contest.

## A product with an exact label
A video model likes to change small text. For a bottle, a can or a box we render everything in Blender instead: glass, drops, label and light. How to do it, with the numbers that worked: [docs/product-film.md](docs/product-film.md)

## A realistic car
A car has the same problem: the shape, the wheels and the plate must stay the same in every shot. Paint, light, camera, speed ramps, prices and what went wrong: [docs/car-film.md](docs/car-film.md)

[![Left: the scene in Blender. Right: the finished Porsche film](docs/porsche.webp)](https://github.com/zenkovski/blockout-to-film/releases/tag/porsche-film)

*Left: the scene in Blender. Right: the finished film, same camera. [Both videos in full quality](https://github.com/zenkovski/blockout-to-film/releases/tag/porsche-film). Car model: ["Porsche 911 GT3 2022"](https://sketchfab.com/3d-models/porsche-911-gt3-2022-39df8be273464c6980171f5758bfde97) by kevin (sohyalebret), CC BY 4.0, changed. [All authors](docs/build-a-scene.md).*

## Build your own world
How our scenes were made, where to get free models and what we learned: **[docs/build-a-scene.md](docs/build-a-scene.md)**

![Three worlds: from outside, through the camera, finished](docs/worlds.jpg)

`python assets.py find tree` searches the free models, grounds and skies of [Poly Haven](https://polyhaven.com), `python assets.py get boulder_01` downloads one and writes down where it came from.

## Show how it was built
```
blender -b --factory-startup --python buildup.py -- scenes/desert.json
blender -b --factory-startup --python buildup.py -- car.glb
```
With a scene, the boxes drop in, the camera flies its path and then you see its shot. Run `blockout.py` first. With any `.glb` model, all its parts fly together. Add `--tall` for 1080x1920.

![A car comes together from 123 parts, then the desert scene is built](docs/buildup.webp)

*Car model: ["Bmw M4 F82"](https://sketchfab.com/3d-models/bmw-m4-f82-5d392c37794441d19c65fb1a5acbb19e) by 3D Cars Studio, CC BY 4.0, colours changed.*

## Cut on the beat
```
python beats.py song.mp3 --start 11.8 --shots 4 4 2 2 1 1
```
You say how many beats each shot lasts, it says at which second to cut. It needs a song with one steady tempo and may name half or double of the tempo you feel. If so, set `--bpm`.

## Camera moves
65 moves, each with a small film and a setting you can copy, 17 looks (lens, sensor and light) and 26 tricks: **[docs/camera-moves.md](docs/camera-moves.md)**

You do not know the names? Say what the shot should feel like. [docs/pick-a-shot.md](docs/pick-a-shot.md) tells your agent which move and lens fit.

![Nine tracking moves in grey Blender scenes](docs/moves/dolly-and-tracking.webp)

| Group | Moves |
|---|---|
| **Pan and tilt** | static shot, pan right, pan left, whip pan right, whip pan left, tilt up, tilt down |
| **Zoom** | slow zoom in, slow zoom out, fast zoom in, fast zoom out, crash zoom in, crash zoom out, dolly zoom in, dolly zoom out |
| **Dolly and tracking** | dolly in, dolly out, tracking shot, follow shot from behind, reverse tracking shot, side tracking shot, low tracking shot, vehicle tracking shot, chase shot, telephoto walk, crowd tracking |
| **Side, height and around** | truck right, truck left, slider right, slider left, pedestal up, pedestal down, push past, arc right, arc left, clockwise orbit, counterclockwise orbit, parallax reveal, lazy susan, probe pass, bullet-time orbit |
| **Crane and drone** | crane up, crane down, drone push in, drone pull back, helicopter-style aerial shot, FPV dive, crane reveal, bolt cam |
| **Like a person** | handheld shot, body-mounted Snorricam, first-person view, pass-through movement |
| **Angle** | dutch angle, dutch roll, barrel roll, overhead, overhead spin, worm's-eye, high angle, over the shoulder |
| **Focus** | rack focus to the hero, rack focus away, shallow close-up |
| **Speed** | speed ramp |

## Your computer or the cloud
```
python cloud.py out/desert/real.blend 1-240 --home
python cloud.py out/desert/real.blend 1-240 --cards 5
```
The first line renders one picture at home and says how long all of them need. The second one shows the price on rented cards at [Modal](https://modal.com) and sends nothing until you add `--yes`. It is only for finished Cycles scenes, the grey video is quick at home. It stops at $5 for a run unless you change it, and it has a hard limit of $25 for a month, below the free $30.

## Copy the camera of a clip you like
```
python reference.py clip.mp4
```
It finds the cuts, makes a sheet of pictures and says how the picture moves in each half second. Then you or your agent build the same camera for your own scene. Take the technique, not the picture. Needs `pip install opencv-python numpy`, and nothing leaves your computer.

## Checking the finished shot
```
python reference.py out/desert/blockout.mp4 out/desert/film.mp4
```
This compares the movement in the grey plan with the movement in the finished film. Our desert shot went in the planned direction in 20 of 20 steps. It measures only the movement of the picture, so look at faces, hands and signs yourself.
```
python check_film.py film.mp4
python compare.py --beside both.mp4 out/desert/blockout.mp4 out/desert/film.mp4
```
The first one looks for frozen pictures, flashes, jerks and sound that is too loud. An effect you made on purpose can show up too. The second one puts the plan and the film next to each other.

## Scene file: all options
```json
{
  "seconds": 5,
  "boxes": [
    { "name": "stall", "at": [-6, 2.6], "size": [2.4, 1.0, 0.95], "copies": 5, "step": [3.2, 0] }
  ],
  "people": [
    { "at": [3.4, 1.4], "look": [3, -3], "hero": true }
  ],
  "camera": {
    "lens": 28,
    "start": { "at": [-6.2, -2.4, 1.5], "aim": [-6.2, 3, 1.4] },
    "end": { "at": [3.2, -2.4, 1.5], "aim": [3.2, 3, 1.4] }
  }
}
```
- All numbers are metres. `at` is the middle of the thing on the floor, `size` is width, depth, height.
- `z` lifts a box, for example a loaf on a counter. `copies` and `step` make a row.
- Colours: `grey`, `dark`, `red`. Use red for the one thing that matters.
- A person is a cylinder with a flat plate for the face. The hero is yellow, so the prompt can point at them.
- For a circle around somebody use `"orbit": { "center": [0, 0, 1.4], "radius": 3, "height": 1.5, "from": -90, "to": 90 }` in place of `start` and `end`.
- `"move": [0, -5]` on a person or a box: it goes that many metres during the shot, for example a walker or a train.
- In `camera`, `"handheld": 1` adds the small drift of a hand and `"steady": true` keeps one speed from the first frame to the last. Use both for slow film shots.
- `"as"` on a person says who it is. Without it, the video model likes to give everybody the same coat.
- `"zoom_to": 35` in `camera` changes the lens slowly during the shot. With `"zoom_at": [1.6, 1.9]` it happens only between these seconds, for a crash zoom.
- `"hold_size": true` in `camera` makes a dolly zoom: the lens changes with the distance, so the thing at `aim` keeps its size.
- `"roll": 14` leans the camera, plus is clockwise. `"roll": [[0, 0], [4, 90]]` turns it during the shot, as second and degrees.
- `"sensor"` is `full_frame` (the default), `super35`, `mft`, `s16` or `imax`. `"sensor_mm": 6.4` sets any width. `"anamorphic": 2` makes the view twice as wide.
- `"aperture": 2`, `"focus_at": "hero"` and `"rack_focus": {"from": "hero", "to": "kiosk", "at": [1.4, 2.4]}` say what is sharp. A target is `hero`, the name of a box, `background`, a point or metres from the lens. They go into the prompt. Add `"show_focus": true` to see the blur in the grey video too.
- `"shutter": 0.25` asks for choppy movement, `1` for long smears. 0.5 is normal. Only for the prompt.
- `"move": "dolly zoom in"` at the top of the scene puts the name into the prompt, and `film.py` shows the risk and the best length. `"crop": "9:16"` warns you if a phone crop would lose the face.
- `"flicker": [[1.4, 1.5], [5.6, 6.1]]` on a box: the lamp is off between these seconds.
- `"figure": true` on a person gives a head and two arms. Then `"arms": [6.3, 8.4]` opens the arms between these seconds, `"turn": [6.1, 8.4, 62]` turns the body by 62 degrees and `"look_up": 35` lifts the face.
- `"cut": true` on a wall or a roof hides it in the view from outside, so you can see into a room.
- For a camera with more than two points use `"path": [[second, at, aim], ...]` in place of `start` and `end`. `"walk": 1` adds the small steps of a person who carries the camera.
- A `figure` can also have `"sit": true` (set `z` to the height of the seat) and `"cap": "red"`.
- `"body": {...}` on a person makes a whole 3D person: `shirt`, `trousers`, `beanie`, `strap`, `bracelet` take a colour, `"beard": true`, `"cast": "left"`. `"prints": {"back": "a.png", "chest": "b.png", "cast": "c.png"}` puts your pictures on the shirt and the cast. `"poses": [[1, "guard", 0.8], [1.5, "slip left"], [2, "uppercut left"]]` says which pose is reached at which second, the third number is how long the way takes. There are `rest`, `guard`, `show`, `slip`, `uppercut` and `punch`, the last four with `left` or `right`, and `hold`, `hold and drink`, `hold and cheer` for somebody with the left hand on a rail. `"holds": {"right": {"picture": "bottle.png", "tall": 0.35, "profile": [...]}}` puts a bottle made from one photo into the hand. `turn` works too.
- `"shape"` on a box: `cross`, `stone`, `angel`, `tree`, `puddle`, `wheel`, `arch`, `house` or `dome`. `"lean": 8` lets a cross or a stone lean.
- `"pictures": [{"file": "front.jpg", "shows": "the person from the front"}]` in `story` sends more than one picture to the video model. Paths start at the scene file.
- `"follow": [0, 45]` in `camera` lets the camera travel with a car that has the same `move`. `"ground": 260` makes the floor bigger.
- `"fly": true` is for birds and for parts of a car. They are the only things that may float.
- `"text"` in `story` is the one text you want to see in the shot, for example on a cap.
- `overview` is the camera for the view from outside. `story` is the text for the prompt. Copy both from an example.

## What the check finds
- things that cut through each other
- things that float (a clock may hang from a roof)
- a camera that goes into an object or under the floor
- no hero, or more than one
- a hero whose face is not in the last frame

It also warns, without stopping, about a view that turns too fast, a face that is hardly ever in the picture or too small, a hero who is not sharp, and a phone crop that loses the face.

People, cars and trains that move are checked along their whole way. The camera starts and stops softly, unless you set `steady`.

## More small examples
**Tunnel.** The camera races backwards out of a tunnel, and the tunnel turns out to be a model on a table. How to use the trick: [docs/look-and-edit.md](docs/look-and-edit.md)

![Out of the tunnel](docs/tunnel.webp)

**Bakery.** The camera goes in through the door and over the counter. **Market.** It slides sideways and lamp posts fly past. **Square.** It starts at the face and rises until the person is small. All three are in [`scenes`](scenes).

![Bakery](docs/bakery.gif)

## Tests
`python -m unittest discover tests` checks the maths, the scenes, the prices against our real bills, the edit list, the beat finder and the film check. `film.py` was put together from the script that made these shots. The tests do not send anything, so the first paid run of `film.py` itself is yours.

## Credit
I learned the idea of a grey blockout with a yellow hero from the guide *Seedance 2.6 + Blender + Claude* by zadonsky00 for Higgsfield. The list of camera move names comes from [aicameramovements.com](https://aicameramovements.com/). The code, scenes, pictures and text here are my own. The Higgsfield link above is a referral link. Apart from that, this project is not connected with Higgsfield, ByteDance or Blender.

The person in the graveyard and on the garbage truck is real. All other people in the shots do not exist, they were made by the video models.

The code is MIT, see `LICENSE`.
