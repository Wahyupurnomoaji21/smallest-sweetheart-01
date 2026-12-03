import json,os,re
M={"happy":"yay","sad":"sorry","tired":"rest","anxious":"breathe","angry":"vent","excited":"thrilling","lonely":"company","bored":"game"}
F=re.compile(r"\w+").findall
def N(t):return[w for w in F(t)if w[0].isupper()and w!="I"]
def L(t):return{w.lower()for w in F(t)if len(w)>2}
def S(d):
 m=d["message"];w=L(m);r=[]
 for h in d["history"]:
  if h[0]=="u"and w&L(h[6:]):
   for n in N(h[6:]):
    if n not in r:r.append(n)
 l=""
 for h in d["history"][::-1]:
  if h[0]=="c":l=h[11:];break
 p=d["name"]+", "+M[d["mood"]]+(" "+" ".join(r)if r else"")+" again."
 if[w.lower()for w in F(p)]==[w.lower()for w in F(l)]:p+=" again."
 n=list(dict.fromkeys(N(m)))
 return{"reply":p,"remember":[" ".join(n)]if n else[]}
i=os.getenv("MAKEFUN_INPUT_DIR","/input")
o=os.getenv("MAKEFUN_OUTPUT_DIR","/output")
os.makedirs(o,exist_ok=True)
for f in os.listdir(i):
 d=json.load(open(i+"/"+f,"rb"))
 open(o+"/"+f[:-3]+".out","w").write(json.dumps(S(d))+"\n")
