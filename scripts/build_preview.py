"""Create a single offline HTML file that contains the entire site."""
import base64, mimetypes, re, sys
from pathlib import Path
site=Path(__file__).resolve().parent.parent/'site'
def datauri(p):
    return f'data:{mimetypes.guess_type(p)[0] or "application/octet-stream"};base64,'+base64.b64encode(p.read_bytes()).decode('ascii')
html=(site/'index.html').read_text()
css=(site/'css/style.css').read_text()
css=re.sub(r'url\(([^)]+)\)',lambda m:'url("'+datauri((site/'css'/m[1].strip("\'\"")).resolve())+'")',css)
html=html.replace('<link rel="stylesheet" href="css/style.css">','<style>'+css+'</style>')
html=re.sub(r'src="(assets/[^"]+)"',lambda m:'src="'+datauri(site/m[1])+'"',html)
scripts=[]
def embed(m):
    scripts.append('<script>\n'+(site/m[1]).read_text().replace('</script','<\\/script')+'\n</script>')
    return ''
html=re.sub(r'<script defer src="([^"]+)"></script>',embed,html)
html=html.replace('</body>','\n'.join(scripts)+'\n</body>')
Path(sys.argv[1]).write_text(html)
