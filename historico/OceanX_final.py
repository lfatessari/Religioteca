import re,json
exec(open('build.py').read())
SC='https://www.seriouswatches.com/cdn/shop/'
for k,(n,i,e) in {'SMS600-01':('Sharkmaster 600',SC+'products/SMS600-01.png?v=1620390465','Caixa de 44 mm em aço com PVD ouro rosé, movimento automático NH35, resistência à água de 600 m.'),
 'SMS600-31':('Sharkmaster 600',SC+'products/SMS600-31.png?v=1656589673','Caixa de 44 mm em aço, movimento automático NH35, resistência à água de 600 m.'),
 'SMS600-11':('Sharkmaster 600',SC+'products/SMS600-11.png?v=1620390413','Caixa de 44 mm em aço, movimento automático NH35, resistência à água de 600 m.'),
 'SRS332':('Speed Racer III Chronograph','https://media.watchia.com/catalog/product/cache/4c7956d99fb9002e2009e651899a50c2/s/r/srs332_1.jpg','Cronógrafo de 41 mm em aço, vidro de safira, movimento de quartzo, resistência à água de 200 m.'),
 'SRS361':('Speed Racer III Chronograph','https://media.watchia.com/catalog/product/cache/4c7956d99fb9002e2009e651899a50c2/s/r/srs361_1.jpg','Cronógrafo de 41 mm em aço, mostrador verde, vidro de safira, movimento de quartzo, resistência à água de 200 m.')}.items():
    M[k]=[n,'',i,True]; E_[k]=e
M['SMS600-21'][2]=SC+'products/OX173SMS600-211.png?v=1656946995'; E_['SMS600-21']='Caixa de 44 mm em aço, movimento automático NH35, resistência à água de 600 m.'
M['SMS600-12'][2]=SC+'products/SMS600-12.png?v=1620390299'
M['NVS342'][2]=SC+'files/OX211NVS3423.jpg?v=1699518863'; E_['NVS342']='Caixa de 39 mm em aço, movimento automático NH35, resistência à água de 300 m.'
# edição limitada pelo título da loja (sem nº de peças publicado)
LE_TIT={'SMB551','SMB552','SMB555','SMB556','SMTi1002','SMTi1003','SMTi1004','SMTi1006','SMS1041M9','SMS1042M9','SMTi1022'}
linhas=[]
for k,v in M.items():
    nome,url,img,_=v
    e=E_.get(k,'')
    m=re.search(r'Edição limitada de (\d+) peças',e)
    if m: nome+=f' – edição limitada de {m.group(1)} peças'
    elif k in LE_TIT or 'Edição limitada.' in e: nome+=' – edição limitada'
    if not img:
        img=url
        e=(e+' ' if e else '')+'Foto não disponível na leitura automática: link da página do produto.'
    assert img, k
    assert '|' not in nome+img+e
    linhas.append(f'{nome}|{k}|{img}|{e}')
open('dados_OceanX.txt','w').write('\n'.join(linhas)+'\n')
print(len(linhas), sum(1 for l in linhas if 'link da página' in l))
