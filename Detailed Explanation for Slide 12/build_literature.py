"""Rebuild this page's bilingual source/model comparison from literature.json."""
from pathlib import Path
import json,re,sys
FOLDER=Path(__file__).resolve().parent
sys.path.insert(0,str(FOLDER.parent/'scripts'))
from literature_support import split_sections,comparison
DATA=json.loads((FOLDER/'literature.json').read_text())
for language,filename in [('zh','README.md'),('en','README_EN.md')]:
    path=FOLDER/filename
    prefix,sections=split_sections(path.read_text())
    intro=('两列都提供可独立阅读的完整计算。左列注明原文位置，展开来源中的方程、证明与必要的中间代数；右列保留我们原模型的全部对应推导。点击两边的“具体数学说明”即可并排阅读。' if language=='zh' else 'Both columns provide self-contained calculations. The left identifies the source location and expands its equations, proof steps, and intermediate algebra; the right retains the full derivation for our original model. Open the mathematical details on both sides to read them together.')
    parts=[prefix,'\n'+intro+'\n\n']
    for title,_ in sections:
        key=re.match(r'###\s+(\d+\.\d+)',title).group(1)
        entry=DATA['sections'][key][language]
        parts.append(title+'\n\n'+comparison(entry['body'],entry['application_html'],FOLDER,language,left_summary=entry['summary'])+'\n')
    parts.append(DATA['footer'][language])
    path.write_text(''.join(parts))
print(FOLDER.name+': bilingual comparisons rebuilt')
