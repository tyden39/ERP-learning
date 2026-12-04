import re, subprocess, sys, json
pdf, out = sys.argv[1], sys.argv[2]
def txt(p, x, w):
    return subprocess.run(["pdftotext","-layout","-f",str(p),"-l",str(p),"-x",str(x),"-y","0","-W",str(w),"-H","792",pdf,"-"],capture_output=True,text=True).stdout
full = subprocess.run(["pdftotext","-layout","-f","4","-l","35",pdf,"-"],capture_output=True,text=True).stdout
cats = {m.group(1): (re.sub(r"\s+"," ",m.group(2)).strip(), m.group(3)) for m in re.finditer(r"^\s*(\d+)\.0\s+([A-Z][^\d]{5,120}?)\s*\((\d{5})\)", full, re.M|re.S)}
noise = re.compile(r"Permission granted|ALL RIGHTS RESERVED|^\s*\d+\s*$|PROCESS CLASSIFICATION FRAMEWORK")
stream=[]
for p in range(4,36):
    for x,w in ((0,300),(300,312)):
        lines = txt(p,x,w).splitlines()
        for i,l in enumerate(lines):
            if noise.search(l) or re.match(r"^\s*\d+\.0\s", l): continue
            if x==300 and i<3 and (re.match(r"^\s*\S{1,3}\)\s*(\(\d{5}\))?\s*$", l) or any(re.match(r"^\s*\S{0,4}\s*\(?"+v[1]+r"\)\s*$", l) for v in cats.values())): continue  # spill of category title
            stream.append(l.replace("\t"," ").strip())
text=" ".join(s for s in stream if s)
text=re.sub(r"\(\s*(\d{5})\s*\)",r"(\1)",text)
text=re.sub(r"(\d)\.(\s)",r"\1\2",text)
items=[]
for m in re.finditer(r"(?<![\d.])(\d+(?:\.\d+){1,4})\s+(.*?)\s*\((\d{5})\)", text):
    code,name,pid=m.groups()
    name=re.sub(r"(?<=[a-z])- (?=[a-z])","-",re.sub(r"\s+"," ",name))
    items.append({"code":code,"pcf_id":pid,"name":name.strip(),"level":code.count(".")+1})
for c,(n,pid) in cats.items():
    items.append({"code":c+".0","pcf_id":pid,"name":n,"level":1})
def key(c): return [int(x) for x in c.replace(".0","",1).split(".")] if c.endswith(".0") and c.count(".")==1 else [int(x) for x in c.split(".")]
seen=set(); items=[i for i in items if not ((i["code"],i["pcf_id"]) in seen or seen.add((i["code"],i["pcf_id"])))]
items.sort(key=lambda i:key(i["code"]))
json.dump(items,open(out,"w"),ensure_ascii=False,indent=0)
print(len(items), "cats", len(cats))
