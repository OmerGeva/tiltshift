"""Official geographic layers for the example packs.

Download just the selected columns. The state structures file is large so
we clip it with a bounding box in the Massachusetts state plane.
"""

COUNTIES = {
    "nyc":"36005 36047 36061 36081 36085 36119 36059 34003 34017 34013 34039 34031 34023 34025",
    "bos":"25025 25021 25017 25009",
    "sf":"06075 06041 06001 06081 06013",
    "dc":"51013",  # Arlington roads continue the District’s Potomac crossings.
}

def tiger(code,theme):
    filename = f"tl_2025_{code}_{theme}.zip"
    url = f"https://www2.census.gov/geo/tiger/TIGER2025/{theme.upper()}/{filename}"
    return url,filename


NY_TABLES = [
    ("inkn-q76z","centerline","the_geom,physicalid,status,bike_lane,trafdir,rw_type,objectid,fcc,nonped,boroughcode,seglocstatus,posted_speed,streetwidth,from_level_code,to_level_code,carto_display_level,number_travel_lanes,number_total_lanes,full_street_name,segment_type,segment_type_value,street_name,stname_label,l_low_hn,l_high_hn,r_low_hn,r_high_hn","physicalid"),
    ("pjs3-c3z5","water","the_geom,name,source_id,feat_code,sub_code,status","source_id"),
    ("59xk-wagz","shore","the_geom,source_id,sub_code,feat_code,status","source_id"),
    ("enfh-gkve","park","multipolygon,objectid,gispropnum,signname,typecategory,subcategory,retired","objectid"),
    ("j55h-3upk","play","shape,system,publicname","system"),
    ("weh8-3ujf","fields","shape,system,description,synturf_location,turf_type,retired","system"),
    ("mk9u-qu7i","green","multipolygon,system,sitename,featurestatus","system"),
    ("vjbm-hsyr","trail","shape,park_name,width_ft,trail_name,parkid","parkid"),
    ("gthc-hcne","boro","the_geom,borocode,boroname","borocode"),
    ("6hbv-tek4","pier","the_geom,source_id,sub_code,feat_code,elevation,status","source_id"),
    ("mzxg-pwib","bike","the_geom,segmentid,bikeid,status,onoffst,facilitycl,street","segmentid"),
    ("esmy-s8q5","seat","the_geom,category,on_street","on_street"),
    ("6uj9-35vn","pool","the_geom,source_id,sub_code,feat_code,status","source_id"),
    ("k5k6-6jex","plaza","the_geom,objectid,plazaname","objectid"),
    ("anc7-97cy","rail","the_geom,source_id,feat_code,sub_code,name,status","source_id"),
    ("dwer-xbgx","station","the_geom,source_id,sub_code,feat_code,status","source_id"),
    ("de3m-c5p4","signal","the_geom,location","location"),
]
BOS = {
    "park": "66a3324e-066f-4caf-897b-a2b4dcb8bc42/resource/ccc038ce-5602-42d0-b4c6-87f60c116ea3/download/open_space.geojson",
    "centerline": "b9b8b634-f28a-410f-9727-b53d0d006308/resource/e850cfd2-2c6e-4af6-9ac4-e03019412d1e/download/boston_street_segments_sam_system.geojson",
    "furniture": "0ab7eb75-f3f3-4aea-8bf1-ae11dbfe1e32/resource/0826fc19-4ff8-44a5-b9c4-916960d8cfb3/download/park_features.geojson",
    "land": "a70595d2-fd38-4bcb-8a81-6f7807621d38/resource/dade0744-a486-44c7-be7d-07240a89dca4/download/city_of_boston_outline_boundary_water_excluded.geojson",
}
SF_TABLES = [
    ("3psu-pn9h","centerline","line,cnn,active,classcode,layer,nhood,oneway,streetname,lf_fadd,lf_toadd,rt_fadd,rt_toadd","cnn"),
    ("emxt-b6yg","curb","the_geom,layer,featsubtyp,objectid","objectid"),
    ("3nje-yn2u","park","the_geom,map_park_n,gis_fd_pk","gis_fd_pk"),
    ("38b7-6db3","fields","shape,objectid,functional_area_type,functional_area_subtype,facility_name","objectid"),
    ("rny7-88gk","trail","shape,objectid,asset_type,asset_subtype,asset_name","objectid"),
    ("ybh5-27n2","signal","shape,objectid,type","objectid"),
    ("txuc-3kzm","land","the_geom,objectid,innerwater","objectid"),
    ("xgse-mjer","water","the_geom,objectid,body_type,body_name","objectid"),
    ("h8n7-e4ns","row","the_geom,fid_1,cnn","fid_1"),
]

def requests_for(key):
    from fetch import NYC,SF,download,table
    if key=='nyc':
        for id,name,fields,order in NY_TABLES:
            yield (table,NYC,id,'nyc-'+name,fields,order)
    if key=='sf':
        for id,name,fields,order in SF_TABLES:
            yield (table,SF,id,'sf-'+name,fields,order)
    if key=='bos':
        for name,path in BOS.items():
            yield (download,'https://data.boston.gov/dataset/'+path,'bos-'+name+'.geojson')
        yield (download,"https://s3.us-east-1.amazonaws.com/download.massgis.digital.mass.gov/shapefiles/structures/structures_poly.zip","structures_poly.zip")
    for county in COUNTIES[key].split():
        for layer in ("edges","areawater"):
            yield (download,*tiger(county,layer))
    for state in sorted({county[:2] for county in COUNTIES[key].split()}):
        yield (download,*tiger(state,"arealm"))
