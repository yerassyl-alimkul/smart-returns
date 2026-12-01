import numpy as np, json
NEW=[15,25,35,45,60,75,90,105,115,125,135,145]
TOOLS=107+57+21   # Claude Team 6x$20, Store Leads Premium $63.75, domain/email; € at 0.893
def run(price_old=20.70,price_new=25.50,churn=0.05,var=3.0,newmult=1.0,cac=(75,50,35),pmult=1.0,team=3000,tools=TOOLS):
    cq=1-(1-churn)**3; old=new=0; cash=5000; R=[]
    for q in range(12):
        y=q//4; n=NEW[q]*newmult
        sup=0 if y==0 else (1 if y==1 else 2); capy=150+sup*350
        if y==0: old=old*(1-cq)+n
        else: old*=1-cq; new=new*(1-cq)+n
        act=old+new
        if act>capy: s=capy/act; old*=s; new*=s; act=capy
        free=min(4,act) if y==0 else 0
        po,pn=price_old*pmult,price_new*pmult
        pay_o=old-free
        rev=3*(pay_o*po+new*pn)
        fees=3*(pay_o*(0.015*po+0.25)+new*(0.015*pn+0.25))
        c=dict(var=act*var*3,fees=fees,host=81,legal=300,acq=n*cac[y],sup=sup*2400,tools=tools*3,team=team*3 if y>0 else 0)
        cost=sum(c.values()); prof=rev-cost; cash+=prof
        R.append(dict(q=q,new=n,act=act,pay=pay_o+new,rev=rev,cost=cost,prof=prof,cash=cash,**c))
    return R
def Y(R,k,i): return sum(x[k] for x in R[i*4:i*4+4])
R=run()
out={}
for i,yr in enumerate(['2027','2028','2029']):
    out[yr]=dict(rev=Y(R,'rev',i),cost=Y(R,'cost',i),prof=Y(R,'prof',i),new=Y(R,'new',i),act=R[i*4+3]['act'],cash=R[i*4+3]['cash'],avgpay=sum(x['pay'] for x in R[i*4:i*4+4])/4)
for yr,v in out.items(): print(yr,{k:round(x) for k,x in v.items()})
print('quarter profit',[round(x['prof']) for x in R])
print('cash',[round(x['cash']) for x in R]); print('min cash',round(min(x['cash'] for x in R)))
fq=next((i for i,x in enumerate(R) if x['prof']>0),None); print('first profitable q',fq)
two={k:sum(x[k] for x in R[:8]) for k in ['rev','cost','prof','var','fees','host','legal','acq','sup','tools','team']}
print('2y',{k:round(v) for k,v in two.items()})
# unit
mo=20.70-3-(0.015*20.70+0.25); mn=25.50-3-(0.015*25.50+0.25)
F28=3000+800+27+100+TOOLS; F29=3000+1600+27+100+TOOLS
print('m old',round(mo,2),'m new',round(mn,2),'F28',F28,'F29',F29)
for lab,F,m,cac in [('28 old',F28,mo,50),('28 new',F28,mn,50),('29 old',F29,mo,35),('29 new',F29,mn,35)]:
    d=m-0.05*cac; print(lab,round(d,2),round(F/d,1))
print('avg paying 2029',round(out['2029']['avgpay']))
# sensitivity on 2y profit
base=two['prof']
for nm,kw in [('price',('pmult',)),('newstores',('newmult',)),('var',('var',))]:
    pass
def p2(**kw): r=run(**kw); return sum(x['prof'] for x in r[:8])
print('price -20/+20',round(p2(pmult=.8)),round(p2(pmult=1.2)))
print('new -20/+20',round(p2(newmult=.8)),round(p2(newmult=1.2)))
print('churn 6/4',round(p2(churn=.06)),round(p2(churn=.04)))
print('var +20/-20',round(p2(var=3.6)),round(p2(var=2.4)))
# Monte Carlo P(profit 2029>0)
rng=np.random.default_rng(7); ok=0; N=20000; prof29=[]
for _ in range(N):
    r=run(pmult=rng.triangular(.7,1,1.15),newmult=rng.triangular(.5,1,1.3),churn=rng.triangular(.03,.05,.09),var=rng.triangular(2,3,4.5))
    p=sum(x['prof'] for x in r[8:12]); prof29.append(p); ok+=p>0
print('P(2029>0)',ok/N, 'p10',round(np.percentile(prof29,10)))
json.dump(dict(R=R,out=out,two=two),open('res.json','w'))
