# Look and edit: what quality work has in common

*A chapter of the [3D bible](bible.md).* Notes from reels and tutorials we took apart, with links to the people who made them. We copy the technique, never the picture.

## 1. Composition
Pick **one** of these for every shot. Say its name to your agent, it knows them all.

| Name | What it is | Good for |
|---|---|---|
| **Symmetry** | the hero exactly in the middle, both sides the same | power, order, a car from the front |
| **Leading lines** | road, rails or lamps point at the hero | depth, a way to go |
| **Vanishing point** | all lines meet in one point | streets, tunnels, garages |
| **Rule of thirds** | the hero on a line at one third | a calm wide shot |
| **Negative space** | much empty room on one side | loneliness, or a place for text |
| **Frame in a frame** | look through a door, a window, an arch | secrets, a clear focus |
| **Depth** | something soft in front, the hero, something soft behind | the quickest way to look like film |
| **Over the shoulder** | a dark shoulder in front of the person we look at | talks |
| **Silhouette** | a dark hero in front of a bright place | entrances, mystery |
| **Spiral** | stairs or curves that turn into the hero | a look from above |

Quick test: make the picture as small as a stamp. If you still see at once what matters, it works.

Seen at: [The art of composition](https://www.instagram.com/reel/De8cSIFM8sH/) by itsfaheemworld, [The power of composition](https://www.instagram.com/reel/De0isd0pD-C/) by jxframes

## 2. Light: place the shadows
From [Cinematic Lighting in Blender](https://www.youtube.com/watch?v=si7UAgvBd4Y) by Polyfjord:
- Do not ask "where is it too dark?". Ask **"where do I need a shadow, so that the shape is easy to see?"**
- Start with the world light at zero and **one big area light**, a little above and a little **behind** the hero, tilted. It draws a bright line on the shoulders or the roof of the car.
- Light from behind hides things: mystery. Light from the camera side shows everything: flat, like a flashlight.
- A small light makes hard shadows, a big one soft shadows.
- Add a second light only when you know what for.

## 3. Sky and air
From [Realistic Blender Sky Without HDRIs](https://www.youtube.com/watch?v=v6iILlRZ-vE) by cgslav:
- Blender 5 has a Sky Texture with **multiple scattering**. It gives very real light and shadows. Use it as the base.
- It has no clouds. Put a big plane far behind the scene with a photo of a sky, or with a Noise Texture (detail 15) and a Color Ramp as alpha. Let it glow a little.
- **Fade the clouds near the horizon** with a Gradient Texture. Hard clouds at the horizon look fake.
- Mix a little colour of the ground into the lowest part of the sky, then add thin haze. Now ground and sky belong together.
- For a car or a product use an HDRI: shiny things need something to reflect.

From [The Easiest Way to Make Space Scenes](https://www.youtube.com/watch?v=tpwVSAN6SkI) by WillUrquhart3D:
- Space has no air: one very hard sun (strength 10 to 15), black shadows. A second light of 0.1 in the colour of the planet shows the dark side.
- Stars: Voronoi Texture at scale 300 with a Color Ramp. A second one with another scale for big stars.
- A weak glow on bright things in the compositor.

## 4. Big landscapes
From [Making a Large-Scale Medieval Castle Environment](https://www.youtube.com/watch?v=CnwecP25Hto) by That3dGuy:
- Three separate layers: near with full detail, middle, far. Trees far away need only about 30,000 polygons, near ones have a million.
- Block the big shapes out first, then ask **why** the thing stands there. A castle needs a flat top and a hill around it.
- A path: mix two dirt textures with noise, paint where the grass grows over it, and use the same mask to place the grass.
- Give every tree its own small change of colour.
- Put trees **behind the camera**, so their shadows fall into the picture.
- Pattern made only by noise looks like a computer did it. Paint the damage where water and feet would really go.

## 5. A camera that surprises
The reel that made us want this: [La Grande Finale 2026](https://www.instagram.com/reel/Dfhnie8sYs6/) by metro.gorkovskaya. It lasts 17 seconds and has only seven or eight shots.

**What it does**
1. The camera races backwards through a metro tunnel. The tunnel is the inside of something much bigger. **You think you know where you are, then the size changes.**
2. The camera leans while it moves and is straight again when it stops.
3. Very fast, then nearly still. The title comes only when the camera is still.
4. A train crosses the picture and carries the cut.
5. A flight through a crowd ends on one closed eye. It opens, and the next scene is a reflection in it.
6. Empty seats fill with people in one second.
7. Each scene has **one colour**: cold green metal, then red. The same two fonts and the same yellow hold it all together.

**Try the first trick:** [`scenes/tunnel.json`](../scenes/tunnel.json) goes from a tunnel to a table in a workshop.
```
blender -b --factory-startup --python blockout.py -- scenes/tunnel.json
```
![From inside the tunnel to the table it stands on](tunnel.webp)

**Other ways to change the size:** out of a keyhole, a headlight, an engine, a ring, a phone, a drop of water, the pupil of an eye.

## 6. The edit
Two styles. Choose before you start, and do not mix them.

| | Calm film | Hard edit |
|---|---|---|
| Like | our car films | the sport reels below |
| Movement | comes from the 3D camera | also zooms, shakes, flashes in the edit |
| Shots | 1 to 4 seconds | some of 2 to 5 frames, then a long one |
| Effects | two or three in the whole film | many, but each on a beat |
| Rule | keep one direction | always give a breather after a storm |

**Effects and what they are for**

| Effect | What you see | Use it |
|---|---|---|
| Black and white zoom | a hard picture without grey rushes at you | first second, to stop the thumb |
| Low shutter | long smears | speed, change of place |
| Flash cut | 1 to 3 frames of another picture, often inverted | on a drum |
| Silhouette with glow | only the shape of the hero | before the face or the logo |
| Tracking boxes | thin boxes and numbers stick to things | technical look, once |
| Glitch text | letters break for some frames | title, very short |
| Dots (After Effects: CC Ball Action) | the picture falls into balls | change of material |
| Scale wipe | the edge of the picture is pulled into long lines | title or last shot |
| Shake cut | the picture hits and stops | on a hit in the music |
| Slow motion wide | the hero is small, time stops | the breather |
| Hero shot | still, clean, whole | the end |

**The pattern behind good edits:** a hook in the first second, quick cuts, a slow wide shot, quick cuts again, hero shot. The slow parts make the fast ones feel fast.

**One colour:** the sport edit we looked at is black and white, and only the product is red. You never have to search for it.

**Sound carries half of it.** Watch your edit without sound, then listen without the picture. Both have to work.

Seen at: [Viral video breakdown](https://www.instagram.com/reel/DgIS6-8B3Kw/) by willrvail (he takes apart an edit by cinema.n1ck), [Oakley edit](https://www.instagram.com/reel/DgiGRlJq_mq/) by odd.filmz

## 7. Free pages for effects
- **[makingitmove.xyz](https://makingitmove.xyz/)**: our first stop for ideas and moving effects.
- **[geometric-art.com](https://geometric-art.com)**: turns a photo or a video into moving graphics: lines, dots, boxes, grids, print dots, also to the beat. It runs in the browser without an account. [How to use it](https://geometric-art.com/en/manual). We have not finished a film with it yet.

## 8. Crowds
- **[People Going Places](https://www.cgchannel.com/2024/09/people-going-places-is-a-lightweight-free-blender-crowds-add-on)** by Ogjee is a free crowd add-on. The article has the link to the author. We have not tested it in Blender 5.
- **[Procedural Crowds](https://superhivemarket.com/products/procedural-crowds)** by Difffuse Studio is sold in a shop. Some reels offer the Pro version "for free" if you write a comment. Do not take that file: get add-ons only from the author. An add-on is a program and can do anything on your computer.
- Without an add-on: 5 to 10 people models, hundreds of copies, each with its own turn, size and start time. Keep them far away or dark.

## 9. Tutorials worth your time
| Learn | Video |
|---|---|
| Light, watch this first | [Cinematic Lighting](https://www.youtube.com/watch?v=si7UAgvBd4Y), Polyfjord, 15 min |
| Sky | [Realistic Sky Without HDRIs](https://www.youtube.com/watch?v=v6iILlRZ-vE), cgslav, 11 min |
| Fog and light beams | [Photoreal Volumetrics](https://www.youtube.com/watch?v=0xZby2ObL6o), Nico Linde, 5 min |
| Landscape | [Medieval Castle Environment](https://www.youtube.com/watch?v=CnwecP25Hto), That3dGuy, 26 min |
| Space | [Space Scenes](https://www.youtube.com/watch?v=tpwVSAN6SkI), WillUrquhart3D, 9 min |
| Film effects | [Recreating Doctor Strange VFX](https://www.youtube.com/watch?v=1amF6UAJLfE), Bad Normals, 19 min |
| Title sequence, a whole project | [Show Title Design](https://www.youtube.com/watch?v=oU3l9myRwHg), CrossMind Studio, first of a series |
| Abstract shapes | [Fractals with Geometry Nodes](https://www.youtube.com/watch?v=bHWvVtuLJkM), CrossMind Studio, 8 min |
| Ornaments | [Radial Arrays](https://www.youtube.com/watch?v=Tpy9syDJggM), Zac Farmer, 10 min |

The lists came from reels by [picsbymind](https://www.instagram.com/reel/DfFUstConIH/) and [zacfarmerart](https://www.instagram.com/reel/Dcvdw5Ps-ur/).

You do not have to watch them all. Send one link to your agent and write: "Read the subtitles of this video and use it for my scene."

## 10. Is it good enough?
Ask these before you show a film to anybody:
1. Do I know after one second what it is about?
2. Can I name the composition of every shot?
3. Is there one main colour?
4. Is there one strong light, and do I see the shape?
5. Is there a surprise?
6. Is there a slow moment?
7. Does the last picture stay for at least a second?
