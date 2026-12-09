#!/usr/bin/env python3
"""Build a searchable JSON catalogue from the original Python coursework archive."""
import os, json, re, shutil, hashlib
ROOT = "source/Python Course Reviews"
OUT = "data"
os.makedirs(OUT, exist_ok=True)
os.makedirs("projects", exist_ok=True)
def category(path, code):
    s = (path + "\n" + code).lower()
    rules = [
      ("Data Analysis & Visualization", ["pandas","numpy","matplotlib","seaborn","kaggle","read_csv","dataframe","plt."]),
      ("Databases & SQL", ["sqlite","mysql","database","cursor(","select ","insert into","create table","sql"]),
      ("Web & APIs", ["requests.","urllib","http.client","api","beautifulsoup","jsonplaceholder"]),
      ("Text Processing & Regex", ["re.compile","re.findall","regular expression","regex"]),
      ("Time & Utilities", ["datetime","strftime","time.sleep","timedelta","calendar"]),
      ("Games & Logic", ["guess","game","rock paper","tic tac toe","random.randint","score"]),
      ("Object-Oriented Programming", ["__init__","self.","class ","inheritance","super()"]),
    ]
    for label, terms in rules:
        if any(t in s for t in terms): return label
    return "Python Fundamentals"
def slug(s):
    s = re.sub(r"[^a-zA-Z0-9._-]+","-",s).strip("-")
    return s[:90] or hashlib.sha1(s.encode()).hexdigest()[:10]
projects=[]
for base, dirs, names in os.walk(ROOT):
    dirs[:] = [d for d in dirs if d not in (".idea","__pycache__",".git")]
    for name in sorted(names):
        if not name.lower().endswith(".py"): continue
        src = os.path.join(base,name)
        try:
            code = open(src,encoding="utf-8-sig").read()
        except UnicodeDecodeError:
            code = open(src,encoding="cp1256",errors="replace").read()
        rel = os.path.relpath(src,ROOT).replace("\\","/")
        cat = category(rel,code)
        dest = "projects/" + slug(rel.replace("/","--"))
        if not dest.endswith(".py"): dest += ".py"
        os.makedirs(os.path.dirname(dest),exist_ok=True)
        shutil.copyfile(src,dest)
        lesson = rel.split("/")[0]
        projects.append({"title":os.path.splitext(name)[0],"path":dest,"lesson":lesson,"category":cat,"code":code,"raw":"./"+dest})
projects.sort(key=lambda p:(p["category"],p["lesson"],p["title"].lower()))
with open(os.path.join(OUT,"projects.json"),"w",encoding="utf-8") as f:
    json.dump({"projects":projects},f,ensure_ascii=False,separators=(",",":"))
print("Catalogued",len(projects),"Python files across",len(set(p["category"] for p in projects)),"categories")
