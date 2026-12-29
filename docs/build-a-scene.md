# How our scenes were built, and how to make your own

*A chapter of the [3D bible](bible.md).*

You do not have to model anything. We take finished free things, put them in the right place and spend the time on camera and light. Your AI agent can do every step here.

![Three worlds: seen from outside, through the camera, finished](worlds.jpg)

*Left: the scene from outside with the path of the camera. Middle: the simple view through the camera. Right: the finished picture.*

![How the Porsche scenes were built](worlds.webp)

## The recipe
1. **Collect 3 to 5 pictures** of the mood you want. Write down what makes them work: colour, light, what is near and what is far. Do not copy them.
2. **Put the main thing in the middle.** One good model, for example a car. Everything else only helps it.
3. **Build in layers:** ground, road, things close to the camera, things in the middle, things far away, sky.
4. **Set the camera** in the simple view and watch the movement. Look at it before you make anything pretty.
5. **Light last.** One main light, a sky photo, a little haze.
6. **Render one picture**, put it next to your mood pictures and fix the biggest difference. Repeat.
7. **Render the film.** At home or in the cloud, see [START.md](../START.md).

## Where to get things for free
| Place | What | Licence |
|---|---|---|
| **[Sketchfab](https://sketchfab.com)** | **the best place for the hero:** cars, buildings, animals. Filter by "Downloadable". Free account | look at every model. CC BY means you must name the author |
| [Poly Haven](https://polyhaven.com) | the best place for everything around it: trees, rocks, plants, ground, skies | CC0: use it for anything |
| [Objaverse](https://huggingface.co/datasets/allenai/objaverse) | many of the free Sketchfab models, without an account | the licence of every model is in the list |
| [ambientCG](https://ambientcg.com) | ground and materials | CC0 |
| [freesound](https://freesound.org) | real sounds, for example engines | look at every sound |

The agent can search Poly Haven by itself:
```
python assets.py find tree
python assets.py get boulder_01
```

**Before you use a model:**
- Read the licence. "NC" means no paid work. "Editorial" means no adverts.
- Write down name, author, link and licence at once. Later nobody finds it.
- Take `.glb` or `.gltf`. Do not run programs that come with a model, and do not open a strange `.blend` with scripts switched on.
- Stay away from models ripped out of games, even when somebody calls them free.
- See if the parts are separate: `buildup.py` with the model shows it.

## What is in our worlds
| World | Ground | Around the car | Sky and light |
|---|---|---|---|
| **Snow** | snow with tyre tracks | bare trees, some dry grass, snow on the car | bright grey winter sky, weak sun |
| **Autumn** | path with fallen leaves | red trees, leaves on the car | pink evening sky, low sun |
| **Flowers** | meadow with a dirt road | small flowers in many colours, blue butterflies | rainbow, pink clouds |
| **Overgrown city** | path under plants | ruined houses, ivy and rust on the car | grey haze |
| **Moons** | red field | mountains far away | two big pale moons, stars |
| **Mushrooms** | meadow | toadstools as tall as houses | pink haze |
| **Chess** | black and white squares | chess pieces as big as trees | blue sky with clouds |

The trick behind most of them: **take a normal thing and make it huge.** A mushroom, a chess piece, a moon. The car stays real, so the eye believes the rest.

## What we learned the hard way
- **Look for a model before you make one.** Mushrooms from code looked like plastic. Scanned ones looked real at once.
- **Do not hide the hero.** Our first flowers and ivy covered the car. Less was better. The first butterflies were as big as birds.
- **Repeat with changes.** One flower model, thousands of copies, each with its own size and turn. Three or four different trees are enough for a forest.
- **Keep the path of the camera free.** We left a ring without tall things, or a tree flies through the lens.
- **Put things on the ground, not in it.** Check the real size: a car is about 4.5 m long and 1.3 m high.
- **Clean looks fake.** Leaves, dust, snow, tyre tracks and haze help more than a better model.
- **Change one thing at a time** and compare it with the last picture.
- **Big models need memory.** Ruins did not fit on a card with 6 GB. Use smaller textures (1k or 2k) or the cloud.

## Send this to your agent
```
Read docs/build-a-scene.md and docs/car-film.md.
I want a scene like this: [describe it or add a picture].
Find free models, tell me the licence and the size, and build the simple version first.
Show me one picture from outside and one through the camera before you add light.
```

More about paint, light and render: [car-film.md](car-film.md).

## Who made the models
Seen in the pictures here, all CC BY 4.0 and changed by us: "Porsche 911 GT3 2022" by kevin (sohyalebret), "Fly Agaric Mushroom" by timothyhsu, "Toadstool" by alesya3d, "Amanita muscaria mushroom" by JevinJ, "Musmirė - Amanita muscaria" by mantasT, "Blue butterfly 3d model" by AriaFoxMagic, "Chess Kit" by brownb23, "Ruin Building" by nermin, "Ruined buildings pack - Free download" by tobiasherbers2. Trees, plants, ground and skies are from Poly Haven, CC0. The models are not in this repo. Porsche has nothing to do with these films.
