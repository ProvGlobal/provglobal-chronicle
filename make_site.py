"""Usage: make_site.py website_index.html YYYY-MM-DD outdir  -> outdir/chronicle/{index,YYYY-MM-DD}.html"""
import re,sys,os
src,day,out=sys.argv[1:4]
s=open(src,encoding='utf-8').read()
home='<a href="/">ProvGlobal home</a>'; arch='<a href="/chronicle/archive.php">Archive</a>'
if arch not in s:
    assert s.count(home)==1; s=s.replace(home,home+arch)
m=re.search(r'<article class="ed" id="d-%s">.*?</article>'%day,s,re.S); assert m,'edition missing'
h=re.search(r'<h2[^>]*>(.*?)</h2>',m[0],re.S)[1]
one=re.sub(r'(<nav id="nav"[^>]*>).*?</nav>',lambda k:k[1]+home+'<a href="/chronicle/">Latest edition</a>'+arch+'</nav>',s,flags=re.S)
one=re.sub(r'(<main class="w">).*?(</main>)',lambda k:k[1]+'\n'+m[0]+'\n'+k[2],one,flags=re.S)
one=re.sub(r'<title>.*?</title>',lambda k:'<title>%s | The ProvGlobal AI Chronicle</title>'%h,one,count=1,flags=re.S)
d=os.path.join(out,'chronicle'); os.makedirs(d,exist_ok=True)
open(os.path.join(d,'index.html'),'w',encoding='utf-8').write(s)
open(os.path.join(d,day+'.html'),'w',encoding='utf-8').write(one)
