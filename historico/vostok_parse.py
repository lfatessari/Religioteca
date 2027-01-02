import re,json
from paginas import paginas
p=paginas()
T=str.maketrans('АБВГДЕРТСОКМНХабвгдертсокмнх','ABVGDERTCOKMHXabvgdertcokmhx')
items=[]  # code(raw), name, img, url, src
for u,x in p.items():
    n0=len(items)
    if 'buyvostok.com' in u:
        im={}
        for i,l in re.findall(r'\[!\[[^\]]*\]\((\S+?)\)\]\((\S+?)\)',x): im.setdefault(l,i)
        for n,l in re.findall(r'### \[([^\]]+)\]\((\S+?)\)',x):
            items.append((n.strip(),im.get(l,''),l,u))
    elif 'online.vostokinc' in u:
        im={l:(i or j) for i,j,l in re.findall(r'\[!\[[^\]]*\]\((?:<([^>]+)>|(\S+?))(?: "[^"]*")?\)\]\((\S+?)\)',x)}
        for n,l in re.findall(r'\n\[((?:Часы|Амфибия|Восток|Командир)[^\]]*)\]\((\S+?)\)',x):
            items.append((n.strip(),im.get(l,''),l,u))
    elif 'vostok-amfibia.ru' in u:
        for i,n,l in re.findall(r'\[!\[[^\]]*\]\((\S+?)\) ([^\]]+)\]\((\S+/product/\S+?)\)',x): items.append((n,i,l,u))
        for n,l in re.findall(r'\[нет фото ([^\]]+)\]\((\S+/product/\S+?)\)',x): items.append((n,'',l,u))
    elif 'meranom' in u:
        for n,l in re.findall(r'\n\[([^\]!]*\d{2,}[^\]]*)\]\((\S+?\.html)\)',x): items.append((n.strip(),'',l,u))
    elif 'watches24' in u:
        for n,l in re.findall(r'\n\[([^\]!\n]*\d{5,6}\w*[^\]\n]*)\]\((\S+?)\)',x): items.append((n.strip(),'',l,u))
    print(len(items)-n0,len(x),u)
json.dump(items,open('items.json','w'),ensure_ascii=False)
