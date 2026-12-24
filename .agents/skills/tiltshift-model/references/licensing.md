# Licensing

## The rule

Our code, recipes and models are MIT. Anyone may use, change and sell them, and must keep the license notice. MIT covers only what we made. Third-party parts keep their own terms, and being compatible does not turn them into MIT. So a model may contain only our own geometry, shaped by data that allows commercial use, changes and redistribution without passing its license on.

## What may shape a model

| Input | Use in a model |
| --- | --- |
| U.S. federal data (USGS, Census, NOAA) | Yes. Public domain. Keep the credit |
| City open data in the register (NYC Open Data, DataSF, Boston PDDL, MassGIS) | Yes. Keep the credit and any stated conditions |
| Wikidata CC0 [P625 positions](../../../../docs/sources.md#wikidata-positions) | Check the original source. Pin the revision, hash and statement for placement in the lot PR. Exclude restricted imports. |
| Government data missing from the register | Include supported inputs in a standalone lot PR after checking the grant. Review new publishers and shared pack additions separately. |
| CC0 or public domain measurements | Yes, after confirming the publisher really holds the rights |
| News, Wikipedia, an architect's page, photos, street imagery | Facts only, such as a floor count or facade material. `kind: reference`, `terms: reference-only`. Never trace, measure pixels or copy text |
| CC BY data | Not without a data review. Credit must stay with every copy |
| OpenStreetMap | No. Not its coordinates, outlines, heights, names or IDs |
| Google, Apple, Mapbox, Bing or other commercial maps and 3D imagery | No |
| Downloaded meshes, plans, textures, scans, logos or artwork | No, even when free to download |
| Share-alike, noncommercial, no-derivatives, GPL or unknown terms | No |

If the only good source is in a "No" row, measure from a permitted one or leave the model out. Checking a restricted source against another does not clear geometry that came from it.

Leave out logos and sign lettering. A blank sign shape is fine. Sculpture and public art need permission or publication before 1931. The [building and photo rules](../SKILL.md#buildings-photos-and-artwork) have the details.

## Rest of the project

These matter when a change goes beyond the model folder.

- **OpenStreetMap** is ODbL. The optional live world layer uses it unmodified, as a separate source, with a visible "© OpenStreetMap contributors" credit. Never merge it into city files, catalogs or models.
- **MapLibre GL JS**, including our patched copy, is BSD 3-Clause. Keep its notice and do not suggest that MapLibre endorses us.
- **Mapbox GL JS** version 2 and later is proprietary. Do not copy code from it.
- **Earcut** is ISC. Keep its notice in the bundle.
- **Geist**, the site font, is SIL OFL. Keep `OFL.txt` with it and do not sell the font alone.

[NOTICE.md](../../../../NOTICE.md) has the credits that ship. Update it if a new publisher appears. Tools check that a record is complete, not that it is true, so open the terms yourself.
