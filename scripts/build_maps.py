"""Generate compact, offline web geometry from the original GISCO and Generalitat data."""
import csv, json, math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SITE=ROOT/'site'
GEO=ROOT/'research/geography'
def read(p): return json.load(open(p))
def project(p):
    lon,lat=p[:2]; lat=max(-80,min(80,lat))
    return (round(lon*100,3), round(-math.degrees(math.log(math.tan(math.pi/4+math.radians(lat)/2)))*100,3))
def path(rings):
    return ' '.join('M'+'L'.join(f'{x:g},{y:g}' for x,y in map(project,r))+'Z' for r in rings if len(r)>3)
def polygons(geom):
    if geom['type']=='Polygon': return [geom['coordinates']]
    elif geom['type']=='MultiPolygon': return geom['coordinates']
    return []
def area(ring):
    return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(ring,ring[1:]))/2)
def geom_path(geom, crop=None, min_area=0):
    polys=[]
    for poly in polygons(geom):
        if not poly or area(poly[0])<min_area: continue
        if crop and not any(crop[0]<=c[0]<=crop[2] and crop[1]<=c[1]<=crop[3] for c in poly[0]): continue
        polys.extend(poly)
    return path(polys)
def bounds(pairs):
    xy=list(map(project,pairs));xs,ys=zip(*xy);return [min(xs),min(ys),max(xs)-min(xs),max(ys)-min(ys)]
# Include Mediterranean neighbors for visual context; omit overseas territories from the European view.
countries=[]
for f in read(GEO/'CNTR_RG_20M_2024_4326.geojson')['features']:
    p=f['properties'];d=geom_path(f['geometry'],(-26,26,46,72),.004)
    if d:countries.append({'id':p['CNTR_ID'],'name':p.get('NAME_ENGL',p['CNTR_NAME']),'d':d})
rows=list(csv.DictReader(open(ROOT/'research/spain-worker-cooperatives-2024.csv')))
spain={r['nuts2']:{'name':r['region'],'coops':int(r['worker_cooperatives_as_printed']),'jobs':int(r['direct_worker_member_jobs_as_printed'])} for r in rows}
regions=[]
for f in read(GEO/'NUTS_RG_03M_2024_4326_LEVL_2.geojson')['features']:
    p=f['properties'];id=p['NUTS_ID']
    if p['CNTR_CODE']!='ES' or id not in spain:continue
    d=geom_path(f['geometry'],None,.0000001)
    coords=[c for poly in polygons(f['geometry']) for c in poly[0]]
    # Approximate bbox centers are only used for region labels (not recorded locations).
    xs,ys=zip(*(c[:2] for c in coords))
    regions.append(dict(id=id,d=d,center=project([(min(xs)+max(xs))/2,(min(ys)+max(ys))/2]),**spain[id]))
topo=read(SITE/'data/municipalities-web.topojson'); sx,sy=topo['transform']['scale'];tx,ty=topo['transform']['translate']
arcs=[]
for arc in topo['arcs']:
    x=y=0;out=[]
    for dx,dy in arc:
        x+=dx;y+=dy;out.append([x*sx+tx,y*sy+ty])
    arcs.append(out)
def ring(inds):
    r=[]
    for i in inds:
        a=arcs[i] if i>=0 else arcs[~i][::-1]
        r.extend(a if not r else a[1:])
    return r
municipalities=[]
for g in topo['objects']['municipalities']['geometries']:
    p=g['properties'];rs=g['arcs'] if g['type']=='Polygon' else [r for poly in g['arcs'] for r in poly]
    municipalities.append(dict(id=p['code'],name=p['name'],d=path([ring(r) for r in rs]),count=p['count'],center=project([p['longitude'],p['latitude']]),sectors=[p['services'],p['industry'],p['construction'],p['agriculture']]))
neighborhoods=[]
for f in read(GEO/'barris.geojson')['features']:
    p=f['properties']; coords=[c for poly in polygons(f['geometry']) for c in poly[0]]
    if not coords:continue
    xs,ys=zip(*(c[:2] for c in coords))
    neighborhoods.append({'id':p['BARRI'],'name':p['NOM'],'d':geom_path(f['geometry']),'center':project([(min(xs)+max(xs))/2,(min(ys)+max(ys))/2]),'district':p['DISTRICTE']})
out=dict(countries=countries,regions=regions,municipalities=municipalities,neighborhoods=neighborhoods,views={'europe':bounds([[-15,35],[33,64]]),'spain':bounds([[-10.1,35.5],[4.6,44.1]]),'canary':bounds([[-18.5,27.4],[-13.0,29.5]]),'catalunya':bounds([[.05,40.43],[3.5,43.0]]),'barcelona':bounds([[2.075,41.30],[2.24,41.48]])})
(SITE/'js/geometry-data.js').write_text('window.ATLAS_GEOMETRY='+json.dumps(out,separators=(',',':'),ensure_ascii=False)+';\n')
print('Geometry:',len(countries),'countries,',len(regions),'regions,',len(municipalities),'municipalities,',len(neighborhoods),'neighborhoods')
print('Municipality sum:',sum(m['count'] for m in municipalities))
assert len(regions)==19 and sum(m['count'] for m in municipalities)==3654
