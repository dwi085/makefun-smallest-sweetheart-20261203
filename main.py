import sys,json,re
W=re.compile(r'[^\W_]+').findall
N=lambda s:[x for x in W(s)if x!='I'and x[0].isupper()]
d=json.load(sys.stdin)
n,m,h,g=d['name'],d['mood'],d['history'],d['message']
w={x.lower() for x in W(g)if len(x)>2}
u=[x[6:]for x in h if x[:6]=='user: ']
c=[x[11:]for x in h if x[:11]=='companion: ']
r=[]
for l in u:
 if any(len(x)>2 and x.lower()in w for x in W(l)):
  for x in N(l):
   if x not in r:r.append(x)
L='happy sad tired anxious angry excited lonely bored'.split()
S='yay wonderful delighted celebrate glad sunshine sorry hug comfort gentle tissues heart rest nap cozy recharge cheer pillow breathe steady safe calm slowly grounded vent unfair fuming rant frustrating steam thrilling buzzing woohoo eager ecstatic hype company together friend beside alone visit game puzzle adventure explore riddle quest'.split()
k=S[L.index(m)*6+(len(g)+len(r))%6]
s=f"{n}, {k}!"
s+=f" I remember {' '.join(r)}." if r else " I'm here with you."
if c and[x.lower()for x in W(s)]==[x.lower()for x in W(c[-1])]:s=s[:-1]+' again.'
print(json.dumps({'reply':s,'remember':['met '+x for x in N(g)]}))
