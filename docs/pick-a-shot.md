# Pick a shot

For the agent. The user says a feeling or shows a clip. They do not know the names, and they do not have to. You choose.

Names in *italics* are in [camera-moves.md](camera-moves.md): moves, looks and tricks.

## The user says it in their own words
1. Take four things out of what they say: **who** is in the picture, **what happens**, **what we should feel**, **what we see last**.
2. Choose one move, one look and one place for the focus from the tables. One strong move is better than three.
3. Say your choice in one plain sentence with the reason. Do not ask the user to choose between technical names.
4. Build the grey video and show it. It is free, so it is a better question than any words.
5. Ask only if you do not know who or what is in the picture.

| They say something like | Move | Look, lens |
|---|---|---|
| he suddenly understands, shock, fear | *dolly zoom in*, or a slow *dolly in* if it is quiet | natural film, 75 to 20 mm |
| something is wrong, sick, not normal | *dutch angle*, *dutch roll* | dark crime, 28 mm |
| powerful, a boss, a giant, a star | *worm's-eye*, *low tracking shot* | music video, 18 mm |
| weak, small, lost | *high angle*, *overhead*, *crane up* | natural film, 32 mm |
| alone among many people | *crowd tracking*, *telephoto walk* | big cinema, 50 to 135 mm |
| love, sadness, we see what they think | *shallow close-up*, very slow *dolly in* | close and tender, 85 mm |
| show how huge the place is | *drone pull back*, *crane up*, *helicopter-style aerial shot* | epic and huge |
| a surprise, "and then you see it" | *parallax reveal*, *crane reveal*, *rack focus away*, *tilt down* | natural film |
| look, there! | *rack focus away*, *fast zoom in* | 85 mm, f/2 |
| funny | *crash zoom in*, *static shot*, *whip pan right* | straight and tidy |
| as if it really happened | *handheld shot*, *first-person view* | documentary, phone video |
| we walk with them, we are there | *follow shot from behind*, *tracking shot* | natural film, 35 mm |
| fast, wild, adrenaline | *FPV dive*, *chase shot*, *low tracking shot* | music video, 18 to 24 mm |
| drunk, dream, drugs | *overhead spin*, *body-mounted Snorricam*, *barrel roll* | drunk or dreaming |
| time stops | *bullet-time orbit*, *speed ramp* | natural film, 28 mm |
| cool advert, food, a shoe, a bottle | *probe pass*, *bolt cam*, *slider right*, *arc right* | clean product, tiny world |
| people talk | *over the shoulder*, *lazy susan*, *reverse tracking shot* | natural film, 50 mm |
| somebody is watching | *telephoto walk*, *static shot* behind something | watched from far away, security camera |
| an old memory | *handheld shot* | home video |
| like a real movie | *dolly in*, *arc right*, *crane up* | big cinema |
| a calm end | *crane up*, *dolly out*, *drone pull back* | natural film |

### Lens in one minute
| Lens (full frame) | What it does |
|---|---|
| 14 to 20 mm | Everything is big and fast. Faces bend. Go close. |
| 24 to 28 mm | A person and their place together. |
| 35 to 50 mm | Like the eye. Safe when you are not sure. |
| 85 mm | Beautiful faces, soft background. |
| 135 to 200 mm | Flat and full, far things come close. Go far away. |

A smaller sensor cuts the edges off: 35 mm on Super 35 sees like 52 mm on full frame. `f/1.4` to `f/2.8` melts the background, `f/8` keeps all of it sharp.

## The user shows a clip
A link, a file or a name, for example from [eyecannndy.com](https://eyecannndy.com).

1. **Get the clip.** The site refuses programs. Ask the user for the file, or for a screen recording. A picture or a good description also works. Use it only to study it and do not put it into this repo.
2. **Read it:** `python reference.py clip.mp4`. It finds the cuts, writes a sheet of pictures to `out/references/` and says for each half second how the picture moves.
3. **Look at the sheet.** The numbers cannot see everything. Find out for one shot:
   - Where is the camera: height, distance, in front, behind, above?
   - Does it travel, or only turn and zoom? Near things that slide over far things mean that it travels.
   - The hero keeps the same size and the background grows or shrinks: *dolly zoom*. The tool calls this a zoom.
   - Lens: do lines bend at the edges (short), or is the background big and flat (long)?
   - What is sharp, and does it change? Where does the light come from?
   - Is it one shot, or is the trick made in the edit? A very fast pan can look like a cut in the numbers.
4. **Build the same camera** in a new scene with the user's own person and place. Take the technique, not the picture: no logos, faces or characters from the clip.
5. **Compare:** `python reference.py clip.mp4 out/<name>/blockout.mp4`. Start with the same length. Change the numbers until the direction agrees, then look at both next to each other.
6. Show the grey video. Say honestly what a video model may not manage (`risk`) and what belongs in the edit.

### Other names for the same thing
| Name in a library | Ours |
|---|---|
| vertigo, zolly, Hitchcock zoom, push-pull | *dolly zoom in*, *dolly zoom out* |
| canted angle, Dutch tilt | *dutch angle* |
| top shot, bird's-eye, god's eye | *overhead* |
| robot arm, motion control | *bolt cam* |
| body cam, camera on the body | *body-mounted Snorricam* |
| macro probe, snorkel lens | *probe pass* |
| frozen moment, camera array | *bullet-time orbit* |
| racing drone, one-take drone | *FPV dive*, *pass-through movement* |
| turning in the middle of a table | *lazy susan* |
| POV | *first-person view* |
| oner, long take | one long `path`, 10 s or more |
| focus pull | *rack focus to the hero* |
| invisible cut, whip transition | *hidden cut* |
