"""串串补偿热敏电阻读出。仅使用 Python 3 标准库，SI 制。
Sis 等 Sensors 25 (2025) 6316，表 3。复算时逐次追踪 Im(Zin)=0 的根。
"""
from math import pi, sqrt, isclose

L=14e-6
C=330e-12
R=10.
M=3.75e-6
k=M/L
w0=1/sqrt(L*C)
beta=R/(w0*L)


def zin(w,d):
    p=w*L-1/(w*C)
    s=w*L-1/(w*C*(1+d))
    return 1j*p+(w*M)**2/(R+1j*s)


def brent_free(left,right,d):
    """给定异号区间，直接对复阻抗的虚部做二分。"""
    v=zin(left,d).imag
    assert v*zin(right,d).imag<0
    for _ in range(80):
        mid=(left+right)/2
        if v*zin(mid,d).imag>0:
            left=mid
        else:
            right=mid
    return (left+right)/2


def theoretical():
    disc=beta**4-4*beta**2+4*k**2
    assert beta<k<1
    return [(2-beta**2+m*sqrt(disc))/(2*(1-k**2)) for m in [-1,1]]


def scan(d):
    u,v=theoretical()
    windows=[(.8*w0,(1+sqrt(u))*w0/2),((1+sqrt(u))*w0/2,(1+sqrt(v))*w0/2),((1+sqrt(v))*w0/2,1.32*w0)]
    roots=[brent_free(lo,hi,d) for lo,hi in windows]
    assert all(abs(zin(w,d).imag)<2e-9 for w in roots)
    return roots,[zin(w,d).real for w in roots]


def readings(d):
    a,center,b=scan(d)[1]
    return a,b,(a+b)/2


if __name__=='__main__':
    u,v=theoretical()
    roots,vals=scan(0)
    print('k beta',k,beta)
    print('MHz',[x/(2*pi*1e6) for x in roots],'ohm',vals)
    assert all(isclose((w/w0)**2,x) for w,x in zip(roots,[u,1,v]))
    assert isclose(vals[1],(w0*M)**2/R)
    p,q=-1/(u-1),-1/(v-1)
    slope=(beta**2-2*k*k)/(2*(beta**2-k*k))
    assert isclose((p+q)/2,slope)
    weight=-q/(p-q)
    print('归一化一阶系数',p,q,slope,'低频权重',weight)
    def weighted(d):
        a,b,_=readings(d)
        return weight*a+(1-weight)*b
    for d in [-.01,-.001,0,.001,.01]:
        print('%+.3f   %.6f  %.6f  %.6f  %.6f'%(d,*readings(d),weighted(d)))
    for h in [1e-4,1e-5,1e-6]:
        diff=[(a-b)/(2*h*R) for a,b in zip(readings(h),readings(-h))]
        print('半步长',h,'中心差分',diff)
        assert max(abs(a-b) for a,b in zip(diff,[p,q,slope]))<2e-6
        assert abs((weighted(h)-weighted(-h))/(2*h*R))<1e-6
    for d,ref in [(-.01,[9.53,10.28,9.91]),(.01,[10.49,9.73,10.11])]:
        assert all(abs(a-b)<.015 for a,b in zip(readings(d),ref))
    print('通过。均值导数非零，表 3 仅保留两位小数。')


def check_arrays():
    """三篇多通道论文的补充练习，各组参数互不混用。"""
    print('串扰，比较两行实测端点',.13/5.05, '1 K 未补偿的等效微应变',-56000/100)
    a,b=27308.,56000.
    t,eps=2,1800
    df_t,df_e=-a*t,-b*t+100*eps
    print('双通道频移 Hz',df_t,df_e)
    assert isclose((df_e-b/a*df_t)/100,eps)
    Ls=.5e-6
    c1,c2,c3=40.,50.,60.  # pF，教学取值
    p,q=18.6,45.  # pF
    S=lambda v,h:v*h/(v+h)
    inv=lambda d,h:(d+sqrt(d*d+4*h*d))/2
    cap=[c1+S(c2,p)+S(c3,q),c1+c2+S(c3,q),c1+c2+c3]
    freq=[1/(2*pi*sqrt(Ls*c*1e-12)) for c in cap]
    A,B,D=[1e12/(Ls*(2*pi*f)**2) for f in freq]
    v,w=inv(B-A,p),inv(D-B,q)
    print('三态频率 MHz',[x/1e6 for x in freq],'反演 pF',D-v-w,v,w)
    assert all(isclose(x,y) for x,y in zip([c1,c2,c3],[D-v-w,v,w]))


if __name__=='__main__':
    check_arrays()
