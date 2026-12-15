import json,re,collections,sys
en=json.load(open(sys.argv[1],encoding='utf-8'))
flat={}
def walk(o,p):
    for k,v in o.items():
        q=f"{p}.{k}" if p else k
        if isinstance(v,dict): walk(v,q)
        else: flat[q]=v
walk(en,'')
print('keys',len(flat), 'nonstr',sum(1 for v in flat.values() if not isinstance(v,str)))
print('chars',sum(len(v) for v in flat.values()))
top=collections.Counter(k.split('.')[0] for k in flat)
print('top-level',len(top)); print(top.most_common(15))
pat=collections.Counter()
for v in flat.values():
    for m in re.findall(r'\{\{[^}]*\}\}|%[sd]|<[^>]+>|\$t\([^)]*\)|\{[a-zA-Z_]+\}|\n|&[a-z]+;',v): pat[re.sub(r'\{\{.*\}\}','{{x}}',m) if m.startswith('{{') else m]+=1
print(pat.most_common(30))
print('plural',sum(1 for k in flat if re.search(r'_(one|other|zero|few|many)$',k)))
print('dup values',len(flat)-len(set(flat.values())))
lens=sorted(len(v) for v in flat.values()); print('median',lens[len(lens)//2],'max',lens[-1])
