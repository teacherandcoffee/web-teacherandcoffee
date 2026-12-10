import re,subprocess,hashlib,os,sys
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36'
urls={'f1':'https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&display=swap',
'f2':'https://fonts.googleapis.com/css2?family=Mountains+of+Christmas:wght@700&family=Andika:wght@400;700&family=Gochi+Hand&display=swap',
'f3':'https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&family=Sora:wght@500;600;700&family=Fredoka:wght@500;600;700&family=Baloo+2:wght@700;800&display=swap',
'f4':'https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;700;800&display=swap'}
out='/tmp/w/final/fonts'; os.makedirs(out,exist_ok=True)
for k,u in urls.items():
    css=subprocess.run(['curl','-s','--max-time','60','-A',UA,u],capture_output=True,text=True).stdout
    # keep only latin and latin-ext blocks
    blocks=re.findall(r'/\* ([a-z-]+) \*/\s*(@font-face\s*\{.*?\})',css,flags=re.S)
    keep=[b for sub,b in blocks if sub in ('latin','latin-ext')] or re.findall(r'@font-face\s*\{.*?\}',css,flags=re.S)
    res=[]
    for b in keep:
        for fu in re.findall(r'url\((https://fonts\.gstatic\.com/[^)]+)\)',b):
            name=hashlib.md5(fu.encode()).hexdigest()[:12]+'.woff2'
            p=os.path.join(out,name)
            if not os.path.exists(p): subprocess.run(['curl','-s','--max-time','60','-o',p,fu],check=True)
            b=b.replace(fu,name)
        res.append(b)
    open(os.path.join(out,k+'.css'),'w').write('\n'.join(res)+'\n')
    print(k,len(blocks),len(res))
