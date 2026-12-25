# Camera moves

65 moves you can build, and 26 tricks for the prompt or the edit. Every small film below is our own grey Blender render.

**How to use it:** copy the `camera` line into your scene. Then change the numbers to fit your place. `at` is where the camera is, `aim` is what it looks at, in metres. In these examples the hero stands at `[0, 0]` and looks at the camera from there.

Write the English name of the move into the `action` text of your scene too. The video model then gets it as a picture and as words.

**Risk** says how often a video model gets the move wrong. It is our estimate: we paid for only a few of these moves. The seconds are a good length for one shot.

You do not know the name of what you want? Go to [pick-a-shot.md](pick-a-shot.md).

This page is made by `python moves.py` from [`moves.json`](../moves.json).

## Pan and tilt

![Pan and tilt](moves/pan-and-tilt.webp)

**Static shot.** Nothing moves but the people. Good for a joke, a portrait or a calm start.
```json
"camera": {"lens": 35, "start": {"at": [0.4, -4.5, 1.6], "aim": [0, 0, 1.45]}, "end": {"at": [0.4, -4.5, 1.6], "aim": [0, 0, 1.45]}}
```

Risk: low. Length: 3 to 8 s.

**Pan right.** The camera stands and turns to the right. Shows a place and ends on the hero.
```json
"camera": {"lens": 35, "start": {"at": [0, -5, 1.6], "aim": [-6, 0, 1.4]}, "end": {"at": [0, -5, 1.6], "aim": [0, 0, 1.45]}}
```

Risk: low. Length: 3 to 6 s.

**Pan left.** The same to the left.
```json
"camera": {"lens": 35, "start": {"at": [0, -5, 1.6], "aim": [6, 0, 1.4]}, "end": {"at": [0, -5, 1.6], "aim": [0, 0, 1.45]}}
```

Risk: low. Length: 3 to 6 s.

**Whip pan right.** A very fast turn. Good to hide a cut or to react to a sound.
```json
"camera": {"lens": 35, "path": [[0, [0, -5, 1.6], [-5, -3.5, 1.4]], [1.55, [0, -5, 1.6], [-5, -3.5, 1.4]], [1.6, [0, -5, 1.6], [-5, -3.5, 1.4]], [1.9, [0, -5, 1.6], [0, 0, 1.45]], [1.95, [0, -5, 1.6], [0, 0, 1.45]], [4, [0, -5, 1.6], [0, 0, 1.45]]]}
```

Risk: high. Length: 2 to 4 s. The model often smears it. Easier: film two shots and hide the cut in the blur.

**Whip pan left.** The same to the left.
```json
"camera": {"lens": 35, "path": [[0, [0, -5, 1.6], [5, -3.5, 1.4]], [1.55, [0, -5, 1.6], [5, -3.5, 1.4]], [1.6, [0, -5, 1.6], [5, -3.5, 1.4]], [1.9, [0, -5, 1.6], [0, 0, 1.45]], [1.95, [0, -5, 1.6], [0, 0, 1.45]], [4, [0, -5, 1.6], [0, 0, 1.45]]]}
```

Risk: high. Length: 2 to 4 s. The model often smears it. Easier: film two shots and hide the cut in the blur.

**Tilt up.** From the ground up to the face. Makes the hero look important.
```json
"camera": {"lens": 35, "start": {"at": [0, -4.5, 1.5], "aim": [0, -2.5, 0]}, "end": {"at": [0, -4.5, 1.5], "aim": [0, 0, 1.45]}}
```

Risk: low. Length: 3 to 6 s.

**Tilt down.** From the sky or a roof down to the hero. Shows the place first.
```json
"camera": {"lens": 35, "start": {"at": [0, -4.5, 1.5], "aim": [0, 6, 7]}, "end": {"at": [0, -4.5, 1.5], "aim": [0, 0, 1.45]}}
```

Risk: low. Length: 3 to 6 s.

## Zoom

![Zoom](moves/zoom.webp)

**Slow zoom in.** The camera stands, only the lens changes. Quiet tension.
```json
"camera": {"lens": 28, "start": {"at": [0, -5, 1.6], "aim": [0, 0, 1.5]}, "end": {"at": [0, -5, 1.6], "aim": [0, 0, 1.5]}, "zoom_to": 50}
```

Risk: low. Length: 4 to 10 s.

**Slow zoom out.** Starts close and slowly shows where we are.
```json
"camera": {"lens": 50, "start": {"at": [0, -5, 1.6], "aim": [0, 0, 1.5]}, "end": {"at": [0, -5, 1.6], "aim": [0, 0, 1.5]}, "zoom_to": 28}
```

Risk: low. Length: 4 to 10 s.

**Fast zoom in.** One second. Says: look at this.
```json
"camera": {"lens": 28, "start": {"at": [0, -5, 1.6], "aim": [0, 0, 1.5]}, "end": {"at": [0, -5, 1.6], "aim": [0, 0, 1.5]}, "zoom_to": 60, "zoom_at": [1.5, 2.5]}
```

Risk: medium. Length: 2 to 4 s.

**Fast zoom out.** One second back to the whole place.
```json
"camera": {"lens": 60, "start": {"at": [0, -5, 1.6], "aim": [0, 0, 1.5]}, "end": {"at": [0, -5, 1.6], "aim": [0, 0, 1.5]}, "zoom_to": 28, "zoom_at": [1.5, 2.5]}
```

Risk: medium. Length: 2 to 4 s.

**Crash zoom in.** A third of a second. Comedy, shock, music videos.
```json
"camera": {"lens": 24, "start": {"at": [0, -5, 1.6], "aim": [0, 0, 1.55]}, "end": {"at": [0, -5, 1.6], "aim": [0, 0, 1.55]}, "zoom_to": 85, "zoom_at": [1.6, 1.93]}
```

Risk: high. Length: 2 to 4 s. The model may cut or slow it down. You can also make it in the edit from a sharp 4K shot.

**Crash zoom out.** The surprise is around the hero, not in the face.
```json
"camera": {"lens": 85, "start": {"at": [0, -5, 1.6], "aim": [0, 0, 1.55]}, "end": {"at": [0, -5, 1.6], "aim": [0, 0, 1.55]}, "zoom_to": 24, "zoom_at": [1.6, 1.93]}
```

Risk: high. Length: 2 to 4 s. The model may cut or slow it down. You can also make it in the edit from a sharp 4K shot.

**Dolly zoom in.** The camera drives in and the lens opens. The hero stays the same size, the world behind runs away. Fear, or a sudden bad idea. Also called vertigo.
```json
"camera": {"lens": 75, "start": {"at": [0, -7.5, 1.6], "aim": [0, 0, 1.5]}, "end": {"at": [0, -2, 1.55], "aim": [0, 0, 1.5]}, "hold_size": true}
```

Risk: high. Length: 3 to 5 s. Put lines behind the hero, such as a street or a corridor. On an empty wall nobody sees it.

**Dolly zoom out.** The other way: the camera drives back and the lens closes. The world behind comes closer and presses on the hero.
```json
"camera": {"lens": 20, "start": {"at": [0, -2, 1.55], "aim": [0, 0, 1.5]}, "end": {"at": [0, -7.5, 1.6], "aim": [0, 0, 1.5]}, "hold_size": true}
```

Risk: high. Length: 3 to 5 s. Put lines behind the hero, such as a street or a corridor.

## Dolly and tracking

![Dolly and tracking](moves/dolly-and-tracking.webp)

**Dolly in.** The whole camera goes closer. Near things pass by, so it feels deeper than a zoom.
```json
"camera": {"lens": 35, "start": {"at": [0, -7, 1.6], "aim": [0, 0, 1.45]}, "end": {"at": [0, -2, 1.55], "aim": [0, 0, 1.45]}}
```

Risk: low. Length: 3 to 8 s.

**Dolly out.** The whole camera goes away. Good for an ending.
```json
"camera": {"lens": 35, "start": {"at": [0, -2, 1.55], "aim": [0, 0, 1.45]}, "end": {"at": [0, -7, 1.6], "aim": [0, 0, 1.45]}}
```

Risk: low. Length: 3 to 8 s.

**Tracking shot.** The camera goes with a walking hero and keeps the distance.
```json
"camera": {"lens": 35, "start": {"at": [2.2, -3.5, 1.6], "aim": [0, 0, 1.45]}, "end": {"at": [2.2, -8.5, 1.6], "aim": [0, -5, 1.45]}, "steady": true}
```
Also in the scene: `"hero": {"move": [0, -5]}`

Risk: low. Length: 4 to 10 s.

**Follow shot from behind.** Behind the back of the hero, like in a video game.
```json
"camera": {"lens": 35, "start": {"at": [0.4, -3, 1.9], "aim": [0, 1, 1.4]}, "end": {"at": [0.4, 2, 1.9], "aim": [0, 6, 1.4]}, "steady": true}
```
Also in the scene: `"hero": {"look": [0, 30], "move": [0, 5]}`

Risk: low. Length: 4 to 10 s.

**Reverse tracking shot.** The hero walks to the camera and the camera goes back. Good for talking.
```json
"camera": {"lens": 35, "start": {"at": [0, -3, 1.6], "aim": [0, 0, 1.45]}, "end": {"at": [0, -8, 1.6], "aim": [0, -5, 1.45]}, "steady": true}
```
Also in the scene: `"hero": {"move": [0, -5]}`

Risk: low. Length: 4 to 10 s.

**Side tracking shot.** From the side at the same speed. The background flies past.
```json
"camera": {"lens": 35, "start": {"at": [3.2, 0, 1.5], "aim": [0, 0, 1.2]}, "end": {"at": [3.2, -5, 1.5], "aim": [0, -5, 1.2]}, "steady": true}
```
Also in the scene: `"hero": {"move": [0, -5]}`

Risk: low. Length: 4 to 10 s.

**Low tracking shot.** Close to the ground. The hero looks big and the speed looks higher.
```json
"camera": {"lens": 26, "start": {"at": [1.2, -2.8, 0.3], "aim": [0, 0, 1.1]}, "end": {"at": [1.2, -7.8, 0.3], "aim": [0, -5, 1.1]}, "steady": true}
```
Also in the scene: `"hero": {"move": [0, -5]}`

Risk: low. Length: 4 to 10 s.

**Vehicle tracking shot.** Next to a car that drives, at the same speed.
```json
"camera": {"lens": 35, "start": {"at": [3.2, -4.5, 1.2], "aim": [0, 0, 0.9]}, "end": {"at": [3.2, -9.5, 1.2], "aim": [0, -5, 0.9]}, "steady": true}
```
Also in the scene: `"hero": {"move": [0, -5], "z": 0.5, "sit": true}, "boxes": [{"name": "car", "at": [0, 0], "size": [1.8, 4.2, 0.5], "color": "red", "move": [0, -5]}, {"name": "hood", "at": [0, -1.4], "size": [1.8, 1.2, 0.4], "z": 0.5, "color": "red", "move": [0, -5]}]`

Risk: low. Length: 4 to 10 s.

**Chase shot.** Behind a fast car, low and shaky.
```json
"camera": {"lens": 28, "start": {"at": [0.8, -5.5, 1.1], "aim": [0, 0, 0.9]}, "end": {"at": [0.8, 10.5, 1.1], "aim": [0, 16, 0.9]}, "steady": true, "handheld": 2.5}
```
Also in the scene: `"hero": {"look": [0, 60], "move": [0, 16], "z": 0.5, "sit": true}, "boxes": [{"name": "car", "at": [0, 0], "size": [1.8, 4.2, 0.5], "color": "red", "move": [0, 16]}, {"name": "hood", "at": [0, 1.4], "size": [1.8, 1.2, 0.4], "z": 0.5, "color": "red", "move": [0, 16]}]`

Risk: medium. Length: 3 to 6 s.

**Telephoto walk.** From far away with a very long lens. The hero walks and walks but hardly comes closer, and the street looks flat and full.
```json
"camera": {"lens": 135, "start": {"at": [0, -16, 1.6], "aim": [0, 0, 1.2]}, "end": {"at": [0, -21, 1.6], "aim": [0, -5, 1.2]}, "steady": true}
```
Also in the scene: `"hero": {"move": [0, -5]}`

Risk: low. Length: 4 to 8 s.

**Crowd tracking.** The hero walks against a crowd. People brush past the lens. Alone among many.
```json
"camera": {"lens": 50, "start": {"at": [0.3, -3.4, 1.6], "aim": [0, 0, 1.45]}, "end": {"at": [0.3, -8.4, 1.6], "aim": [0, -5, 1.45]}, "steady": true, "handheld": 1}
```
Also in the scene: `"hero": {"move": [0, -5]}, "people": [{"at": [1.3, -4.5], "look": [1.3, 30], "move": [0, 5], "figure": true}, {"at": [-0.9, -6], "look": [-0.9, 30], "move": [0, 5], "figure": true}, {"at": [1.2, -7.5], "look": [1.2, 30], "move": [0, 5], "figure": true}, {"at": [-1.2, -9], "look": [-1.2, 30], "move": [0, 5], "figure": true}, {"at": [-2.2, -7], "look": [-2.2, 30], "move": [0, 5], "figure": true}]`

Risk: medium. Length: 4 to 8 s. Give every person an "as", or they all wear the same coat.

## Side, height and around

![Side, height and around](moves/side-height-and-around.webp)

**Truck right.** The camera drives to the right and keeps looking straight.
```json
"camera": {"lens": 35, "start": {"at": [-3.2, -4.5, 1.6], "aim": [-3.2, 0, 1.4]}, "end": {"at": [0, -4.5, 1.6], "aim": [0, 0, 1.4]}}
```

Risk: low. Length: 3 to 6 s.

**Truck left.** The same to the left.
```json
"camera": {"lens": 35, "start": {"at": [3.2, -4.5, 1.6], "aim": [3.2, 0, 1.4]}, "end": {"at": [0, -4.5, 1.6], "aim": [0, 0, 1.4]}}
```

Risk: low. Length: 3 to 6 s.

**Slider right.** A small truck, about one metre. Good for close shots and products.
```json
"camera": {"lens": 35, "start": {"at": [-0.7, -2.4, 1.5], "aim": [-0.7, 0, 1.45]}, "end": {"at": [0.3, -2.4, 1.5], "aim": [0.3, 0, 1.45]}, "steady": true}
```

Risk: low. Length: 3 to 6 s.

**Slider left.** The same to the left.
```json
"camera": {"lens": 35, "start": {"at": [0.7, -2.4, 1.5], "aim": [0.7, 0, 1.45]}, "end": {"at": [-0.3, -2.4, 1.5], "aim": [-0.3, 0, 1.45]}, "steady": true}
```

Risk: low. Length: 3 to 6 s.

**Pedestal up.** The camera goes straight up and does not tilt.
```json
"camera": {"lens": 35, "start": {"at": [0, -3.2, 0.4], "aim": [0, 0, 0.4]}, "end": {"at": [0, -3.2, 1.5], "aim": [0, 0, 1.5]}}
```

Risk: low. Length: 3 to 6 s.

**Pedestal down.** The camera goes straight down to the eyes of the hero.
```json
"camera": {"lens": 35, "start": {"at": [0, -3.2, 3.2], "aim": [0, 0, 3.2]}, "end": {"at": [0, -3.2, 1.5], "aim": [0, 0, 1.5]}}
```

Risk: low. Length: 3 to 6 s.

**Push past.** Past somebody close to the lens and on to the hero.
```json
"camera": {"lens": 35, "start": {"at": [-0.1, -8, 1.6], "aim": [0, 0, 1.45]}, "end": {"at": [0, -2.2, 1.55], "aim": [0, 0, 1.45]}}
```
Also in the scene: `"people": [{"at": [-0.75, -4.6], "look": [0, 0], "figure": true}]`

Risk: medium. Length: 3 to 6 s. Give the person close to the lens a head and arms.

**Arc right.** A part of a circle to the right around the hero.
```json
"camera": {"lens": 35, "orbit": {"center": [0, 0, 1.45], "radius": 3, "height": 1.6, "from": -125, "to": -65}}
```

Risk: low. Length: 4 to 8 s.

**Arc left.** The same to the left.
```json
"camera": {"lens": 35, "orbit": {"center": [0, 0, 1.45], "radius": 3, "height": 1.6, "from": -55, "to": -115}}
```

Risk: low. Length: 4 to 8 s.

**Clockwise orbit.** A full circle, clockwise when you look from above.
```json
"camera": {"lens": 35, "orbit": {"center": [0, 0, 1.45], "radius": 3, "height": 1.6, "from": 270, "to": -90}, "steady": true}
```

Risk: medium. Length: 6 to 10 s. A full circle needs time. The place behind the camera is new for the model, so describe it.

**Counterclockwise orbit.** A full circle the other way.
```json
"camera": {"lens": 35, "orbit": {"center": [0, 0, 1.45], "radius": 3, "height": 1.6, "from": -90, "to": 270}, "steady": true}
```

Risk: medium. Length: 6 to 10 s. A full circle needs time. The place behind the camera is new for the model, so describe it.

**Parallax reveal.** The camera slides out from behind something close and dark. Then we see the hero.
```json
"camera": {"lens": 35, "start": {"at": [-2.3, -5.4, 1.6], "aim": [-2.3, 0, 1.4]}, "end": {"at": [0.2, -5.4, 1.6], "aim": [0.2, 0, 1.4]}}
```
Also in the scene: `"boxes": [{"name": "wall in front", "at": [-2.5, -4.2], "size": [2.6, 0.3, 2.9], "color": "dark"}]`

Risk: low. Length: 3 to 6 s.

**Lazy susan.** The camera stands in the middle of a table and turns from face to face. Friends, a deal, a card game.
```json
"camera": {"lens": 28, "path": [[0.0, [0, -1.7, 1.5], [-0.0, 0.0, 1.5]], [0.5, [0, -1.7, 1.5], [-1.2, -0.5, 1.5]], [1.0, [0, -1.7, 1.5], [-1.7, -1.7, 1.5]], [1.5, [0, -1.7, 1.5], [-1.2, -2.9, 1.5]], [2.0, [0, -1.7, 1.5], [0.0, -3.4, 1.5]], [2.5, [0, -1.7, 1.5], [1.2, -2.9, 1.5]], [3.0, [0, -1.7, 1.5], [1.7, -1.7, 1.5]], [3.5, [0, -1.7, 1.5], [1.2, -0.5, 1.5]], [4.0, [0, -1.7, 1.5], [0.0, 0.0, 1.5]]]}
```
Also in the scene: `"people": [{"at": [1.7, -1.7], "look": [0, -1.7], "figure": true}, {"at": [0, -3.4], "look": [0, -1.7], "figure": true}, {"at": [-1.7, -1.7], "look": [0, -1.7], "figure": true}]`

Risk: medium. Length: 6 to 12 s. Give it time: about two seconds for each person.

**Probe pass.** A tiny lens flies between small things on a table and comes out at the hero. Food, drinks, watches, toys.
```json
"camera": {"lens": 20, "start": {"at": [0, -5.2, 0.98], "aim": [0, 0, 1.15]}, "end": {"at": [0, -1.35, 1.1], "aim": [0, 0, 1.5]}, "steady": true}
```
Also in the scene: `"boxes": [{"name": "table", "at": [0, -3], "size": [1.4, 2.8, 0.8], "color": "dark"}, {"name": "left glass", "at": [-0.26, -4.2], "size": [0.1, 0.1, 0.32], "z": 0.8, "copies": 6, "step": [0, 0.45], "color": "red"}, {"name": "right glass", "at": [0.26, -4], "size": [0.1, 0.1, 0.32], "z": 0.8, "copies": 6, "step": [0, 0.45], "color": "blue"}]`

Risk: medium. Length: 3 to 6 s. Say how small the things are, or the model makes towers out of them.

**Bullet-time orbit.** Time stands still and the camera flies around the hero.
```json
"camera": {"lens": 28, "orbit": {"center": [0, 0, 1.3], "radius": 3, "height": 1.5, "from": -200, "to": -70}}
```

Risk: high. Length: 3 to 6 s. Write it out: everybody and everything is frozen in the air, only the camera moves.

## Crane and drone

![Crane and drone](moves/crane-and-drone.webp)

**Crane up.** From the face up and back, until the hero is small. A classic ending.
```json
"camera": {"lens": 35, "start": {"at": [0.3, -3, 1.5], "aim": [0, 0, 1.45]}, "end": {"at": [0.3, -7.5, 6.5], "aim": [0, 0, 1.45]}}
```

Risk: low. Length: 4 to 8 s.

**Crane down.** From above down to the hero. A classic beginning.
```json
"camera": {"lens": 35, "start": {"at": [0.3, -7.5, 6.5], "aim": [0, 0, 1.45]}, "end": {"at": [0.3, -3, 1.5], "aim": [0, 0, 1.45]}}
```

Risk: low. Length: 4 to 8 s.

**Drone push in.** A long flight to the hero.
```json
"camera": {"lens": 28, "start": {"at": [0, -26, 9.5], "aim": [0, 0, 1.45]}, "end": {"at": [0, -5, 2.3], "aim": [0, 0, 1.45]}}
```

Risk: low. Length: 5 to 10 s.

**Drone pull back.** A long flight away. Shows how big the place is.
```json
"camera": {"lens": 28, "start": {"at": [0, -5, 2.3], "aim": [0, 0, 1.45]}, "end": {"at": [0, -26, 9.5], "aim": [0, 0, 1.45]}}
```

Risk: low. Length: 5 to 10 s.

**Helicopter-style aerial shot.** High and wide, slowly around the place.
```json
"camera": {"lens": 35, "orbit": {"center": [0, 0, 1], "radius": 24, "height": 17, "from": -125, "to": -65}, "steady": true}
```

Risk: medium. Length: 5 to 10 s.

**Fpv dive.** A racing drone falls from the roofs, shoots through a gate and stops at the hero.
```json
"camera": {"lens": 20, "path": [[0, [2.5, -27, 11], [0, -11, 3]], [1.3, [1.2, -19, 5.5], [0, -9, 1.6]], [2.2, [0, -11, 1.7], [0, 0, 1.4]], [3.1, [-0.5, -5.2, 1.4], [0, 0, 1.45]], [4, [0, -2.8, 1.6], [0, 0, 1.5]]], "roll": [[0, 0], [0.9, 22], [2.1, 0], [2.8, -14], [4, 0]]}
```

Risk: medium. Length: 4 to 8 s. One gate or window is enough. Many turns make the model lose the place.

**Crane reveal.** We look at a wall. The camera rises over it and shows what is behind.
```json
"camera": {"lens": 30, "start": {"at": [0, -6.2, 1.1], "aim": [0, -3, 1.1]}, "end": {"at": [0, -6.2, 4.3], "aim": [0, 0, 1.2]}}
```
Also in the scene: `"boxes": [{"name": "wall in front", "at": [0, -4], "size": [6, 0.3, 2.3], "color": "dark"}]`

Risk: low. Length: 4 to 8 s.

**Bolt cam.** A fast robot arm: it stops at the face, at the hand and above, with exact jumps in between. Adverts for food, shoes and drinks.
```json
"camera": {"lens": 28, "path": [[0, [1.9, -1.8, 0.7], [0, 0, 1.0]], [0.8, [1.9, -1.8, 0.75], [0, 0, 1.0]], [1.3, [-1.5, -1.9, 1.3], [0, 0, 1.4]], [2.1, [-1.4, -1.9, 1.35], [0, 0, 1.4]], [2.7, [0.2, -1.9, 2.5], [0, 0, 1.45]], [4, [0.1, -1.6, 1.7], [0, 0, 1.5]]], "roll": [[0, -10], [0.8, -10], [1.3, 8], [2.1, 8], [2.7, 0]]}
```

Risk: high. Length: 3 to 5 s. Fast jumps smear. If it fails, film the stops as single shots and join them.

## Like a person

![Like a person](moves/like-a-person.webp)

**Handheld shot.** The small shake of a hand. Looks real, like a documentary.
```json
"camera": {"lens": 35, "start": {"at": [0.5, -3.6, 1.6], "aim": [0, 0, 1.45]}, "end": {"at": [0.5, -3.6, 1.6], "aim": [0, 0, 1.45]}, "handheld": 2.5}
```

Risk: low. Length: 3 to 10 s.

**Body-mounted snorricam.** The camera is fixed to the hero. The face stays still and the world moves.
```json
"camera": {"lens": 22, "start": {"at": [0, -1.1, 1.55], "aim": [0, 0, 1.5]}, "end": {"at": [0, -6.1, 1.55], "aim": [0, -5, 1.5]}, "steady": true}
```
Also in the scene: `"hero": {"move": [0, -5]}`

Risk: high. Length: 3 to 6 s. Write it out: the camera is fixed to the body, the face stays still, the world moves.

**First-person view.** The camera is the eyes of somebody who walks.
```json
"camera": {"lens": 24, "path": [[0, [0, -8.5, 1.65], [0, -4, 1.2]], [2, [0.2, -5.4, 1.65], [0, 0, 1.4]], [4, [0, -1.9, 1.65], [0, 0, 1.5]]], "walk": 1, "handheld": 1}
```

Risk: medium. Length: 4 to 10 s.

**Pass-through movement.** Through a gate, a door or a window into a new place.
```json
"camera": {"lens": 26, "start": {"at": [0, -15, 1.6], "aim": [0, 0, 1.45]}, "end": {"at": [0, -3.5, 1.6], "aim": [0, 0, 1.45]}}
```

Risk: medium. Length: 3 to 6 s. Say what is on the other side.

## Angle

![Angle](moves/angle.webp)

**Dutch angle.** The camera leans, the horizon is not level. Something is wrong here.
```json
"camera": {"lens": 28, "start": {"at": [0.8, -3.6, 1.4], "aim": [0, 0, 1.4]}, "end": {"at": [0.8, -3.6, 1.4], "aim": [0, 0, 1.4]}, "roll": 14}
```

Risk: medium. Length: 2 to 6 s. Models like to make the horizon level again. Lean 12 degrees or more.

**Dutch roll.** It starts level and slowly tips over while the camera goes in. The hero loses control.
```json
"camera": {"lens": 30, "start": {"at": [0, -5, 1.5], "aim": [0, 0, 1.4]}, "end": {"at": [0, -2.6, 1.5], "aim": [0, 0, 1.45]}, "roll": [[0, 0], [4, 22]]}
```

Risk: medium. Length: 3 to 6 s.

**Barrel roll.** The camera turns once around its own axis while it flies in. Music videos, dreams, drugs.
```json
"camera": {"lens": 24, "start": {"at": [0, -8, 1.6], "aim": [0, 0, 1.45]}, "end": {"at": [0, -2.6, 1.55], "aim": [0, 0, 1.45]}, "roll": [[0, 0], [4, 360]]}
```

Risk: high. Length: 3 to 5 s. The model may stop halfway. Half a roll, 180 degrees, is easier.

**Overhead.** Straight down from above. The hero is small, the floor becomes a picture.
```json
"camera": {"lens": 28, "start": {"at": [0, -0.1, 7], "aim": [0, 0, 0]}, "end": {"at": [0, -0.1, 5], "aim": [0, 0, 0]}}
```

Risk: low. Length: 3 to 6 s. The face is hidden from here. Make the floor interesting.

**Overhead spin.** From above, turning and rising. Dizzy, drunk, lying awake at night.
```json
"camera": {"lens": 28, "start": {"at": [0, -0.1, 4.2], "aim": [0, 0, 0]}, "end": {"at": [0, -0.1, 7.5], "aim": [0, 0, 0]}, "roll": [[0, 0], [4, 90]]}
```

Risk: medium. Length: 4 to 8 s.

**Worm's-eye.** From the floor, almost straight up. The hero is a giant.
```json
"camera": {"lens": 18, "start": {"at": [0.5, -1.5, 0.15], "aim": [0, 0, 1.3]}, "end": {"at": [0.2, -1.2, 0.15], "aim": [0, 0, 1.35]}}
```

Risk: low. Length: 2 to 6 s.

**High angle.** From a little above, looking down. The hero is weak, small or watched.
```json
"camera": {"lens": 32, "start": {"at": [1.2, -3.4, 3.6], "aim": [0, 0, 1.1]}, "end": {"at": [1, -3, 3.4], "aim": [0, 0, 1.2]}}
```

Risk: low. Length: 3 to 6 s.

**Over the shoulder.** Past the shoulder of one person to the face of the other. Every talk in every film.
```json
"camera": {"lens": 50, "start": {"at": [0.62, -3.4, 1.68], "aim": [0, 0, 1.5]}, "end": {"at": [0.55, -3.1, 1.68], "aim": [0, 0, 1.5]}, "steady": true, "handheld": 0.5}
```
Also in the scene: `"people": [{"at": [0, -1.9], "look": [0, 0], "figure": true}]`

Risk: low. Length: 3 to 8 s.

## Focus

![Focus](moves/focus.webp)

**Rack focus to the hero.** First somebody close is sharp, then the hero behind. Turns our eyes without moving the camera.
```json
"camera": {"lens": 85, "aperture": 2, "start": {"at": [0, -6.2, 1.6], "aim": [-0.1, 0, 1.45]}, "end": {"at": [0, -6.2, 1.6], "aim": [-0.1, 0, 1.45]}, "rack_focus": {"from": 2.6, "to": "hero", "at": [1.4, 2.4]}, "show_focus": true}
```
Also in the scene: `"people": [{"at": [-0.55, -3.6], "look": [-3, -9], "figure": true}]`

Risk: medium. Length: 3 to 6 s. Say in the action who is sharp first.

**Rack focus away.** The hero gets soft and the thing behind gets sharp. Look, there is something.
```json
"camera": {"lens": 85, "aperture": 2, "start": {"at": [-0.9, -3.4, 1.6], "aim": [2.3, 5, 1.4]}, "end": {"at": [-0.9, -3.4, 1.6], "aim": [2.3, 5, 1.4]}, "rack_focus": {"from": "hero", "to": "kiosk", "at": [1.4, 2.4]}, "show_focus": true}
```

Risk: medium. Length: 3 to 6 s.

**Shallow close-up.** Only the eyes are sharp, the street melts. Love, thoughts, beauty.
```json
"camera": {"lens": 85, "aperture": 1.8, "focus_at": "hero", "start": {"at": [0.5, -2.6, 1.6], "aim": [0, 0, 1.52]}, "end": {"at": [0.35, -2.2, 1.6], "aim": [0, 0, 1.55]}, "steady": true, "show_focus": true}
```

Risk: low. Length: 3 to 8 s.

## Speed

![Speed](moves/speed.webp)

**Speed ramp.** Fast, then almost still at the best moment, then fast again.
```json
"camera": {"lens": 28, "path": [[0, [4, -8, 1.2], [0, 0, 1.2]], [1.1, [1.6, -3.4, 1.4], [0, 0, 1.4]], [2.9, [0.6, -2.9, 1.5], [0, 0, 1.45]], [4, [-3.6, -4.6, 1.7], [0, 0, 1.4]]]}
```

Risk: high. Length: 3 to 6 s. This bends only the camera. If the people must slow down too, film it at one speed and do the ramp in the edit.

## Looks

Lens, sensor and light for a feeling. Put the `camera` part into the camera of your scene and the light into `light` in `story`.

**Natural film.** When nobody asks for anything special. Close to what an eye sees.
```json
"lens": 35, "sensor": "super35"
```
Light: natural light, 35 mm film, fine grain, soft highlights

**Big cinema.** "Like a real movie", wide picture, lamps at night. Use it with `"size": [1280, 548]`.
```json
"lens": 50, "sensor": "super35", "anamorphic": 2, "aperture": 2.8
```
Light: one strong light from the side, deep shadows, light haze in the air

**Epic and huge.** Mountains, deserts, machines. The person is small, everything is sharp.
```json
"lens": 40, "sensor": "imax", "aperture": 8
```
Light: clear hard sunlight, very fine detail near and far

**Close and tender.** Love, sadness, beauty. Soft skin and a melted background.
```json
"lens": 85, "sensor": "full_frame", "aperture": 1.8, "focus_at": "hero"
```
Light: big soft window light, warm skin, vintage portrait lens

**Documentary.** "As if it really happened". Somebody was there with a camera.
```json
"lens": 16, "sensor": "s16", "handheld": 2
```
Light: only the light of the place, 16 mm film, rough grain, small focus errors

**Home video.** Memories, the nineties, a found tape.
```json
"lens": 8, "sensor_mm": 6.4, "handheld": 2.5
```
Light: VHS camcorder, soft picture, washed-out colours, light trails, 4:3 look

**Phone video.** Looks like a normal person filmed it. Social media, fake accident, fan at a concert.
```json
"lens": 26, "sensor": "full_frame", "handheld": 2
```
Light: phone camera, everything sharp, flat light, automatic exposure that jumps a little

**Security camera.** Cold and watched, from a corner of the ceiling.
```json
"lens": 2.8, "sensor_mm": 4.8
```
Light: security camera, no colour, noise in the dark, wide bent edges

**Fisheye.** Skate films, nineties rap, faces that come too close.
```json
"lens": 14, "sensor": "full_frame", "handheld": 1.5
```
Light: fisheye lens, strongly bent straight lines, dark round corners

**Music video.** Loud, wide and low. The artist is a giant.
```json
"lens": 18, "sensor": "full_frame", "shutter": 0.25
```
Light: coloured hard lights, wet ground, smoke, strong contrast

**War and panic.** Choppy, nervous, every drop is sharp.
```json
"lens": 28, "sensor": "super35", "shutter": 0.125, "handheld": 3
```
Light: pale colours, dust and smoke, hard daylight

**Drunk or dreaming.** Movement leaves smears, lamps swim.
```json
"lens": 24, "sensor": "full_frame", "aperture": 2, "focus_at": "hero", "shutter": 1, "handheld": 1.5
```
Light: neon and street lamps, soft glow, light trails

**Watched from far away.** Paparazzi, spy, wild animal. Flat and close although we are far away.
```json
"lens": 200, "sensor": "full_frame", "aperture": 4, "focus_at": "hero", "handheld": 0.5
```
Light: leaves or a fence soft in front of the lens, heat in the air

**Clean product.** Adverts. A watch, a bottle, a shoe.
```json
"lens": 100, "sensor": "full_frame", "aperture": 5.6
```
Light: studio, big soft lights, clean edge light, dark simple background

**Tiny world.** An insect, a crumb, a drop. The lens is almost in it.
```json
"lens": 24, "sensor": "super35", "aperture": 8
```
Light: probe macro lens, wide view very close to small things, small bright lights

**Straight and tidy.** Everything is in the middle and symmetric, colours like sweets. The camera only moves straight.
```json
"lens": 27, "sensor": "super35", "aperture": 8
```
Light: even soft light, pastel colours, flat symmetric picture

**Dark crime.** Night, blinds, rain, secrets.
```json
"lens": 32, "sensor": "super35", "aperture": 4
```
Light: one hard lamp, black shadows, light through blinds or fog, wet streets

## Only as words

Grey boxes do not help much with these. Write them into the prompt.

- **Infinite zoom.** A zoom that never ends, from one picture into the next.
- **Earth zoom out.** From the hero up into space. Our street is only 80 metres long.
- **Tilt-shift miniature view.** A look, not a move: the real place looks like a toy.
- **Locked-camera time-lapse.** The camera stands still, only time runs fast.
- **Split diopter.** A face close to the lens and a person far away are both sharp, with a soft line between them.
- **Slow motion.** Water, hair, dust and punches. Say what moves slowly.
- **Long exposure.** Lights become long lines, people become ghosts, one person stands still and sharp.
- **Hyperlapse.** A time-lapse in which the camera travels a long way.
- **Reflection shot.** We see the hero in a mirror, a puddle, a window or sunglasses. Put the mirror into the grey scene as a box.
- **Silhouette.** The hero is only a black shape in front of a bright background.
- **Projection.** A picture or a film falls onto the face and the body of the hero.
- **Strobe light.** Hard flashes in the dark. Use `flicker` on a lamp to set the seconds.
- **Stop motion.** Things move in small jumps, as if by hand, 12 pictures in a second.

## Made in the edit

Do not pay a video model for these. Film clean shots and do it after.

- **Freeze frame.** The picture stops, often with a title on it.
- **Light leak.** Orange and red light runs over the film. Good on top of a cut.
- **Double exposure.** Two pictures in one, for example a forest inside a head.
- **Match cut.** Two shots with the same shape in the same place. Build two scenes with the same `camera` block and change only the thing in the middle.
- **Hidden cut.** Two shots look like one. End the first and start the second on a dark wall, a back or a whip pan.
- **Jump cut.** The same picture, a piece of time is missing. Nervous or funny.
- **Split screen.** Two or more pictures next to each other.
- **Wigglegram.** Three or four pictures from places next to each other, played back and forth. Render a tiny `slider` and take single frames.
- **Datamosh.** The pixels of one shot are dragged into the next. A digital mistake on purpose.
- **Glitch.** Short digital errors, colour edges and blocks.
- **Kaleidoscope.** The picture is mirrored many times around the middle.
- **Loop.** The last frame is the same as the first one. Start and end the `path` at the same point.
- **Picture in a picture.** The camera goes into a screen, a photo or an eye and is in the next shot.
