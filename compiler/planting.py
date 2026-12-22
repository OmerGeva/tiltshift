"""Group the common names and botanical names in city tree inventories.

The forms are illustrations. The database often includes planting sites
and stumps, so a row alone doesn't imply a standing tree.
"""
import re

UNPLANTED = re.compile("planting site|empty pit|stump|vacant|potential site|tree removed")
FAMILIES = (
    ("palm", 0, r"palm|washingtonia|phoenix canariensis"),
    ("pine", 0, r"spruce|pinus|picea|cedar|\bpine\b|cypress|fir\b|sequoia"),
    ("tree", 1, r"platanus|planetree|plane tree|sycamore|quercus|\boak\b"),
    ("tree", 2, r"gleditsia|honey ?locust|ulmus|\belm\b|zelkova|robinia"),
    ("tree", 3, r"pyrus|pear\b|populus|poplar|hornbeam|carpinus"),
    ("tree", 4, r"prunus|cherry|dogwood|cornus|crab ?apple|malus|redbud|cercis"),
    ("tree", 5, r"ginkgo|maidenhair"),
    ("tree", 6, r"salix|willow"),
)
FORMS = tuple((kind, form, re.compile(pattern)) for kind, form, pattern in FAMILIES)


def transport_clearance(features):
    """Space to keep free of inferred trees even if a survey classified
    tall structure returns as vegetation. Explicit mapped trees win.
    """
    import shapely as sh
    exclude=[]
    for kind, tags, shape in features:
        if kind == "rail":
            exclude.append(shape.buffer(3.24, quad_segs=2))
        elif kind == "bridge":
            exclude.append(shape)
        elif kind == "road" and tags[5]:
            width, lanes = tags[1:3]
            if lanes and tags[0] in ("motorway", "trunk"):
                width=min(width, lanes*3.71+1.61)
            exclude.append(shape.buffer(width*.5+.8, quad_segs=2))
    return exclude


def canopy(species):
    name = species.lower()
    if not name:
        return "tree", 0
    if UNPLANTED.search(name):
        return None
    for kind, form, pattern in FORMS:
        if pattern.search(name):
            return kind, form
    return "tree", 0
