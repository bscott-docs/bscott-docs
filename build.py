from pathlib import Path
from html import escape
import re
def inline(s):
    return re.sub(r'`([^`]+)`',r'<code>\1</code>', escape(s))
intro,*cases=Path('work.md').read_text().strip().split('\n## ')
name,role,lead,bio=[x for x in intro[2:].splitlines() if x]
out=f'<header><strong>{name}</strong><a href="https://github.com/bscott-rh">GitHub ↗</a></header><main><div class="hero"><small>{role}</small><h1>{lead}</h1><p>{bio}</p></div><nav aria-label="Selected work">'
stories=''
for i,case in enumerate(cases,1):
    title,tag,*parts=[x for x in case.splitlines() if x]
    out+=f'<a href="#work{i}"><b>0{i}</b> {tag.split(" / ")[0]}</a>'
    stories+=f'<article id="work{i}"><aside><b>0{i}</b><small>{tag.replace(" / ","<br>")}</small></aside><section><h2>{title}</h2>'
    for line in parts:
        match=re.fullmatch(r'\[(.+)\]\((https://github.com/[^ ]+)\)',line)
        if match:
            stories+=f'<a class="source" href="{match[2]}">{match[1]} ↗</a>'
        else:
            stories+=f'<p>{inline(line)}</p>'
    stories+='</section></article>'
out+='</nav>'+stories+'</main><footer><a href="https://github.com/openshift/openshift-docs/pulls?q=is%3Apr+author%3Abscott-rh+is%3Amerged">All merged OpenShift contributions ↗</a><a href="#top">Back to top ↑</a></footer>'
Path('index.html').write_text(Path('template.html').read_text().replace('<!--work-->',out))
