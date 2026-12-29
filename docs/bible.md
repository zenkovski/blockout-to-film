# The 3D bible

Everything we know about making realistic film shots with Blender and an AI agent, in one place. You do not have to read it from start to end. Find your question, or give the whole page to your agent.

New to all this? [Start here](../START.md) · [Začni tady (česky)](../START.cs.md)

| I want to | Go to |
|---|---|
| find a car, a house, a tree | [1. Models](#1-models) |
| build a place | [2. Environments](#2-environments) |
| make things look real | [3. Materials](#3-materials) and [4. Light](#4-light) |
| move the camera | [5. Camera](#5-camera) |
| move cars, people, smoke | [6. Motion](#6-motion) |
| let an AI video model follow my motion | [7. Motion control with AI](#7-motion-control-with-ai) |
| render without waiting for days | [8. Render](#8-render) |
| make it look like cinema: composition, light, effects | [Look and edit](look-and-edit.md) |
| learn Blender from good videos | [Tutorials](look-and-edit.md#9-tutorials-worth-your-time) |
| cut, add music and effects | [9. Edit and sound](#9-edit-and-sound) |
| know why it looks wrong | [10. What is wrong with my picture?](#10-what-is-wrong-with-my-picture) |

![Three worlds: seen from outside, through the camera, finished](worlds.jpg)

## The seven rules
1. **Find it before you make it.** A good free model beats days of modelling.
2. **Grey first.** Camera and timing in the simple view, where a change costs nothing.
3. **One hero.** Everything else helps it.
4. **One strong light**, then a little of everything else.
5. **Nothing is clean.** Dust, leaves, scratches, haze.
6. **Compare with a real photo**, side by side, after every picture.
7. **Change one thing at a time.**

## 1. Models
**[Sketchfab](https://sketchfab.com) is the first place to look for a hero:** cars, buildings, animals, machines. Both cars in our films came from there. You need a free account to download.

How to pick a good one:
1. Search in English and switch on **Downloadable**. Sort by likes.
2. Turn the model around in the browser. Look at wheels, lights, windows and the inside. Zoom to the edges: soft round edges look real, sharp ones look like a game.
3. Look at the wireframe view. Our Porsche has 2.6 million triangles and holds up in close shots. A small game model is only good for the background.
4. Read the licence. **CC BY**: name the author. **CC0**: free for all. **NC**: no paid work. "Editorial": no adverts.
5. Download **glTF / GLB**. Write down name, author, link and licence at once.
6. See if wheels, brakes and glass are separate parts: `blender -b --factory-startup --python buildup.py -- car.glb`

| What | Best place |
|---|---|
| The hero: car, building, animal, machine | Sketchfab |
| Trees, rocks, plants, ground, sky | [Poly Haven](https://polyhaven.com), CC0. `python assets.py find tree` |
| More ground and materials | [ambientCG](https://ambientcg.com), CC0 |
| Many small things at once, without an account | [Objaverse](https://huggingface.co/datasets/allenai/objaverse), older free Sketchfab models. Check each licence |
| People | [MakeHuman](http://www.makehumancommunity.org), its characters are CC0 |
| Real sounds | [freesound](https://freesound.org), check each licence |

Do not run programs that come with a model. Stay away from models ripped out of games.

## 2. Environments
Build every place in the same order. Look through the camera after each layer.

1. **Ground.** A big plane with small bumps. A flat ground looks fake.
2. **The way.** A road, a path, a floor with lines. It leads the eye to the hero.
3. **Close:** grass, stones or leaves near the lens. They give speed and depth.
4. **Middle:** the hero and what touches it.
5. **Far:** trees, houses, mountains. Simple ones are enough, haze hides them.
6. **Sky.** A photo of a real sky (HDRI). It also gives most of the light.
7. **Air.** A little haze. Far things get paler, and the picture gets deep.

**Tricks for all places**
- Scatter with instances: 3 or 4 models, thousands of copies, each with its own size and turn. Copies share memory.
- Grow things in groups with gaps. An even spread looks like wallpaper.
- Keep a ring free where the camera flies.
- Use real sizes in metres: car 4.5 m long, door 2 m, floor of a house about 3 m, road lane about 3 m.
- Hide the repeat of a ground texture: a second copy, turned and with another size, and big soft spots of light and dark.

**Recipes from our films**

| Place | How |
|---|---|
| **Winter forest** | Snow ground, bare trees, dry grass that sticks out, tyre tracks. Snow on every surface of the car that looks up. Bright grey sky, weak sun |
| **Autumn road** | Ground with fallen leaves, red trees, single leaves on the car. Low sun, pink sky |
| **Mountain road** | Draw one line for the road. Ground, white lines, crash barriers and trees all follow that line. Rocks far away. Low warm sun from the valley |
| **Dark garage** | Concrete walls and floor from scans, stains that run down, numbers on the pillars. One warm lamp through slats from the side, old greenish tubes far behind, wet spots on the floor |
| **Bright garage** | The same room with rows of white tubes on the ceiling. The lamps draw lines into the paint, that is the whole effect |
| **Rain at dusk** | Heavy clouds with one lighter strip at the horizon, a bluish light, wet road. A drop is a thin line, not a ball |
| **Car on water** | A flat mirror to the horizon with tiny waves, small bow waves behind the wheels, low islands far away |
| **Overgrown city** | Ruined houses, ivy that hangs from windows and crawls over the car, rust near the ground, green-grey haze |
| **Dream worlds** | Take a normal thing and make it huge: mushrooms, chess pieces, a moon. Everything else stays real |

More about each world: [build-a-scene.md](build-a-scene.md)

## 3. Materials
Start values for the Principled material in Blender. Real scans are always better than numbers.

| Material | Values that worked |
|---|---|
| Car paint | metallic 0.72, roughness 0.34, coat 1, coat roughness 0.018, fine flakes, very weak bump in the coat |
| Black plastic | nearly black (0.018), roughness 0.55 |
| Chrome | grey 0.62, metallic 1, roughness 0.12 |
| Thin window | Transparent and Glossy mixed by Fresnel, IOR 1.5 |
| Bottle, drink, drops | real glass, see [product-film.md](product-film.md) |
| Calm water | dark blue under a glossy layer, roughness 0.018, mixed by Fresnel |
| Wet floor | the same floor, but roughness goes down in the low places |
| Dirt | dust low on the body and behind the wheels, mixed with noise so it has no edge |

Never use pure black or pure white. Give everything a little variation in roughness: that is what you see on real things.

## 4. Light
**Outside**
- Sky photo at strength 0.9 to 1, plus a sun from the same side. The sun is what makes shadows sharp.
- A low sun (15 to 30 degrees) shows shapes. At noon everything looks flat.
- Warm sun and cool shadows look like film.

**Inside**
- One strong light from the side. Let most of the room stay dark.
- Long thin lights above the car draw its lines. Hide them from the camera.
- Something weak from the other side, as if the light came back from a wall.

**Air:** haze as a volume with density around 0.0085 in a garage. You should feel it, not see it. Double is already smoke.

**Colour:** AgX with "Medium High Contrast". For a golden drink Khronos PBR Neutral.

## 5. Camera
You can say it in normal words. [pick-a-shot.md](pick-a-shot.md) turns "I want to feel small" into a move and a lens. All 65 moves with small films: [camera-moves.md](camera-moves.md)

- **Always start with the grey scene:** `blockout.py` checks if the camera goes through a wall or too fast.
- Tie the camera to the hero, not to the ground, when the hero moves.
- Choose the composition first: [ten of them in one table](look-and-edit.md#1-composition).
- Surprise with size: [out of a tunnel that is only a model](look-and-edit.md#5-a-camera-that-surprises).
- One move for one shot. Soft start, soft stop, or cut while it moves.
- Go on in the same direction in the next shot.
- Lens: 24 to 28 mm close and wild, 35 to 50 mm normal, 85 mm and longer calm and expensive.
- Blur behind the hero: focus on its surface, and check the focus in every frame.
- Hand movement: use a recorded one, for example from the free add-on Camera Shakify, and only a little.
- Motion blur: shutter 0.5 is normal film.

Seen a shot you like? `python reference.py clip.mp4` reads its camera. Take the technique, not the picture.

## 6. Motion
**Car**
- A wheel turns by distance divided by its radius. Radius 0.35 m and 1 m of road are 2.86 radians. A wrong speed is easy to see.
- Steer first in your head, then in the numbers: the wheel spins around its own axis after it was steered.
- Drift: the car points into the curve, the front wheels point out of it. Lean the body a little to the outside.
- Brake: the nose goes down. Start: the tail goes down. One or two degrees are enough.

**Smoke, dust, fog**
- Volume with density around 5, light grey, anisotropy 0.45. It needs light from behind or the side.
- It has to stay in the world while the car leaves. Smoke that travels with the car is the usual mistake.
- It looked good in the sun and bad in our dark garage.

**Leaves, butterflies, birds**
- Every one needs its own start time. The same rhythm looks like a machine.
- Make them smaller than you think.

**People**
- Crowds: [free add-on and what to avoid](look-and-edit.md#8-crowds).
- Close people are the hardest part. Film them with a video model, or keep them far away, dark or from behind.
- Use recorded movement. Check who owns it: dances taken out of games are not free.
- In a grey scene `"poses"` and `"arms"` are enough to plan the timing, see the [scene options](../README.md#scene-file-all-options).

**Speed ramps:** plan them before the render. How: [car-film.md](car-film.md#speed-ramps-and-motion-blur)

## 7. Motion control with AI
A video model can take the movement from a grey video and draw the rest. That is the main idea of this repo.

1. Build the grey scene and render it: `blockout.py`.
2. `prompt.py` writes the text for the same scene.
3. Give both to a model that accepts a **reference video**. We used HappyWan and Seedance 2.5.
4. Check if it followed: `python reference.py out/<name>/blockout.mp4 out/<name>/film.mp4`

| The model keeps | The model changes |
|---|---|
| the way of the camera | small text, logos, number plates |
| where people and things stand | the exact shape of a car |
| when something happens | faces, if you give no photo |

- Say the move in the video **and** in the words.
- Colour helps: one yellow hero, one red thing.
- Add 3 to 5 finished pictures from Blender as extra references. Our mountain film kept all its cuts that way.
- Test at 480p. It costs money every time, so ask for the price first.

**Blender or AI?** An exact car or product: Blender. People, crowds, weather: AI. Both in one film works too.

## 8. Render
- First one picture, then one picture for each second, then all of them.
- Cycles, 96 to 128 samples, OpenImageDenoise with "Accurate".
- `python cloud.py scene.blend 1-240 --home` measures your computer. Without `--home` it shows the price in the cloud.
- Save single pictures, never a video.
- Render at the final size and frame rate. Making pictures bigger or smoother later damages text.
- Costs and times from our films: [car-film.md](car-film.md#render)

## 9. Edit and sound
- `python beats.py song.mp3 --shots 4 4 2 2` gives cuts on the beat.
- Long shots at the start, shorter ones when the drums come. Let one shot breathe before the end.
- For a loop, the last picture has to meet the first one.
- Calm film: two or three effects in all, no fake zoom, no shake. Hard sport edit: many effects, each on a beat. [Both styles and a list of effects](look-and-edit.md#6-the-edit)
- Free pages for effects: [makingitmove.xyz](https://makingitmove.xyz/) and [geometric-art.com](https://geometric-art.com).
- **Lens look at the end:** a weak glow around bright lamps, corners a little darker, a very fine grain, the smallest bend of the picture. Then take half of it. Our first tries had too much of it.
- One real recording for the engine. Music you do not own is only for private tests.
- `python check_film.py film.mp4` finds frozen pictures, jerks and loud sound.
- `python buildup.py` and `compare.py` make the "how it was built" video. People love it.

## 10. What is wrong with my picture?
| It looks like | Reason | Try |
|---|---|---|
| a toy | too clean, everything sharp, wrong size | dust, real metres, a longer lens, a little blur |
| a game | even light, no haze, hard edges | one strong light, darker shadows, haze, rounder edges |
| plastic | one roughness everywhere, bright colours | scanned textures, less colour, variation |
| flat | light from the front, nothing close to the lens | light from the side, grass or stones in front |
| it floats | no contact shadow, wrong height | put it on the ground, dirt and grass around the wheels |
| wallpaper | the ground repeats | a second turned texture, big soft spots |
| grainy in the blur | too few samples or the fast denoiser | more samples, OpenImageDenoise |
| the light jumps | something random was worked out new | fix the random numbers and save them |
| wheels slide | wheel speed is wrong | distance divided by radius |
| it stutters | pictures left out in slow motion | blend two pictures, or render more |
| black holes under glass | glass throws a full shadow | let shadow rays through, see [product-film.md](product-film.md) |

## Messages for your agent
Copy one and change the words.

**A new world**
```
Read docs/bible.md. Build a scene: [place, time of day, mood].
The hero is [car / product / person]. Find free models and tell me licence and size.
Show me the simple version from outside and through the camera first.
```
**More real**
```
Compare this picture with the photo I sent. Name the three biggest differences.
Fix only the first one, then show me both next to each other.
```
**A camera like in a clip**
```
Read the camera of this clip with reference.py. Build the same movement for my scene in grey.
```
**Before I pay**
```
Tell me the time and the price at home, in the cloud and with a video model. Wait for my yes.
```

## All chapters
- [Build a scene](build-a-scene.md): how our worlds were made
- [Look and edit](look-and-edit.md): composition, light, sky, effects, tutorials
- [Car film](car-film.md): paint, drift, speed ramps, costs
- [Product film](product-film.md): bottles, labels, drops
- [Pick a shot](pick-a-shot.md) and [all camera moves](camera-moves.md)
- [Instructions for agents](../AGENTS.md)

Models in the picture: see [who made them](build-a-scene.md#who-made-the-models).
