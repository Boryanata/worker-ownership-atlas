"""Extracted roads from the supplied Barcelona OSM PBF, using ogr2ogr as described in README."""
import json, math, sys
from pathlib import Path
def xy(p):
 x,y=p; return (round(x*100,4),round(-math.degrees(math.log(math.tan(math.pi/4+math.radians(y)/2)))*100,4))
groups={'major':[],'minor':[]}
for f in json.load(open(sys.argv[1]))['features']:
 g=f['geometry'];t=g['type']
 lines=[g['coordinates']] if t=='LineString' else g['coordinates'] if t=='MultiLineString' else []
 key='major' if f['properties']['highway'] in ['primary','secondary','tertiary','motorway','trunk'] else 'minor'
 for l in lines:
  if len(l)>1: groups[key].append('M'+'L'.join(f'{a:g},{b:g}' for a,b in map(xy,l)))
out={k:' '.join(v) for k,v in groups.items()}
(Path(__file__).resolve().parents[1]/'site/js/streets-data.js').write_text('window.ATLAS_STREETS='+json.dumps(out,separators=(',',':'))+';')
