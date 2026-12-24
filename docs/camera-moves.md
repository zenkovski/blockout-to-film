# Camera moves

42 moves you can build, and 4 that only work as words. Every small film below is our own grey Blender render.

**How to use it:** copy the `camera` line into your scene. Then change the numbers to fit your place. `at` is where the camera is, `aim` is what it looks at, in metres. In these examples the hero stands at `[0, 0]` and looks at the camera from there.

Write the English name of the move into the `action` text of your scene too. The video model then gets it as a picture and as words.

This page is made by `python moves.py` from [`moves.json`](../moves.json).

## Pan and tilt

![Pan and tilt](moves/pan-and-tilt.webp)

**Static shot.** Nothing moves but the people. Good for a joke, a portrait or a calm start.
```json
"camera": {"lens": 35, "start": {"at": [0.4, -4.5, 1.6], "aim": [0, 0, 1.45]}, "end": {"at": [0.4, -4.5, 1.6], "aim": [0, 0, 1.45]}}
```

**Pan right.** The camera stands and turns to the right. Shows a place and ends on the hero.
```json
"camera": {"lens": 35, "start": {"at": [0, -5, 1.6], "aim": [-6, 0, 1.4]}, "end": {"at": [0, -5, 1.6], "aim": [0, 0, 1.45]}}
```

**Pan left.** The same to the left.
```json
"camera": {"lens": 35, "start": {"at": [0, -5, 1.6], "aim": [6, 0, 1.4]}, "end": {"at": [0, -5, 1.6], "aim": [0, 0, 1.45]}}
```

**Whip pan right.** A very fast turn. Good to hide a cut or to react to a sound.
```json
"camera": {"lens": 35, "path": [[0, [0, -5, 1.6], [-5, -3.5, 1.4]], [1.55, [0, -5, 1.6], [-5, -3.5, 1.4]], [1.6, [0, -5, 1.6], [-5, -3.5, 1.4]], [1.9, [0, -5, 1.6], [0, 0, 1.45]], [1.95, [0, -5, 1.6], [0, 0, 1.45]], [4, [0, -5, 1.6], [0, 0, 1.45]]]}
```

**Whip pan left.** The same to the left.
```json
"camera": {"lens": 35, "path": [[0, [0, -5, 1.6], [5, -3.5, 1.4]], [1.55, [0, -5, 1.6], [5, -3.5, 1.4]], [1.6, [0, -5, 1.6], [5, -3.5, 1.4]], [1.9, [0, -5, 1.6], [0, 0, 1.45]], [1.95, [0, -5, 1.6], [0, 0, 1.45]], [4, [0, -5, 1.6], [0, 0, 1.45]]]}
```

**Tilt up.** From the ground up to the face. Makes the hero look important.
```json
"camera": {"lens": 35, "start": {"at": [0, -4.5, 1.5], "aim": [0, -2.5, 0]}, "end": {"at": [0, -4.5, 1.5], "aim": [0, 0, 1.45]}}
```

**Tilt down.** From the sky or a roof down to the hero. Shows the place first.
```json
"camera": {"lens": 35, "start": {"at": [0, -4.5, 1.5], "aim": [0, 6, 7]}, "end": {"at": [0, -4.5, 1.5], "aim": [0, 0, 1.45]}}
```

## Zoom

![Zoom](moves/zoom.webp)

**Slow zoom in.** The camera stands, only the lens changes. Quiet tension.
```json
"camera": {"lens": 28, "start": {"at": [0, -5, 1.6], "aim": [0, 0, 1.5]}, "end": {"at": [0, -5, 1.6], "aim": [0, 0, 1.5]}, "zoom_to": 50}
```

**Slow zoom out.** Starts close and slowly shows where we are.
```json
"camera": {"lens": 50, "start": {"at": [0, -5, 1.6], "aim": [0, 0, 1.5]}, "end": {"at": [0, -5, 1.6], "aim": [0, 0, 1.5]}, "zoom_to": 28}
```

**Fast zoom in.** One second. Says: look at this.
```json
"camera": {"lens": 28, "start": {"at": [0, -5, 1.6], "aim": [0, 0, 1.5]}, "end": {"at": [0, -5, 1.6], "aim": [0, 0, 1.5]}, "zoom_to": 60, "zoom_at": [1.5, 2.5]}
```

**Fast zoom out.** One second back to the whole place.
```json
"camera": {"lens": 60, "start": {"at": [0, -5, 1.6], "aim": [0, 0, 1.5]}, "end": {"at": [0, -5, 1.6], "aim": [0, 0, 1.5]}, "zoom_to": 28, "zoom_at": [1.5, 2.5]}
```

**Crash zoom in.** A third of a second. Comedy, shock, music videos.
```json
"camera": {"lens": 24, "start": {"at": [0, -5, 1.6], "aim": [0, 0, 1.55]}, "end": {"at": [0, -5, 1.6], "aim": [0, 0, 1.55]}, "zoom_to": 85, "zoom_at": [1.6, 1.93]}
```

**Crash zoom out.** The surprise is around the hero, not in the face.
```json
"camera": {"lens": 85, "start": {"at": [0, -5, 1.6], "aim": [0, 0, 1.55]}, "end": {"at": [0, -5, 1.6], "aim": [0, 0, 1.55]}, "zoom_to": 24, "zoom_at": [1.6, 1.93]}
```

## Dolly and tracking

![Dolly and tracking](moves/dolly-and-tracking.webp)

**Dolly in.** The whole camera goes closer. Near things pass by, so it feels deeper than a zoom.
```json
"camera": {"lens": 35, "start": {"at": [0, -7, 1.6], "aim": [0, 0, 1.45]}, "end": {"at": [0, -2, 1.55], "aim": [0, 0, 1.45]}}
```

**Dolly out.** The whole camera goes away. Good for an ending.
```json
"camera": {"lens": 35, "start": {"at": [0, -2, 1.55], "aim": [0, 0, 1.45]}, "end": {"at": [0, -7, 1.6], "aim": [0, 0, 1.45]}}
```

**Tracking shot.** The camera goes with a walking hero and keeps the distance.
```json
"camera": {"lens": 35, "start": {"at": [2.2, -3.5, 1.6], "aim": [0, 0, 1.45]}, "end": {"at": [2.2, -8.5, 1.6], "aim": [0, -5, 1.45]}, "steady": true}
```
Also in the scene: `"hero": {"move": [0, -5]}`

**Follow shot from behind.** Behind the back of the hero, like in a video game.
```json
"camera": {"lens": 35, "start": {"at": [0.4, -3, 1.9], "aim": [0, 1, 1.4]}, "end": {"at": [0.4, 2, 1.9], "aim": [0, 6, 1.4]}, "steady": true}
```
Also in the scene: `"hero": {"look": [0, 30], "move": [0, 5]}`

**Reverse tracking shot.** The hero walks to the camera and the camera goes back. Good for talking.
```json
"camera": {"lens": 35, "start": {"at": [0, -3, 1.6], "aim": [0, 0, 1.45]}, "end": {"at": [0, -8, 1.6], "aim": [0, -5, 1.45]}, "steady": true}
```
Also in the scene: `"hero": {"move": [0, -5]}`

**Side tracking shot.** From the side at the same speed. The background flies past.
```json
"camera": {"lens": 35, "start": {"at": [3.2, 0, 1.5], "aim": [0, 0, 1.2]}, "end": {"at": [3.2, -5, 1.5], "aim": [0, -5, 1.2]}, "steady": true}
```
Also in the scene: `"hero": {"move": [0, -5]}`

**Low tracking shot.** Close to the ground. The hero looks big and the speed looks higher.
```json
"camera": {"lens": 26, "start": {"at": [1.2, -2.8, 0.3], "aim": [0, 0, 1.1]}, "end": {"at": [1.2, -7.8, 0.3], "aim": [0, -5, 1.1]}, "steady": true}
```
Also in the scene: `"hero": {"move": [0, -5]}`

**Vehicle tracking shot.** Next to a car that drives, at the same speed.
```json
"camera": {"lens": 35, "start": {"at": [3.2, -4.5, 1.2], "aim": [0, 0, 0.9]}, "end": {"at": [3.2, -9.5, 1.2], "aim": [0, -5, 0.9]}, "steady": true}
```
Also in the scene: `"hero": {"move": [0, -5], "z": 0.5, "sit": true}, "boxes": [{"name": "car", "at": [0, 0], "size": [1.8, 4.2, 0.5], "color": "red", "move": [0, -5]}, {"name": "hood", "at": [0, -1.4], "size": [1.8, 1.2, 0.4], "z": 0.5, "color": "red", "move": [0, -5]}]`

**Chase shot.** Behind a fast car, low and shaky.
```json
"camera": {"lens": 28, "start": {"at": [0.8, -5.5, 1.1], "aim": [0, 0, 0.9]}, "end": {"at": [0.8, 10.5, 1.1], "aim": [0, 16, 0.9]}, "steady": true, "handheld": 2.5}
```
Also in the scene: `"hero": {"look": [0, 60], "move": [0, 16], "z": 0.5, "sit": true}, "boxes": [{"name": "car", "at": [0, 0], "size": [1.8, 4.2, 0.5], "color": "red", "move": [0, 16]}, {"name": "hood", "at": [0, 1.4], "size": [1.8, 1.2, 0.4], "z": 0.5, "color": "red", "move": [0, 16]}]`

## Side, height and around

![Side, height and around](moves/side-height-and-around.webp)

**Truck right.** The camera drives to the right and keeps looking straight.
```json
"camera": {"lens": 35, "start": {"at": [-3.2, -4.5, 1.6], "aim": [-3.2, 0, 1.4]}, "end": {"at": [0, -4.5, 1.6], "aim": [0, 0, 1.4]}}
```

**Truck left.** The same to the left.
```json
"camera": {"lens": 35, "start": {"at": [3.2, -4.5, 1.6], "aim": [3.2, 0, 1.4]}, "end": {"at": [0, -4.5, 1.6], "aim": [0, 0, 1.4]}}
```

**Slider right.** A small truck, about one metre. Good for close shots and products.
```json
"camera": {"lens": 35, "start": {"at": [-0.7, -2.4, 1.5], "aim": [-0.7, 0, 1.45]}, "end": {"at": [0.3, -2.4, 1.5], "aim": [0.3, 0, 1.45]}, "steady": true}
```

**Slider left.** The same to the left.
```json
"camera": {"lens": 35, "start": {"at": [0.7, -2.4, 1.5], "aim": [0.7, 0, 1.45]}, "end": {"at": [-0.3, -2.4, 1.5], "aim": [-0.3, 0, 1.45]}, "steady": true}
```

**Pedestal up.** The camera goes straight up and does not tilt.
```json
"camera": {"lens": 35, "start": {"at": [0, -3.2, 0.4], "aim": [0, 0, 0.4]}, "end": {"at": [0, -3.2, 1.5], "aim": [0, 0, 1.5]}}
```

**Pedestal down.** The camera goes straight down to the eyes of the hero.
```json
"camera": {"lens": 35, "start": {"at": [0, -3.2, 3.2], "aim": [0, 0, 3.2]}, "end": {"at": [0, -3.2, 1.5], "aim": [0, 0, 1.5]}}
```

**Push past.** Past somebody close to the lens and on to the hero.
```json
"camera": {"lens": 35, "start": {"at": [-0.1, -8, 1.6], "aim": [0, 0, 1.45]}, "end": {"at": [0, -2.2, 1.55], "aim": [0, 0, 1.45]}}
```
Also in the scene: `"people": [{"at": [-0.75, -4.6], "look": [0, 0], "figure": true}]`

**Arc right.** A part of a circle to the right around the hero.
```json
"camera": {"lens": 35, "orbit": {"center": [0, 0, 1.45], "radius": 3, "height": 1.6, "from": -125, "to": -65}}
```

**Arc left.** The same to the left.
```json
"camera": {"lens": 35, "orbit": {"center": [0, 0, 1.45], "radius": 3, "height": 1.6, "from": -55, "to": -115}}
```

**Clockwise orbit.** A full circle, clockwise when you look from above.
```json
"camera": {"lens": 35, "orbit": {"center": [0, 0, 1.45], "radius": 3, "height": 1.6, "from": 270, "to": -90}, "steady": true}
```

**Counterclockwise orbit.** A full circle the other way.
```json
"camera": {"lens": 35, "orbit": {"center": [0, 0, 1.45], "radius": 3, "height": 1.6, "from": -90, "to": 270}, "steady": true}
```

## Crane and drone

![Crane and drone](moves/crane-and-drone.webp)

**Crane up.** From the face up and back, until the hero is small. A classic ending.
```json
"camera": {"lens": 35, "start": {"at": [0.3, -3, 1.5], "aim": [0, 0, 1.45]}, "end": {"at": [0.3, -7.5, 6.5], "aim": [0, 0, 1.45]}}
```

**Crane down.** From above down to the hero. A classic beginning.
```json
"camera": {"lens": 35, "start": {"at": [0.3, -7.5, 6.5], "aim": [0, 0, 1.45]}, "end": {"at": [0.3, -3, 1.5], "aim": [0, 0, 1.45]}}
```

**Drone push in.** A long flight to the hero.
```json
"camera": {"lens": 28, "start": {"at": [0, -26, 9.5], "aim": [0, 0, 1.45]}, "end": {"at": [0, -5, 2.3], "aim": [0, 0, 1.45]}}
```

**Drone pull back.** A long flight away. Shows how big the place is.
```json
"camera": {"lens": 28, "start": {"at": [0, -5, 2.3], "aim": [0, 0, 1.45]}, "end": {"at": [0, -26, 9.5], "aim": [0, 0, 1.45]}}
```

**Helicopter-style aerial shot.** High and wide, slowly around the place.
```json
"camera": {"lens": 35, "orbit": {"center": [0, 0, 1], "radius": 24, "height": 17, "from": -125, "to": -65}, "steady": true}
```

## Like a person

![Like a person](moves/like-a-person.webp)

**Handheld shot.** The small shake of a hand. Looks real, like a documentary.
```json
"camera": {"lens": 35, "start": {"at": [0.5, -3.6, 1.6], "aim": [0, 0, 1.45]}, "end": {"at": [0.5, -3.6, 1.6], "aim": [0, 0, 1.45]}, "handheld": 2.5}
```

**Body-mounted snorricam.** The camera is fixed to the hero. The face stays still and the world moves.
```json
"camera": {"lens": 22, "start": {"at": [0, -1.1, 1.55], "aim": [0, 0, 1.5]}, "end": {"at": [0, -6.1, 1.55], "aim": [0, -5, 1.5]}, "steady": true}
```
Also in the scene: `"hero": {"move": [0, -5]}`

**First-person view.** The camera is the eyes of somebody who walks.
```json
"camera": {"lens": 24, "path": [[0, [0, -8.5, 1.65], [0, -4, 1.2]], [2, [0.2, -5.4, 1.65], [0, 0, 1.4]], [4, [0, -1.9, 1.65], [0, 0, 1.5]]], "walk": 1, "handheld": 1}
```

**Pass-through movement.** Through a gate, a door or a window into a new place.
```json
"camera": {"lens": 26, "start": {"at": [0, -15, 1.6], "aim": [0, 0, 1.45]}, "end": {"at": [0, -3.5, 1.6], "aim": [0, 0, 1.45]}}
```

## Only as words

Grey boxes do not help with these. Write them into the prompt.

- **Infinite zoom.** A zoom that never ends, from one picture into the next.
- **Earth zoom out.** From the hero up into space. Our street is only 80 metres long.
- **Tilt-shift miniature view.** A look, not a move: the real place looks like a toy.
- **Locked-camera time-lapse.** The camera stands still, only time runs fast.
