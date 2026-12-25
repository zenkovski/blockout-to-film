"""Writes the video prompt from the same scene file, so the words and the grey picture always agree.

python prompt.py scenes/market.json [--no-picture]
"""
import sys

from scene import load


def prompt(scene, picture=True):
    s = scene["story"]
    things = "\n".join(f"- {k}: {v}" for k, v in s["means"].items())
    others = [p for p in scene["people"] if not p.get("hero")]
    clothes = "".join(f"\n  {i}. {p['as']}" for i, p in enumerate((p for p in others if "as" in p), 1))
    shots = s.get("pictures", [])
    same = ", same face and clothes as in the pictures" if shots else ", same face and clothes as in @image1" if picture else ""
    gallery = "\nThe pictures:\n" + "\n".join(f"- @image{i}: {p['shows']}" for i, p in enumerate(shots, 1)) + "\n" if shots else ""
    hero = next(p for p in scene["people"] if p.get("hero"))
    shape = "figure" if hero.get("figure") or "body" in hero else "cylinder"
    crowd = f"- light cylinders: {len(others)} other real people, {s['others']}. Each one has a different face and different clothes. The flat plate shows where the face is.{clothes}" if others else "There is nobody else in the shot."
    timed = [w for w, on in (("the moments when the lamps go off and on", any("flicker" in b for b in scene["boxes"])), ("the moment when the arms open", "arms" in hero), ("the moments when the person turns", "body" in hero and "turn" in hero), ("every move of the arms and the upper body at the same second", "poses" in hero)) if on]
    extra = "".join(f", {w}" for w in timed)
    lettering = f"The only text in the shot: {s['text']}. No other text, signs or logos." if "text" in s else "No text, no signs, no logos."
    return f"""One continuous shot, {scene['seconds']} seconds, no cuts. Film the scene from @video1 as a real place with real people.

Take from @video1 only the camera path, its speed, the framing and where everything stands{extra}.
Do not take its look. The result has no grey boxes, no cylinders and nothing that looks like 3D.
{gallery}
What the shapes are:
- yellow {shape}: {s['hero']}{same}. This person is in the shot once. Nobody else has these clothes.
{crowd}
{things}
Every {shape} becomes a person. None stays in the picture.

Place: {s['place']}
Light and lens: {s['light']}
What happens: {s['action']}
Sound: {s['sound']} No music, no speech.
{lettering}"""


if __name__ == "__main__":
    print(prompt(load(sys.argv[1]), "--no-picture" not in sys.argv))
