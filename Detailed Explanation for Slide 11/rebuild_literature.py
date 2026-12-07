"""Rebuild this bilingual comparison from editable literature.json."""
from pathlib import Path
import json,sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'scripts'))
from literature_support import comparison
data=json.loads((HERE/'literature.json').read_text())
for lang,fn in [('zh','README.md'),('en','README_EN.md')]:
    page=data['languages'][lang]
    text=page['prefix']+page['intro']
    for s in page['sections']:
        text+=s['title']+'\n\n'+comparison(s['left_md'],s['right_html'],HERE,language=lang,left_summary=s['left_summary'])+'\n'
    (HERE/fn).write_text(text)
