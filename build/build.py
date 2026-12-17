import json, re, os, sys
H=os.path.dirname(os.path.abspath(__file__))+'/'; R=os.path.dirname(H.rstrip('/'))+'/'; SRC=H+'src/'; OUT=R
os.makedirs(OUT+'media',exist_ok=True)
ID=json.load(open(H+'ids.json'))
IP='https://i-p.rmcdn.net/63a34cc66fce361073948d15/5151151/image-'; VP='https://v-p.rmcdn1.net/63a34cc66fce361073948d15/67520c186a978a99b8ee1ad5/'
STILL = {  # name: (uuid.ext, crop or '')
'hp1':('5edf2e17-67f6-4131-9563-b08d66319469.png','cX=0&cY=141&cW=1920&cH=799'),'hp2':('cab261a1-91b3-4f92-90a5-a90d30462cd7.png','cX=268&cY=0&cW=1384&cH=1080'),
'hp3':('c1d575c9-384d-49d2-87ff-7bf856201d94.png','cX=92&cY=0&cW=1737&cH=1080'),'hp4':('219bfe9d-419f-4d8f-afec-5e3172190fec.png','cX=242&cY=30&cW=1437&cH=1020'),
'hp5':('51aa8eaf-f22c-4e1b-be5e-ff05e7d348e5.png','cX=265&cY=0&cW=1389&cH=1080'),'hp6':('6b9d93ca-4092-4643-ba30-aaed250fb46f.png','cX=0&cY=124&cW=1920&cH=832'),
'hp7':('0df4204c-c4e3-49ae-826d-3c4273720c53.png','cX=0&cY=368&cW=1920&cH=343'),'hp8':('1ceccd20-b116-48b4-b0a2-c4400dbd9a3a.png',''),
'hp9':('7869a7a6-ff81-4932-bb46-45b548e45a6e.png','cX=207&cY=0&cW=1506&cH=1080'),'hp10':('26eea2e4-c702-4d29-9494-4f977189fadb.png','cX=240&cY=9&cW=1440&cH=1061'),
'hp11':('1d905520-db57-4690-9fed-62c36bde049b.png','cX=189&cY=0&cW=1541&cH=1080'),'hp12':('444ca0f7-cdf1-4409-b4f6-f4b8180ae830.png','cX=168&cY=0&cW=1584&cH=1080'),
'hp13':('aa677d09-326d-4692-91c1-c59109f6c51a.png','cX=240&cY=104&cW=1440&cH=872'),
'om1':('ef7e11bd-4539-49f8-a2f9-e68e95240184.png','cX=0&cY=9&cW=1920&cH=1062'),'om2':('389000a0-ee96-4454-a485-fdda5b44cebc.png','cX=33&cY=0&cW=1854&cH=1080'),
'om3':('b67a0a2e-1849-46c8-b3a6-a746f66ff48b.png','cX=45&cY=0&cW=1830&cH=1079'),'om4':('1e44111b-aef4-4fc6-8b3d-0bff2aa2d210.png','cX=88&cY=0&cW=1744&cH=1080'),
'al1':('b58291fe-be4b-40be-9ba3-ca294eb1e994.jpg','cX=0&cY=86&cW=1024&cH=596'),'al2':('78d47871-e2fa-4ef6-95fd-60fdda688731.jpg','cX=0&cY=91&cW=1024&cH=587'),
'al3':('ad911473-8909-43d0-8834-3d5f4ce1ead5.jpg','cX=0&cY=120&cW=1024&cH=530'),'al4':('9a9ce828-840c-4655-8aec-95ce2e4df0f0.jpg','cX=0&cY=129&cW=1024&cH=511'),
'ex_t':('6f7a0696-f14c-4cc5-9be1-76603a7c7223.png','cX=6&cY=0&cW=488&cH=300'),'ex1':('c92e1b91-e115-4c1c-8449-269289ec2258.png','cX=32&cY=0&cW=860&cH=270'),
'ex2':('0033ca73-47e8-43c5-bcf6-71c63646e91a.png',''),'ex3':('d58de4ec-a19f-4ab5-ac22-dca827e09de0.jpg','cX=317&cY=0&cW=867&cH=1014'),
'ex4':('cdbdd16d-498e-4172-bde5-2d7a1ab794e7.png',''),'ex5':('e61cff56-bca7-4da1-ac1d-aaf244609dce.jpg','cX=90&cY=0&cW=1319&cH=1000'),
'nk1':('2b4da3af-cfdc-4256-9346-4373cb403d10.jpg','cX=0&cY=39&cW=2999&cH=1609'),'nk2':('f0d20523-aa6a-4bb4-ba89-a8f90b65aec8.png','cX=300&cY=197&cW=1800&cH=956'),
'nk3':('e67e7994-831e-4bc5-8b7b-0d084116f9e9.jpg',''),'nk4':('f658e6c5-6c05-4bca-8a2a-34728f17166f.jpg',''),
'nk5':('f7933f63-7394-4568-bf42-cab4cde3db2b.jpg','cX=21&cY=0&cW=1458&cH=2000'),'nk6':('029ad494-e36b-4e50-9779-7793e329d324.png','cX=0&cY=135&cW=1080&cH=810'),
'vz1':('f91f979f-f537-4459-9c04-99771a5c8743.jpg',''),'vz2':('c6879fc1-d7a1-46d4-bea3-884e51ac8fbb.jpg',''),
'vz3':('7030d92d-b87a-4ce2-bd5b-158b3be75ffa.jpg','cX=0&cY=79&cW=1800&cH=1042'),'vz4':('d15414e5-a78d-4d79-917a-18a4cad49382.jpg','')}
VID={'al_v1':'6752222adb453440052f9c4f/YY99ulE4wS_96hnptEeQ1/','al_v2':'6752223c89915120827aa5c1/MSIBGTdg_4MOx9Zar1l5s/','ex_v1':'67522c8e5fb143bfc1769467/JEqQkMhL1MNuAqrBfNr-r/','ex_v2':'67522ccbaf250310211ebdce/9P93t81SilV84CfDMV2gR/',
 'ex_v3':'67522cde5af101c49285128c/DeSN2sx8uxJLeQKOVmiFj/','ex_v4':'67522cbf1659289c557e29e6/XkkPyvFqIIpJnHnKLahVO/','nk_v1':'67522fd5a99b8fcda5201565/SfR0rr9I0930OBPwClwnP/','go_v':'67523289c33870cb68c40144/iqIa5toR6qFUlKAeSrjmO/','vz_v':'67a00547b90c617ca5852c00/qtDhL0bKNHUhsPHZU_POI/'}
YT={'hp_v1':'p2TbHWy8Mic','hp_v2':'qFFGTYVlMNs','hp_v3':'m7wKimEJ-jk','om_v':'DfdeE5mR61k'}
A={}; F={}
for n,(f,crop) in STILL.items():
    w=1600
    m=re.search(r'cW=(\d+)',crop)
    if m: w=min(1600,int(m.group(1)))
    q=('?w=%d&e=webp'%w if not (n in('ex2','ex4')) else '?e=webp')+('&'+crop if crop else '')
    A[ID[n]]=IP+f+q
for n,d in VID.items():
    if n in ID: A[ID[n]]=VP+d+'poster.jpg'
for n,y in YT.items(): A[ID[n]]='https://i.ytimg.com/vi/%s/maxresdefault.jpg'%y; F[ID[n]]={'yt':y}
A[ID['nk_vm']]='https://i.vimeocdn.com/video/1723130452-9c069589483f86494140e6bba0c4f300d04916be60985898b74ed45caab408f2-d_1280?region=us'; F[ID['nk_vm']]={'vimeo':'863813398'}
h=lambda n: {'hls':VP+VID[n]+'playlist.m3u8'}
F[ID['al_v1']]=[h('al_v1'),h('al_v2')]
for n in ('ex_v1','ex_v2','ex_v3','ex_v4','nk_v1','go_v'): F[ID[n]]=h(n)
F[ID['vz4']]=h('vz_v')
# local media
# files that live in media/ beside dsf.js: blob id -> path. Add new canvas uploads here.
for i,p in json.load(open(H+'local_assets.json')).items():
    assert re.fullmatch(r'media/[A-Za-z0-9._-]+',p) and os.path.exists(R+p),('local asset missing',i,p); A[i]=p
def scope(css):
    out=[]; i=0; n=len(css)
    def rules(i, end_at_brace):
        res=''
        while i<n:
            j=i
            while j<n and css[j] not in '{}': j+=1
            if j>=n: break
            if css[j]=='}':
                return res, j+1
            pre=css[i:j].strip()
            if pre.startswith('@media') or pre.startswith('@supports'):
                inner,k=rules(j+1,True); res+=pre+'{'+inner+'}'; i=k
            else:
                k=css.index('}',j); body=css[j+1:k]
                sel=','.join(('#dsf' if s.strip()=='body' else '#dsf '+s.strip()) for s in pre.split(','))
                res+=sel+'{'+body+'}'; i=k+1
        return res, i
    return rules(0,False)[0]
PAGE={'Main':'main','Work':'work','Bio':'bio','Case-HP':'hp','Case':'omen','Case-Allstate':'allstate','Case-Expedia':'expedia','Case-Nike':'nike','Case-Verizon':'verizon','Case-Google':'google'}
# ---- checks: a page that fails any of these is not built, and nothing may be pushed ----
JS_BAD=r'fetch\s*\(|XMLHttpRequest|WebSocket|EventSource|sendBeacon|\beval\s*\(|\bFunction\s*\(|\bimport\s*\(|document\s*\.\s*cookie|localStorage|sessionStorage|indexedDB|document\s*\.\s*write|postMessage|window\s*\.\s*open|\blocation\b|innerHTML|outerHTML|insertAdjacentHTML|srcdoc|https?:|//[a-z0-9.-]+\.[a-z]{2,}/|atob\s*\(|fromCharCode'
TAGS={'a','br','canvas','div','h1','h2','h3','h4','header','footer','helmet','img','link','main','nav','p','path','sc-for','section','span','style','svg','video','ul','ol','li','em','strong','b','i','small','figure','figcaption','circle','rect','line','g','polyline','polygon','button','article','aside','time','sup','sub','hr'}
problems=[]; notes=[]; parts=[]; used=set(); links=set()
known=set(PAGE)
for n in sorted(os.listdir(SRC)):
    if n.endswith('.dc.html') and n[:-8] not in known: notes.append('artboard %s is in the canvas but has no page on the site; it was left out'%n)
for f,key in PAGE.items():
    if not os.path.exists(SRC+f+'.dc.html'): problems.append('%s: file missing from build/src'%f); continue
    s=open(SRC+f+'.dc.html').read()
    try:
        x=s[s.index('<x-dc>')+6:s.index('</x-dc>')]
        hm=re.search(r'<helmet>(.*?)</helmet>',x,re.S); css=''.join(re.findall(r'<style>(.*?)</style>',hm.group(1),re.S)); x=x.replace(hm.group(0),'').strip()
        js=re.search(r'<script type="text/x-dc"[^>]*>(.*?)</script>',s,re.S).group(1).strip()
    except Exception as e: problems.append('%s: not a readable Design Component (%s)'%(f,type(e).__name__)); continue
    for m in sorted(set(re.findall(JS_BAD,js,re.I))): problems.append('%s: script uses %r, which the automatic sync does not allow'%(f,m.strip()[:30]))
    for t in sorted(set(t.lower() for t in re.findall(r'<([a-zA-Z][\w-]*)',x))-TAGS): problems.append('%s: markup has a <%s> element, which the automatic sync does not allow'%(f,t))
    if re.search(r'javascript:|data:text/html|\ssrcdoc=',x,re.I): problems.append('%s: markup has a script-style URL'%f)
    for u in re.findall(r'\s(?:src|poster|srcset|action|data|formaction|xlink:href)="([^"]*)"',x):
        if not (re.fullmatch(r'/_blob/[0-9a-f]{32}',u) or re.fullmatch(r'\{\{\s*[\w.]+\s*\}\}',u)): problems.append('%s: media address %r is not a canvas upload'%(f,u[:60]))
    for u in re.findall(r'url\(\s*["\']?([^"\')]+)',css)+re.findall(r'@import\s+["\']([^"\']+)',css):
        if not u.startswith('data:image/') : problems.append('%s: stylesheet loads %r'%(f,u[:60]))
    x=re.sub(r'\son([A-Z][A-Za-z]*)="\{\{\s*([\w.]+)\s*\}\}"', lambda m:' data-ev-%s="%s"'%(m.group(1).lower(),m.group(2)), x)
    if re.search(r'\son[a-zA-Z]+\s*=',x): problems.append('%s: markup has an inline event handler'%f)
    x=re.sub(r'\sref="\{\{\s*([\w.]+)\s*\}\}"', r' data-ref="\1"', x)
    for m in re.findall(r'href="([\w-]+)\.dc\.html"',x):
        if m not in PAGE: problems.append('%s: links to artboard %s, which has no page on the site'%(f,m))
    x=re.sub(r'href="((?:Main|Work|Bio|Case[\w-]*))\.dc\.html"', lambda m:'href="#" data-go="%s"'%PAGE.get(m.group(1),'main'), x)
    x=re.sub(r'\s(hint-placeholder-count|data-picture-slot)(="[^"]*")?','',x)
    if key=='bio': x=re.sub(r'<(video|img) data-ref=', r'<\1 crossorigin="anonymous" data-ref=', x)
    for h in re.findall(r'href="([^"]*)"',x):
        if re.match(r'https?://',h): links.add(h)
        elif not (h=='#' or h.startswith('mailto:') or h.startswith('tel:') or re.fullmatch(r'\{\{\s*[\w.]+\s*\}\}',h)): problems.append('%s: link address %r is not understood'%(f,h[:60]))
    for i in set(re.findall(r'/_blob/([0-9a-f]{32})',x+js)):
        if i in A: used.add(i)
        else: problems.append('%s: UNKNOWN_UPLOAD %s (a picture or clip added in the canvas that the site has no file for yet)'%(f,i))
    parts.append('PAGES[%s]={css:%s,html:%s,make:function(DCLogic){\n%s\nreturn Component;}};'%(json.dumps(key),json.dumps(scope(css)),json.dumps(x),js))
prev=set(json.load(open(H+'links.json'))) if os.path.exists(H+'links.json') else set()
new_links=sorted(links-prev)
if problems:
    print(json.dumps({'ok':False,'problems':problems,'notes':notes},indent=1)); sys.exit(2)
A={k:v for k,v in A.items() if k in used}; F={k:v for k,v in F.items() if k in used}
rt=open(H+'runtime.js').read().replace('__ASSET__',json.dumps(A,separators=(',',':'))).replace('__FILM__',json.dumps(F,separators=(',',':'))).replace('__PAGES__','\n'.join(parts))
open(OUT+'dsf.js','w').write(rt); json.dump(sorted(links),open(H+'links.json','w'),indent=1)
print(json.dumps({'ok':True,'bytes':len(rt),'pages':len(parts),'new_outbound_links':new_links,'notes':notes},indent=1))
