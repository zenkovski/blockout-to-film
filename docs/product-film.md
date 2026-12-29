# A product film made only in Blender

For a product whose label must be exact. No video model, no price per second. These are notes from a beer advert we built from code: a bottle, a mug, 10,000 drops, 10 seconds, 9:16.

## Order of work
1. **Get the facts.** A flat file of the label from the client, photos from all sides and the real size in millimetres. Do not guess text on a label.
2. **Build the product from its outline.** Bottles, cans, jars and glasses are one curve turned around an axis. Work in centimetres, 1 unit = 1 cm.
3. **Make four still pictures** at 40 % size and 96 samples: the top, the side, the label, the whole product. Look at them and fix the light first.
4. **Make the camera move** in the simple view (Workbench). It takes seconds per frame, and boring movement is easy to see there.
5. **Render the film**, then add the sound.

## Materials that worked
- **Glass:** Principled, transmission 1, IOR 1.5, with an inner and an outer wall. The drink is its own mesh and goes 0.02 cm into the glass, so there is no air gap.
- **Colour of a drink:** put it into Volume Absorption, not into the surface. For a lager: colour (1, 0.80, 0.05), density 0.5 per cm.
- **Shadows of glass and water:** mix the shader with a Transparent one through Light Path, Is Shadow Ray. Without it every drop throws a black spot on the label.
- **Label:** a thin sheet 0.025 cm above the glass. Use a second black and white picture for gold foil: metallic 0.8, roughness 0.2 and a small bump.
- **Drops:** 5 different flat drop shapes, thousands of copies, many tiny and few big ones. Do not let them overlap. Big ones are longer downwards.
- **Colours on the screen:** Khronos PBR Neutral keeps a golden drink golden. AgX turned the bright parts pink.

## Light
- Two tall narrow lights behind the product, left and right. They draw the bright edges of the glass.
- One warm light behind, so the drink glows. Keep it weak, or the drink loses its colour.
- One soft light in front for the label and one more for the gold.
- Small lamps far away become soft circles. Hide the area lights from the camera.

## Camera
- Start very close on a detail and end on the whole product.
- Lean the camera while it slides along the bottle: `roll` from 30 to 85 degrees and back to 0. The bottle seems to lie down, and the end feels like a landing.
- Focus on the surface in the middle of the picture, not on the axis of the bottle. Work it out for every frame.
- At 1 unit = 1 cm, blur needs an f-stop of about 0.06 to 0.1.
- Motion blur with a shutter of 0.25. More hides the details.

## Render
- Cycles with OptiX, adaptive sampling, OptiX denoiser, 160 samples or more. Grain in the soft edges means too few samples.
- A laptop RTX 3060 needed about 8 seconds for a frame of 724 x 1286 and about 30 seconds for 1080 x 1920. Ten seconds are 240 frames.
- Save single pictures, not a video. A stopped render can go on where it ended.

## Sound
- Short real sounds make the picture believable: a cap, fizz, drops, a splash, one clink at the end. Put them on the exact second.
- One low hit on the first frame, a whoosh when the camera turns, music underneath.
- Bring the mix to -14 LUFS with peaks under -1 dB. An agent cannot hear, so a person has to listen before it goes out.

## Before you publish
- Use the name, label or logo of a real brand only with permission of the owner.
- Say it when a product is made up.
