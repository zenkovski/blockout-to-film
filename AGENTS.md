# Blockout to film: instructions for AI agents

Somebody gave you this repo because they want a film shot with an exact camera move. You build a grey scene in Blender from a JSON file. A video model then turns the grey video into a real shot. The user does not have to know Blender.

## First decide: video model or Blender only
- People, cars, streets, animals, weather: grey video plus a video model. Follow "Start here".
- A product with a label, a logo or text that must be exact (bottle, can, box, phone): make the whole film in Blender. Follow [docs/product-film.md](docs/product-film.md). It costs only time.
- A realistic car, or any 3D model that must stay the same in every shot: Blender only. Follow [docs/car-film.md](docs/car-film.md).
- Both: film the place with the video model and render the product shot in Blender. Cut them together.

## Start here
1. Ask the user three things, if they did not say them: what is in the picture, what the camera does, how many seconds. If they have a picture, look at it. Do not ask for technical names. The user talks in their own words or shows a clip, and you choose the move, the lens and the look with [docs/pick-a-shot.md](docs/pick-a-shot.md).
2. Check the tools: Python 3.10 or newer and Blender 5 are enough for the grey video. If `blender` is not found, look for its full path, on Windows for example `C:\Program Files\Blender Foundation\Blender 5.3\blender.exe`. If it is not installed, ask before you install it.
3. Copy the closest file in `scenes/` to `scenes/<name>.json` and change it. The format is in README.md under "Scene file: all options". Camera settings to copy are in `moves.json`: `groups` are moves, `looks` are lens, sensor and light for a feeling, `words` are tricks for the prompt or the edit. Put the name of the move into `"move"` of the scene.
4. Render: `blender -b --factory-startup --python blockout.py -- scenes/<name>.json`. If it prints `PROBLEM:`, fix the scene and run it again. Do not use `--force`. A `WARNING:` does not stop you, but tell the user about it before they pay.
5. Look at `overview.png`, `start.png`, `middle.png` and `end.png` in `out/<name>/`. Is the hero visible? Does the camera do what the user asked? Fix it now, this step is free.
6. If the user wants the colourful Blender look for a "before and after" video, add `--candy` to the command in step 4. It also makes `candy.mp4`. Never send that one to the video model: the prompt talks about a yellow hero.
7. Show `out/<name>/blockout.mp4` to the user and wait for their opinion.
8. Make the prompt: `python prompt.py scenes/<name>.json --no-picture`. Leave out `--no-picture` when the user has a picture of the hero.
9. Film it in one of two ways:
   - The user does it: give them `blockout.mp4` and the prompt. They upload both to a video model that takes a reference video.
   - You do it: `python film.py scenes/<name>.json` shows the price. It needs the key `SEGMIND_API_KEY`.
10. Check the result: `python reference.py out/<name>/blockout.mp4 out/<name>/film.mp4`. Then run `python check_film.py out/<name>/film.mp4` and look at the film yourself. Say that you see pictures only, not movement or sound.
11. Extras, all free: `buildup.py` makes a film of how the scene was built, `beats.py` gives the seconds for cuts on the music, `compare.py --beside` puts plan and film next to each other.

## Rules
- Blender is free. A video model costs money. Say the price and the `risk` of the move and wait for a yes. Never add `--yes` to `film.py` before that.
- Never write a key into a file in this repo.
- New shot = new file in `scenes/`. Do not write a new Blender script for one scene.
- Prefer `"figure": true` for people near the lens and give every person an `"as"`.
- Put the English name of the camera move into `action` in `story`, so the model gets it as a picture and as words.
- After a change of code, scenes or moves run `python -m unittest discover tests`.
- After a change of `moves.json` run `python moves.py`. Do not edit `docs/camera-moves.md` by hand.
