"""Summarize full-resolution source coverage without summing zoom levels."""
import json
from collections import Counter

from common import City, city_arg


def summarize(city):
    west, south, east, north = (int(x // 2048) for x in city.bounds)
    counts = Counter()
    trees = Counter()
    counted = 0
    for i in range(west,east):
        for j in range(south,north):
            stats = json.loads((city.temp / f"stats/{i}_{j}.json").read_text())
            if 'trees' in stats:
                trees.update(stats['trees'])
                counted+=1
            for name, fields in stats.items():
                if not name.startswith('3/'):
                    continue
                size, surfaces, paths, n, objects, labels, faces, municipal, survey, parts, lidar, alt = (fields + [0,0])[:12]
                hudson = fields[12] if len(fields)>12 else 0
                if hudson:
                    counts.update(hudson_volumes=hudson)
                counts.update(footprints=n, municipal=municipal, infill=n-municipal-hudson, survey=survey,
                              parts=parts, lidar_shapes=lidar, single_height=n-survey-parts-lidar,
                              lidar_height_only=alt, fine_tiles=1)
    if counts["fine_tiles"] != (east-west)*(north-south)*16:
        raise ValueError("Expected stats for every fine-resolution tile. Run a complete pack.")
    result = dict(counts)
    if counted==(east-west)*(north-south):
        result['tree_sources'] = dict(trees)
    deck_report=city.temp/"deck_stats.json"
    if deck_report.exists() and (city.temp/"decks.json").exists():
        result['bridge_profiles']=json.loads(deck_report.read_text())
    detail = city.temp/'estimates/stats.json'
    if counts["lidar_shapes"] and detail.exists():
        report = json.loads(detail.read_text())
        shapes = {k: report.get(k,0) for k in ('gable','hip','shed','steps')}
        if sum(shapes.values())==counts["lidar_shapes"]:
            result["roof_fit"] = shapes
            result["roof_fit"]["validation_points"] = report["shape_validation_points"]
            for k in ('baseline','error'):
                result["roof_fit"][k+"_m"] = round(
                    .01*report["shape_"+k+"_cm"]/report["shape_validation_points"],3)
        if report.get("estimated_canopies"):
            result["canopy_candidates"] = report['estimated_canopies']
    return result


if __name__ == "__main__":
    city = City(city_arg(__doc__).parse_args().city)
    result = summarize(city)
    print(city.id, result)
    (city.path / "coverage.json").write_text(json.dumps(result, indent=2)+"\n")
