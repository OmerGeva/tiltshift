# Geographic inputs for individual lots

The [lot survey register](../compiler/lot_surveys.json) pins a publisher, download, licence, credit and SHA-256 for each archive. Keep the original data outside Git. These are inputs to original, illustrative building models. No licence on the recipe replaces the publisher's terms.

1. Match the site independently and check the original source, its licence, the download and the archive digest. A newer archive with the same name needs a fresh review.
2. Use a project ID starting with the registered city and a dash. Copy the entry under its exact key into the project's dataset register and add a specific use. Include the credit and links to the source and licence in the city's sources.
3. Cite the dataset with the model command. Give the record IDs and explain what's measured, adapted and estimated. Keep credit with every copy. A matching register entry only validates the declaration. Review the actual geometry, feature identity, dates, rights and positioning separately.

## Toronto

Use the 2026 shapefile from [City of Toronto 3D Massing](https://open.toronto.ca/dataset/3d-massing/). Use City Planning and Geospatial Competency Centre building records only. Cite the building ID and component heights. Treat it as an illustration. Exclude parcel records and third-party material. Check the coordinate system in the archive before transforming to longitude and latitude.

Contains information licensed under the [Open Government Licence – Toronto](https://open.toronto.ca/open-data-licence/).

## London

Use the TQ Building layer of [OS OpenMap Local](https://www.ordnancesurvey.co.uk/products/os-open-map-local). Identify the feature by its ID. The outlines are generalized. Reject ambiguous groups of buildings. Use an appropriate transformation from British National Grid and check the result at street level.

Contains Ordnance Survey data © Crown copyright and database right 2026. [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

## Mumbai, Singapore and Ho Chi Minh City

[Google Research Open Buildings v3](https://sites.research.google/gr/open-buildings/) provides machine-inferred building polygons. Use the [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) option. Google Research provides the data without warranty. Cite the S2 tile, full plus code, centroid and confidence. Specify the changes made to derive a position or approximate dimensions. Avoid low-confidence polygons, uncertain roof displacement and merged or missing footprints. Inspect independent references before accepting any match. Only the dataset is covered here. No imagery is included.
