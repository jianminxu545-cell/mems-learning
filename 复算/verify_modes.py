"""对称双谐振电路复算。SI 制。可用 Python 3 直接离线运行。"""
from math import pi, sqrt, isclose


def solve(L,C,Cx,Cy,k):
    assert L>0 and min(C,Cx,Cy)>0 and abs(k)<1
    f0=1/(2*pi*sqrt(L*C))
    return f0/sqrt((1+k)*(1+2*Cx/C)),f0*sqrt((1+2*C/Cy)/(1-k))


def residual(L,C,Cx,Cy,k,f,sign):
    a,b=1,sign
    z=Cx*(a+b)/(C+2*Cx)
    w=2*pi*f
    r1=-w*w*L*(a+k*b)+(a-z)/C+(a-b)/Cy
    r2=-w*w*L*(b+k*a)+(b-z)/C+(b-a)/Cy
    r3=(a-z)/C+(b-z)/C-z/Cx
    return max(map(abs,(r1*C,r2*C,r3*C)))


def asymmetric(L,C,Cx,Cy,k,d):
    """L1=L(1+d), L2=L(1-d), C1=C2=C。返回按频率排序的两根和低频根的 q-/q+。"""
    assert abs(d)<1 and abs(k)<1
    z=k*sqrt(1-d*d)
    a,b=1/(1+2*Cx/C),1+2*C/Cy
    t=a*(1-z)+b*(1+z)
    u=(1-d*d)*(1-k*k)
    v=sqrt(t*t-4*u*a*b)
    s_low=2*a*b/(t+v)
    s_high=(t+v)/(2*u)
    f0=1/(2*pi*sqrt(L*C))
    return f0*sqrt(s_low), f0*sqrt(s_high), d*s_low/(b-s_low*(1-z))


if __name__=='__main__':
    L=0.2e-6
    C=2e-12
    k=.1
    f,g=solve(L,C,C,C,k)
    print('MHz',f/1e6,g/1e6)
    for x in [.1,1,3]:
        for y in [.5,1,2]:
            for coupling in [-.12,0,.1,.5]:
                a,b=solve(L,C,x*C,C/y,coupling)
                assert residual(L,C,x*C,C/y,coupling,a,1)<1e-12
                assert residual(L,C,x*C,C/y,coupling,b,-1)<1e-12
                h=1e-6
                ax,bx=solve(L,C,(1+h)*x*C,C/y,coupling)
                ay,by=solve(L,C,x*C,(1+h)*C/y,coupling)
                assert ay==a and bx==b
                assert isclose((ax/a-1)/h,-x/(1+2*x),abs_tol=1e-6)
                assert isclose((by/b-1)/h,-y/(1+2*y),abs_tol=1e-6)
    print('36 组参数的回代与有限差分通过')
    print('压力 150 mmHg，推算 MHz',314.88-48.5e-3*150)
    print('相对湿度 20%RH 至 90%RH，拟合线变化 MHz',-67.7e-3*(90-20))
    for d in [0,.01,.05,.1]:
        a,b,r=asymmetric(L,C,C,C,k,d)
        c,e,s=asymmetric(L,C,C,C,k,-d)
        assert (a,b,r)==(c,e,-s)
        if d==0:
            assert isclose(a,f) and isclose(b,g)
        h=1e-5
        cp=asymmetric(L,C,C,(1+h)*C,k,d)[0]
        cm=asymmetric(L,C,C,(1-h)*C,k,d)[0]
        print('d=%.2f  MHz %.6f %.6f  q-/q+=%.7f  低频对 Cy 的对数灵敏度 %.8g'%(d,a/1e6,b/1e6,r,(cp-cm)/(2*h*a)))
