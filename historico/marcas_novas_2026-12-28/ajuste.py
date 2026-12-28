import zipfile,re
ENT,SAI='Relogios_atualizada_1534.xlsx','final.xlsx'
z=zipfile.ZipFile(ENT); N='xl/worksheets/sheet1.xml'; sh=z.read(N).decode('utf-8')
a='<c r="A75" s="26"'; assert sh.count(a)==1; sh=sh.replace(a,'<c r="A75" s="17"')
m=re.search(r'<c r="M75"[^>]*><is><t[^>]*>.*?</t></is></c>',sh,re.S); tx=m.group(0)
ex=' A loja conta 18 produtos na coleção "best sellers" e mostra 13; Horizon e Halo devem ser dois dos retirados, e os outros três não foram identificados.'
ex=ex.encode('ascii','xmlcharrefreplace').decode()
sh=sh[:m.start()]+tx.replace('</t></is></c>',ex+'</t></is></c>')+sh[m.end():]
o=zipfile.ZipFile(SAI,'w',zipfile.ZIP_DEFLATED)
for i in z.infolist(): o.writestr(i, sh.encode('utf-8') if i.filename==N else z.read(i.filename))
o.close()
