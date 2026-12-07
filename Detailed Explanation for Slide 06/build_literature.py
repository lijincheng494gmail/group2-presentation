"""Rebuild both paired-column READMEs from literature.json; render SVGs afterward."""
from pathlib import Path
import json,sys
FOLDER=Path(__file__).resolve().parent
sys.path.insert(0,str(FOLDER.parent/'scripts'))
from literature_support import comparison
data=json.loads((FOLDER/'literature.json').read_text())
for lang,item in data['languages'].items():
    out=item['prefix']+item['intro']
    for sec in item['sections']:
        out+=sec['title']+'\n\n'+comparison(sec['left_markdown'],sec['right_html'],FOLDER,lang,sec['left_summary'],sec['right_summary'])+'\n'
    (FOLDER/item['filename']).write_text(out+item['footer'])
print('Rebuilt slide',data['slide'])
