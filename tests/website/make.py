"""Compile one object several times, each with the parts drawn so far.

Reads {"city", "id", "out", "steps", "open", "trees"} from standard input. A step is a list of
[first, last] lines of model.py. Every surface, light and tree belongs to the
step whose lines drew it, so the recipe runs unchanged. Anything outside the
listed lines waits for the last step, which is always the whole object.
"open" lists boxes to clear of neighbours, [x, y, width, depth] in the metres
of the recipe, so a tower shows its base. "trees" clears just the planting.
"""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]/"compiler"))
import art
import landmarks
from common import City
from object_cli import compile_one

job = json.load(sys.stdin)
steps = job["steps"]
source = str(landmarks.recipe(City(job["city"]).path/"landmarks"/job["id"]))


def step_of(line):
    return next((i for i, spans in enumerate(steps) if any(a <= line <= b for a, b in spans)), None)


class Partial(art.Model):
    upto = 0

    def shown(self):
        frame = sys._getframe(2)
        while frame:
            if frame.f_code.co_filename == source:
                step = step_of(frame.f_lineno)
                if step is not None:
                    return step <= self.upto
            frame = frame.f_back
        return self.upto == len(steps)-1

    def tri(self, *a):
        if self.shown(): super().tri(*a)

    def light(self, *a, **k):
        if self.shown(): super().light(*a, **k)

    def tree(self, *a, **k):
        if self.shown(): super().tree(*a, **k)

    def wire(self, *a):
        if self.shown(): super().wire(*a)


angle = []
load = landmarks.runpy.run_path
def site(path):
    recipe = load(path)
    if path == source:
        place = recipe["PLACE"]
        place["replace"] = place.get("replace", []) + job.get("open", [])
        place["clear"] = place.get("clear", []) + job.get("open", []) + job.get("trees", [])
        angle.append(math.radians(place.get("angle", 0)))
    return recipe


landmarks.runpy.run_path = site
landmarks.Model = Partial
for Partial.upto in range(len(steps)):
    out = Path(job["out"])/str(Partial.upto+1)
    item = compile_one(City(job["city"]), job["id"], out)
    if job.get("open"):
        path = out/job["city"]/"city.json"
        data = json.loads(path.read_text())
        ox, oy, *_ = item["position"]
        c, d = math.cos(angle[0]), math.sin(angle[0])

        def inside(m):
            dx, dy = m["position"][0]-ox, m["position"][1]-oy
            u, v = dx*c+dy*d, dy*c-dx*d
            return any(abs(u-x) < w/2 and abs(v-y) < h/2 for x, y, w, h in job["open"])
        data["landmarks"] = [m for m in data["landmarks"] if m["id"] == job["id"] or not inside(m)]
        path.write_text(json.dumps(data))
