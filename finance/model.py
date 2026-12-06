import math
def run(mult=1.0,cac_up=0.0,viral=False,cap=1500):
    a6,a7,a8,between=30,39,33,2
    cac0,org1,og,join,churn,rep=50,15,0.10,0.25,0.08,0.05
    gst,sc,pack,post,fp,ff,fixed,startup=0.10,0.15,1.5,4.5,0.0175,0.30,450,10000
    att,exa,exr,exo,exc,ru,rp,rc=0.45,22,0.04,28,0.35,0.10,29,6
    vm,vs,vd=8,3000,0.4
    cac=cac0*(1+cac_up)**math.log2(mult) if mult>0 else cac0
    C=T=Z=0;cash=-startup;low=0;y=[0,0];rev=[0,0];peak=0;over=0;first=None;payback=None;months=[]
    for m in range(1,25):
        ad=(1000 if m<=3 else 2500 if m<=12 else 5000)*mult
        w=vs*vd**(m-vm) if viral and m>=vm else 0
        new=ad/cac+org1*(1+og)**(m-1)+w
        N=T*rep;M=C/between;Y=Z*exr
        C=C*(1-churn)+new*join;T=T+new*(1-join);Z=Z+new
        X=(new+N+M)*att;AA=new*ru
        AB=new*a6+N*a7+M*a8;AC=X*exa+Y*exo+AA*rp
        D=new+N+M+Y;O=AB+AC;E=O/(1+gst)
        Q=AB/(1+gst)*sc+(X*exa+Y*exo)/(1+gst)*exc+AA*rc
        F=E-Q-D*(pack+post)-(O*fp+D*ff)
        I=F-ad-fixed;cash+=I;low=min(low,cash)
        y[m>12]+=I;rev[m>12]+=E;peak=max(peak,D);over+=D>cap
        if first is None and I>0:first=m
        if payback is None and cash>=0:payback=m
        months.append((m,round(D),round(E),round(F),round(I)))
    return dict(y1=round(y[0]),y2=round(y[1]),rev1=round(rev[0]),rev2=round(rev[1]),need=round(-low),first=first,payback=payback,peak=round(peak),over=over,cash24=round(cash),cac=round(cac,1),months=months)
if __name__=="__main__":
    b=run();print({k:v for k,v in b.items() if k!='months'})
    v=run(viral=True);print(v['months'][6:12])
    bm=b['months'][6:12];print(bm)

def run2(mult=1.0,cac_up=0.2,viral=False,cap=600,us=False,us_launch=13,us_ad=5000,us_cac=90,us_org=10,us_price=1.15,us_post=13,us_fee=0.035,us_fixed=150):
    a6,a7,a8,between=30,39,33,2
    cac0,org1,og,join,churn,rep=50,15,0.10,0.25,0.08,0.05
    gst,sc,pack,post,fp,ff,fixed,startup=0.10,0.15,1.5,4.5,0.0175,0.30,450,10000
    att,exa,exr,exo,exc,ru,rp,rc=0.45,22,0.04,28,0.35,0.10,29,6
    vm,vs,vd=8,3000,0.4
    cac=cac0*(1+cac_up)**math.log2(mult)
    C=T=Z=0;uC=uT=uZ=0;cash=-startup;low=0;y=[0,0];usy=[0,0];usrev=[0,0];peak=0;over=0;payback=None
    for m in range(1,25):
        ad=(1000 if m<=3 else 2500 if m<=12 else 5000)*mult
        w=vs*vd**(m-vm) if viral and m>=vm else 0
        new=ad/cac+org1*(1+og)**(m-1)+w
        N=T*rep;M=C/between;Y=Z*exr
        C=C*(1-churn)+new*join;T=T+new*(1-join);Z=Z+new
        X=(new+N+M)*att;AA=new*ru
        AB=new*a6+N*a7+M*a8;AC=X*exa+Y*exo+AA*rp
        D=new+N+M+Y;O=AB+AC;E=O/(1+gst)
        Q=AB/(1+gst)*sc+(X*exa+Y*exo)/(1+gst)*exc+AA*rc
        F=E-Q-D*(pack+post)-(O*fp+D*ff)
        on=us and m>=us_launch
        uad=us_ad if on else 0
        unew=(uad/us_cac+us_org*(1+og)**(m-us_launch)) if on else 0
        uN=uT*rep;uM=uC/between;uY=uZ*exr
        uC=uC*(1-churn)+unew*join;uT=uT+unew*(1-join);uZ=uZ+unew
        uD=unew+uN+uM+uY
        uAK=(unew*a6+uN*a7+uM*a8)*us_price
        ext=(unew+uN+uM)*att*exa+uY*exo
        uAL=(ext+unew*ru*rp)*us_price
        uAM=uAK+uAL-uAK*sc-ext*us_price*exc-unew*ru*rc-uD*us_post-(uAK+uAL)*us_fee-uD*ff
        uAN=uAM-uad-(us_fixed if on else 0)
        I=F-ad-fixed+uAN;cash+=I;low=min(low,cash)
        y[m>12]+=I;usy[m>12]+=uAN;usrev[m>12]+=uAK+uAL
        tot=D+uD;peak=max(peak,tot);over+=tot>cap
        if payback is None and cash>=0:payback=m
    return dict(y1=round(y[0]),y2=round(y[1]),us_y2=round(usy[1]),us_rev2=round(usrev[1]),need=round(-low),payback=payback,peak=round(peak),over=over,cash24=round(cash))
