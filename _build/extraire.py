# À lancer une seule fois : sort de index.html le style, les textes traduits et le code partagé.
import json,re
R='/home/claude/quadria-studio/'
s=open(R+'index.html',encoding='utf-8').read()
i=s.index('const I18N_ROWS=')+16;rows,e=json.JSONDecoder().raw_decode(s[i:])
json.dump(rows,open(R+'_build/textes.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
a=s.index('<style>')+7;b=s.index('</style>');open(R+'_build/base.css','w',encoding='utf-8').write(s[a:b])
js=s[s.index('<script>',b)+8:s.rindex('</script>')]
c0=js.index('// Hero conversation');c1=js.index('// Loss calculator')
open(R+'_build/conv.js','w',encoding='utf-8').write(js[c0:c1])
open(R+'_build/avant.html','w',encoding='utf-8').write(s[:i-16]+s[i+e:])
