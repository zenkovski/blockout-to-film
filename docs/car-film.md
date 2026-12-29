# A realistic car film made only in Blender

Notes from two films we built from code: a green Porsche 911 that drives through seasons and strange worlds, and a black BMW M4 in a garage and on a mountain road. No video model. Every number here comes from those films. Take them as a start, not as a law.

![Four frames: snow, spring, water, garage](car-film.jpg)

## Why not a video model?
We tried both for the mountain shot. The video model cost less ($1.26 for 15 s at 480p), but we liked the Blender film better. In Blender the car keeps its exact shape, wheels and number plate in every shot, and you can change one shot and leave the rest.

## Order of work
1. **Find a finished car.** Do not model it. Look for a free `.glb` with a licence that allows your use, and write down the author at once.
2. **Look at its parts.** `buildup.py` shows them all flying together, so you see if wheels, brakes and glass are separate:
   ```
   blender -b --factory-startup --python buildup.py -- car.glb
   ```
3. **Plan the cut on the music.** `python beats.py song.mp3 --start 11.8 --shots 4 4 2 2 1 1` gives the seconds.
4. **Move the camera in the simple view** (Workbench). Show this version first. Most of our corrections were about the camera and the cut, and here they are free.
5. **Make one finished picture of every place.** Fix light and materials on single pictures.
6. **Render everything**, then cut, then sound.
7. **Check the result:** `python check_film.py film.mp4`, then watch it.

## Materials
- **Paint:** Principled, metallic 0.72, roughness 0.34, coat 1, coat roughness 0.018. Add flakes: a Voronoi texture at scale 1500 that tilts the normal by about 0.3. Give the coat a very weak bump, because real paint is never a perfect mirror.
- **Windows:** mix Transparent and Glossy by Fresnel (IOR 1.5). Real glass with refraction is slow, and you do not see the difference in a thin window.
- **Dirt:** a little dust low on the doors and behind the wheels. A perfectly clean car looks like a toy.
- **Ground, plants, rocks:** scanned ones, for example from Poly Haven (CC0). Mushrooms we shaped from code looked like plastic, scanned ones did not.
- **Repeating ground:** mix the texture with a second copy that is turned and has another size, and put big soft spots of light and dark over it.

## Light
- Outside: a sky photo (HDRI) at strength 0.9 to 1 and one sun in the same direction as in the photo. A low sun shows the shape of the car.
- Inside: one strong light from the side, the rest nearly dark. A wet floor doubles every lamp.
- A little haze makes the distance believable.
- Colour: AgX with "Medium High Contrast".

## Camera
- Place the camera **relative to the car**, not to the road. Then the car stays in the frame when you change its speed.
- For a circle around the car, work out the lens from the corners of the car in every frame. The whole car then always fits.
- A phone look is a 26 mm lens at about f/9, nearly everything sharp. A film look is a longer lens with blur behind the car.
- Let the camera go around in one direction over several shots. A jump from the back to the front in the other direction feels random.
- Keep one speed inside a shot. Do not add zoom, shake or swipes in the edit. Ours looked aggressive, and we took them out.

## Wheels and drifting
- A front wheel has to spin first and steer second. In Blender that is the rotation order `XYZ` with the spin on X. With the wrong order the wheel wobbles.
- After you move the points of a mesh from code, `bound_box` can be old. Read the points themselves.
- Smoke is a volume (OpenVDB). Outside in low sun it looks good. In our dark garage it looked wrong, so we cut those shots.

## Speed ramps and motion blur
- Do not slow down finished pictures if you can avoid it. Render at the exact moments the ramp needs.
- If you want to choose the ramps later, render more pictures per second with nearly no blur (shutter 0.06) and add the blur in the edit from the pictures in between.
- Render at the final frame rate. When a program makes the pictures in between, letters on a number plate start to swim. If you do it anyway, do each shot alone, or it mixes two shots at the cut.
- When you take pictures out of slow motion, blend the two closest ones. Taking only the closest one makes the movement stutter.

## Render
- Cycles with OptiX, adaptive sampling with a noise limit of 0.015 to 0.03, 96 to 128 samples for film, 256 for the dark garage.
- OpenImageDenoise with albedo and normal, prefilter "Accurate". It removes the grain in blurred places that the OptiX denoiser left.
- Save single pictures. A stopped render goes on where it ended.
- Many cards at once: work out everything random (the direction of the sun, places of trees) **before** the render and save it to a file. We did not, and the light jumped in the middle of a shot.
- On a laptop card with 6 GB run one Blender at a time.

What it cost on rented cards (Modal, 1080 x 1920). [`cloud.py`](../cloud.py) does this for your own scene:

| Film | Pictures | Cards | Time | Price |
|---|---|---|---|---|
| Drift on the mountain road, 96 samples | 453 | 8 | 6.5 min | $2.87 |
| Strange worlds, 128 samples | 406 | 5 | 12 min | $3.50 |

The bill was about 25 % higher than the time of the cards alone. A test with a few pictures makes the price look too high, because the first picture on each card is slow.

## Cut and sound
- Cut on the drum. Rounding every shot alone makes the film drift away from the music, so `beats.py` rounds from the start of the song.
- An effect on a cut needs a reason: a flash into another world is good, the same flash on every cut is not. White lines on a dark shot look like a mistake.
- For the engine use one real recording that goes through. Changing the sound with every shot tells the ear that it is fake.

## Before you publish
- Name the authors of the models. Ours, all CC BY 4.0: ["Porsche 911 GT3 2022"](https://sketchfab.com/3d-models/porsche-911-gt3-2022-39df8be273464c6980171f5758bfde97) by kevin (sohyalebret), ["Bmw M4 F82"](https://sketchfab.com/3d-models/bmw-m4-f82-5d392c37794441d19c65fb1a5acbb19e) by 3D Cars Studio. We changed paint, plates and lights. The models are not in this repo.
- The films are private practice. Porsche and BMW have nothing to do with them. For an advert you need the permission of the brand, and for the music too.
