# Blockout to film: instructions for AI agents

Somebody gave you this repo because they want a film shot with an exact camera move. You build a grey scene in Blender from a JSON file. A video model then turns the grey video into a real shot. The user does not have to know Blender.

The whole knowledge is in [docs/bible.md](docs/bible.md), sorted by question. Read the chapter you need before you build, and look at "What is wrong with my picture?" before you show a picture. Composition, light and edit styles are in [docs/look-and-edit.md](docs/look-and-edit.md): name the composition of every shot you plan.

## If the user is a beginner
Many users never opened Blender. Speak their language, use short sentences and explain a new word once. Ask one question at a time. Do the work yourself and never send them to a terminal, unless a login needs them.

1. **Get the repo.** `git clone https://github.com/zenkovski/blockout-to-film`. No git? Download https://github.com/zenkovski/blockout-to-film/archive/refs/heads/main.zip and unpack it.
2. **Check Python.** No Python 3.10 or newer? Windows: `winget install -e --id Python.Python.3.12`. Mac: `brew install python`.
3. **Run `python doctor.py`.** It lists what is missing with the command for this system. Tell the user in one message what you want to install, that it is free, and wait for one yes. Then install it all and run `doctor.py` again. A program you just installed may need a new terminal.
4. **Show that it works.** Render `scenes/market.json` and show the video. Now they know what a grey video is.
5. **Ask for the shot.** "Send me a picture or a clip you like, or tell me what you want to see." With a clip, run `reference.py` and look at the sheet. Take the technique, do not copy the picture.
6. **Go on with "Start here"**, step 3. Show every grey version and ask what to change.
7. **Offer the free way first:** Blender only. Say what a video model or the cloud would cost only when they need it.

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

## A finished film in Blender, at home or in the cloud
1. The grey scene is `out/<name>/scene.blend`. For the real look write `out/<name>/real.py`: it opens that file, swaps boxes for free models, adds materials, light and Cycles, and saves `out/<name>/real.blend`. The camera stays. Read [docs/build-a-scene.md](docs/build-a-scene.md) and [docs/car-film.md](docs/car-film.md) first. `python assets.py find <word>` and `get <name>` bring free CC0 things. For anything else tell the user the source, licence and size before you download it. Check the licence of every model and write down its author.
2. Render one picture at home: `python cloud.py out/<name>/real.blend 1-240 --home`. It prints the time for all of them. Show the picture and fix the look now.
3. Too slow? Explain Modal in simple words: rented graphics cards, $30 free every month on the Starter plan, a payment card must be on file. The user makes the account. If they are under 18, an adult does it. `cloud.py` has a hard limit of $25 for a month, do not raise it. As a second lock help the user set the Workspace budget in the Modal settings to $25. With a card on file Modal charges for use above the free $30.
4. `pip install modal`, then `python -m modal setup` opens the browser and the user logs in. Never ask for the key in the chat.
5. `python cloud.py out/<name>/real.blend 1-240 --cards 5` shows time and price. Say both and wait for a yes. Then run one picture with `--yes`, show it, say the new price and wait for a yes again before the whole film.
6. Make the video: `ffmpeg -framerate 24 -start_number 1 -i out/cloud/<name>/%05d.png -c:v libx264 -crf 16 -pix_fmt yuv420p film.mp4`. Then run `check_film.py`.

## Rules
- Blender is free. A video model costs money. Say the price and the `risk` of the move and wait for a yes. Never add `--yes` to `film.py` or `cloud.py` before that.
- Never write a key into a file in this repo.
- New shot = new file in `scenes/`. Do not write a new Blender script for one scene.
- Prefer `"figure": true` for people near the lens and give every person an `"as"`.
- Put the English name of the camera move into `action` in `story`, so the model gets it as a picture and as words.
- After a change of code, scenes or moves run `python -m unittest discover tests`.
- After a change of `moves.json` run `python moves.py`. Do not edit `docs/camera-moves.md` by hand.
