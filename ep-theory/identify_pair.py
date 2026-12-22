"""从调谐扫描反演双模参数。仅依赖 Python 标准库。

直接运行演示。实测输入 python identify_pair.py myfit.csv
CSV 首行 q,f1,rho1,f2,rho2。两支复极点 = f - i*rho，幅度衰减取正。
q 是额外半失谐。全部列使用同一种频率单位，或全部归一化。
"""
from math import sqrt,isfinite
from cmath import sqrt as csqrt
import csv,sys


def mean(xs):
    return sum(xs)/len(xs)


def poles(q,d0,beta,alpha,K,fcenter=100):
    v=csqrt((q+d0+1j*beta)**2+K)
    return (fcenter-1j*alpha+v,fcenter-1j*alpha-v)


def identify(rows):
    if len(set(q for q,z1,z2 in rows))<3:raise ValueError('至少需要三个不同的半失谐量')
    if not all(isfinite(v) for q,z1,z2 in rows for v in [q,z1.real,z1.imag,z2.real,z2.imag]):
        raise ValueError('检查非有限值')
    qs=[q for q,z1,z2 in rows]
    d=[((z1-z2)/2)**2 for q,z1,z2 in rows]
    y=[v-q*q for v,q in zip(d,qs)]
    t=[(z1+z2)/2 for q,z1,z2 in rows]
    m=mean(qs)
    var=sum((q-m)**2 for q in qs)
    a=mean(y)
    u=sum((q-m)*(v-a) for q,v in zip(qs,y))/(2*var)
    k=a-2*m*u-u*u
    alpha=-mean(t).imag
    errors=[v-(q+u)**2-k for v,q in zip(d,qs)]
    residual=sqrt(mean([abs(z)**2 for z in errors]))
    return dict(d0=u.real,beta=u.imag,alpha=alpha,G=u.imag-alpha,Gamma=u.imag+alpha,
                K=k,residual_D=residual,alpha_span=max(z.imag for z in t)-min(z.imag for z in t),min_decay=min(-max(z1.imag,z2.imag) for _,z1,z2 in rows))


def demo():
    k=1.08*(1.08+.02j)
    d0,beta,alpha=.04,1.,.4
    qs=[-.10,-.05,0,.05,.10]
    rows=[]
    for j,q in enumerate(qs):
        z1,z2=poles(q,d0,beta,alpha,k)
        if j%2:z1,z2=z2,z1
        rows.append((q,z1,z2))
        d=((z1-z2)/2)**2
        print(f'q {q:+.3f}  D {d.real:.7f} {d.imag:+.7f}i  最小衰减 {-max(z1.imag,z2.imag):.7f}')
        assert min(-z1.imag,-z2.imag)>0
    vals=identify(rows)
    for j,v in dict(d0=d0,beta=beta,alpha=alpha,G=.6,Gamma=1.4,K=k,residual_D=0).items():assert abs(vals[j]-v)<1e-11
    print('重建',vals)
    trials=0
    for g in [.15,.65,1.2]:
        for b in [.05,.2,.4]:
            for t in [-.02,0,.1]:
                for ph in [-.04,0,.035]:
                    prod=1.44+1j*ph
                    obs=[(q,*poles(q,t,g,b,prod,9+q*.3)) for q in qs]
                    x=identify(obs)
                    assert max(abs(x['d0']-t),abs(x['K']-prod),abs(x['beta']-g),abs(x['alpha']-b))<1e-10
                    trials+=1
    print('回代通过',trials,'组，其中包括不稳定区的数学根')
    def varying(m1,m2):
        obs=[(q,*poles(q,d0,beta,alpha,k+m1*q+m2*q*q)) for q in qs]
        return identify(obs)
    z=varying(.06+.04j,0)
    assert abs(z['d0']-.07)<1e-11 and abs(z['beta']-1.02)<1e-11 and z['residual_D']<1e-11
    print('耦合乘积随 q 线性变化，残差很小但结果有偏',z)
    z=varying(0,.3)
    assert z['residual_D']>.001
    print('耦合乘积随 q 二次变化，残差可见',z)
    a=.40
    for phi in [0,.0216,-.0216]:
        for t in [.04,-.04]:
            B=2*t*beta+phi
            offset=B/(2*a)
            real_part=beta**2-t*t-a*a+offset**2
            v=poles(0,t,beta,a,real_part+1j*phi,0)
            assert min(abs(x.imag) for x in v)<1e-10
            print(f'd={t:+.3f}  Im K={phi:+.4f}  临界 Re K={real_part:.7f}  临界频偏={offset:.7f}')


if __name__=='__main__':
    if len(sys.argv)==1:demo()
    else:
        samples=[]
        with open(sys.argv[1],encoding='utf-8-sig',newline='') as f:
            for r in csv.DictReader(f):
                samples.append((float(r['q']),complex(float(r['f1']),-float(r['rho1'])),complex(float(r['f2']),-float(r['rho2']))))
        print(identify(samples))
