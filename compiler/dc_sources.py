"""Catalog identities for the District's reviewed numeric and vector surveys."""

from hashlib import sha256
import re
from typing import NamedTuple

OCTO = "Office of the Chief Technology Officer"
DDOT = "District Department of Transportation"
OP = "Office of Planning"
LICENSE = "https://creativecommons.org/licenses/by/4.0/"
HEIGHTS = "https://services.arcgis.com/neT9SoYxizqTHZPH/arcgis/rest/services/3D_Buildings_2024_Maximum_Height_Web_Scene_WSL1/FeatureServer/0"


class Survey(NamedTuple):
    item: str
    layer: int
    name: str
    agency: str
    use: str

    @property
    def url(self):
        return "https://www.arcgis.com/home/item.html?id=" + self.item

    @property
    def credit(self):
        return f"Open Data DC, {self.agency} — {self.name}. Adapted by Tiltshift. CC BY 4.0, supplied without warranty."

    @property
    def metadata(self):
        return f"https://www.arcgis.com/sharing/rest/content/items/{self.item}?f=json"

    def check_metadata(self, item):
        """Require the exact District item, publishing account and reviewed grant."""
        markup = item.get("licenseInfo") or ""
        grant = " ".join(re.sub(r"<[^>]*>", "", markup).split())
        expected = "This work is licensed under a Creative Commons Attribution 4.0 International License."
        # The height service adds a survey age and accuracy warning. Recheck any change,
        # including a new restriction before an otherwise unchanged license statement.
        if self is SURVEYS["dc-heights"]:
            valid = sha256(grant.encode()).hexdigest() == "e675ead5395f08c41b515d640088c81a84c146c25be6be425b95b568881b284e"
        else:
            valid = grant == expected
        for url in re.findall(r"""href\s*=\s*["']([^"']+)["']""", markup, re.I):
            if url.replace("http://", "https://").replace(":443/", "/") != LICENSE:
                valid = False
        if item.get("id") != self.item or item.get("owner") != "DCGISopendata" or not valid:
            raise ValueError(f"Review the publisher and terms of {self.name}")

    @property
    def download(self):
        return f"https://opendata.dc.gov/api/download/v1/items/{self.item}/geojson?layers={self.layer}"


SURVEYS = {
    "dc-footprints": Survey("65246daf2e12425bae77e12dab00336f", 1, "Building Footprints 2023", OCTO,
                            "Roof-line polygons, including courtyards, canopies and monuments. Matched by OBJECTID."),
    "dc-heights": Survey("e402982650f04bc0aee600f2ab058427", 0, "2024 building height statistics", OCTO,
                         "Only the numeric roof statistics and identifiers. No multipatches. Some sites lack observations."),
    "dc-places": Survey("f323f677b3f34fe08956b8fcce3ace44", 3, "Points of Interest", OCTO,
                        "Master Address Repository place names and points for site identification."),
    "dc-historic": Survey("288a8c4db1b641b28748dbad958b5272", 23, "Historic Landmarks", OP,
                          "Historic site names, designations and boundaries for identifying buildings and plazas."),
    "dc-water": Survey("db65ff0038ed4270acb1435d931201cf", 24, "Waterbodies", OCTO,
                       "Shorelines of rivers, lakes, reservoirs, pools and waterways."),
    "dc-hydro": Survey("96ce9f448a3248aba6d2d4642d7fa4f0", 6, "Hydrography Lines 2023", OCTO,
                       "Visible dock and pier outlines, joined at the bank. Only the Dock or Pier class is used."),
    "dc-roads": Survey("e8299c86b4014f109fedd7e95ae20d52", 61, "Roads", OCTO, "Paved carriageways and curbs."),
    "dc-centerlines": Survey("6b05d209ce1f45f1b6c537fac8cec386", 48, "Roadway Functional Classification", DDOT,
                             "Public street geometry, names, classes and reported lane dimensions."),
    "dc-walks": Survey("2347fa1f3fd9412dbf11aa6441ddca8b", 83, "Sidewalks", OCTO,
                       "Walkways, plazas and recreational paths, including the grounds of public buildings."),
    "dc-rail": Survey("3c04e94c2a574061a5bbf25a5e7feb27", 78, "Railroads", OCTO, "Visible rail alignments."),
    "dc-land-use": Survey("4dbc33ec9ee44e2092f23ea072501533", 4, "Existing Land Use", OCTO,
                          "Selected estate and campus lots bound illustrative lawns beneath buildings and paths."),
    "dc-parks": Survey("287eaa2ecbff4d699762bbc6795ffdca", 9, "Parks and Recreation Areas",
                       "Department of Parks and Recreation", "Park property boundaries and names."),
    "dc-nps": Survey("14eb1c6b576940c7b876ebafb227febe", 10, "National Parks", "DC GIS",
                     "Federal reservations and open space, with selected park labels."),
    "dc-fields": Survey("802512707609420fba8aee2bca52b453", 7, "Recreation Fields", OCTO, "Courts and playing fields."),
    "dc-bridges": Survey("c1aa6234b4df416aa319dbb78bc3e184", 9, "Bridge and Tunnel Entrances", OCTO,
                         "Bridge locations to associate road sections with elevated decks."),
    "dc-capitol": Survey("d9e8c786c9694e47979ef71a5c2f1a7a", 5, "Architect of the Capitol", "DC GIS",
                         "Jurisdiction line used to suggest the lawn beneath the mapped Capitol grounds and paving."),
    "dc-canopy": Survey("08bda06465a74cd59a6d4231d882588d", 11, "DC Trees", DDOT,
                        "Tree locations and estimated heights from the 2022 laser survey and municipal inventory."),
    "dc-trees": Survey("f6c3c04113944f23a7993f2e603abaf2", 23, "Urban Forestry Street Trees", DDOT,
                       "Tree position, diameter and species. Crown heights are illustrative."),
    "dc-boundary": Survey("7241f6d500b44288ad983f0942b39663", 10, "Washington DC Administrative Boundary", OCTO,
                          "Coverage field and District boundary check."),
}
