"""双端固支梁的独立教学算例。Python 3.8+，仅使用标准库。

直接运行即可复算。所有输入用 SI 单位。程序仅读参数、计算并打印，
不读取任何外部数据。表中参数是假设值，算例不规定实验偏置。
"""
from math import sin, cos, sinh, cosh, sqrt, pi, fsum, isclose, exp, erf


def zero(f, a, b):
    fa = f(a)
    assert fa * f(b) <= 0, "根未被区间包围"
    for _ in range(62):
        c = (a + b) / 2
        fc = f(c)
        if fc == 0:
            return c
        if fa * fc < 0:
            b = c
        else:
            a, fa = c, fc
    return (a + b) / 2


def mode(n):
    z = zero(lambda x: cos(x) * cosh(x) - 1, pi*n, pi*(n+1))
    r = (cosh(z)-cos(z))/(sinh(z)-sin(z))

    def u(t, derivative=0):
        x = z*t
        if derivative == 0:
            return cosh(x)-cos(x)-r*(sinh(x)-sin(x))
        if derivative == 1:
            return z*(sinh(x)+sin(x)-r*(cosh(x)-cos(x)))
        if derivative == 2:
            return z*z*(cosh(x)+cos(x)-r*(sinh(x)+sin(x)))
        raise ValueError("derivative must be 0, 1 or 2")

    if n == 1:
        peak = 0.5
    elif n == 2:
        peak = zero(lambda x: u(x, 1), .1, .45)
    else:
        raise ValueError("only two modes are implemented")
    a = u(peak)
    return z, lambda t, j=0: u(t,j)/a


def samples(fun, a=0, b=1, N=1024):
    """辛普森积分的（函数值，权重）。"""
    assert N >= 2 and N % 2 == 0
    dx = (b-a)/N
    return [(fun(a+i*dx), dx/3*(1 if i in (0, N) else 4 if i%2 else 2))
            for i in range(N+1)]


def integrate(fun, a=0, b=1, N=1024):
    return fsum(x*w for x,w in samples(fun,a,b,N))


def beam_demo():
    # 设计参数及参考温度，面内弯曲，单侧电极
    L, w, h, g = 300e-6, 4e-6, 20e-6, 1.5e-6
    E, rho, eps = 169e9, 2330., 8.8541878128e-12
    V, Q = 20., 12000.
    T, alpha, kappa, cp = 300., 2.6e-6, 130., 700.
    A, I = h*w, h*w**3/12
    z, u = mode(1)
    z2, v = mode(2)
    J, D, B = [integrate(lambda x: u(x,i)**2) for i in range(3)]
    M = rho*A*L*J
    K = E*I/L**3*B
    K3 = E*A/(2*L**3)*D**2
    f = sqrt(K/M)/(2*pi)
    assert abs(J - 0.3965) < 5e-5
    assert abs(integrate(lambda x:v(x)**2)-0.4390) < 5e-5
    assert abs(integrate(v)) < 1e-12
    assert isclose(B, z**4*J, rel_tol=1e-9)
    print("MODE roots",z,z2,"J,D,B",J,D,B)
    print("MODE total mass, modal mass, K, K3, f",rho*A*L,M,K,K3,f)
    print("STATIC 192/z^4, modal/static",192/z**4,K/(192*E*I/L**3))
    print("LOAD 12D/B, R-tension",12*D/B,12*D/B*5e6/E*(L/w)**2)
    print("AXIAL shift Hz, coefficient valid for weak tension",
          f*(sqrt(1+12*D/B*5e6/E*(L/w)**2)-1))
    # 以悬臂梁标定材料，以双端固支梁反推轴力。参考值取硅梁和 5 MPa。
    # dc、dd 分别为两种试条相对于版图总长多出的长度。
    zc = zero(lambda x: cos(x)*cosh(x)+1,pi/2,pi)
    kc,kd,kN = zc**2/(2*pi*sqrt(12)),z**2/(2*pi*sqrt(12)),12*D/B
    print("IDENTIFY cantilever, bridge, tension prefactors",kc,kd,kN)
    for dc,dd in [(0,0),(0,1e-6),(1e-6,1e-6),(1e-6,0)]:
        fc = kc*w/(L+dc)**2*sqrt(E/rho)
        fd = kd*w/(L+dd)**2*sqrt(E/rho)*sqrt(1+kN*5e6/E*((L+dd)/w)**2)
        est_E = rho*(fc*L**2/(kc*w))**2
        fd0 = kd*w/L**2*sqrt(est_E/rho)
        est_sigma = est_E/kN*(w/L)**2*((fd/fd0)**2-1)
        if dc == dd == 0:
            assert isclose(est_E,E,rel_tol=1e-12)
            assert isclose(est_sigma,5e6,rel_tol=1e-12)
        print("IDENTIFY extra length m, frequencies Hz, E and stress Pa",
              dc,dd,fc,fd,est_E,est_sigma)
    print("POINT MASS 1 pg, 0.25 and 0.5 L, shift Hz",
          *[-f*1e-15*u(a)**2/(2*M) for a in (.25,.5)])
    for x in (0, .1, .2, .25, .5):
        print("LOAD DENSITY x, mass, curvature",x,u(x)**2/J,u(x,2)**2/B)
    for n,y in ((1,u),(2,v)):
        for name,a,b in [('full',0,1),('center',.25,.75),('left',0,.5),('ends',0,.25)]:
            j1=integrate(y,a,b)
            j2=integrate(lambda x:y(x)**2,a,b)
            if name=='ends':
                j1 *= 1+(-1)**(n+1)
                j2 *= 2
            print("ELECTRODE mode,name,P1,P2",n,name,j1,j2)
    xs = samples(u)
    def cap(q):
        c0 = eps*h*L*fsum(s/(g-q*r) for r,s in xs)
        c1 = eps*h*L*fsum(s*r/(g-q*r)**2 for r,s in xs)
        c2 = 2*eps*h*L*fsum(s*r*r/(g-q*r)**3 for r,s in xs)
        return c0,c1,c2
    def fold(cubic):
        def v2(q):
            return 2*(K*q+cubic*q**3)/cap(q)[1]
        def tangent(q):
            return K+3*cubic*q*q-0.5*v2(q)*cap(q)[2]
        qpi=zero(tangent,0,.95*g)
        vpi=sqrt(v2(qpi))
        assert abs(tangent(qpi)/K)<1e-10
        print("FOLD K3, qpi/g, Vpi",cubic,qpi/g,vpi)
        return qpi
    fold(0.)
    qpi=fold(K3)
    def balance(q):
        return K*q+K3*q**3-0.5*V**2*cap(q)[1]
    qs=zero(balance,0,qpi)
    C, Cp, Cpp = cap(qs)
    eta=V*Cp
    kt=K+3*K3*qs**2-0.5*V**2*Cpp
    delta=1e-6*g
    assert isclose(kt,(balance(qs+delta)-balance(qs-delta))/(2*delta),rel_tol=1e-8)
    om=sqrt(kt/M)
    damp=om*M/Q
    Rm,Lm,Cm=damp/eta**2,M/eta**2,eta**2/kt
    assert isclose(om,1/sqrt(Lm*Cm),rel_tol=1e-12)
    assert isclose(Q,om*Lm/Rm,rel_tol=1e-12)
    print("BVD V,qs,kt,f Hz",V,qs,kt,om/2/pi)
    print("BVD C,Cp,Cpp,eta",C,Cp,Cpp,eta)
    print("BVD Rm, Lm, Cm",Rm,Lm,Cm)
    print("BVD conductance, admittance C0, C0+100fF",1/Rm,om*C,om*(C+1e-13))
    print("BVD approx slope Hz/V^2, C''(0)",-f*cap(0)[2]/(4*K),cap(0)[2])
    print("BVD approximate drop, true drop, linewidth",
          f*cap(0)[2]*V**2/(4*K),f-om/2/pi,om/2/pi/Q)
    wb,gb = 3.6e-6,1.9e-6
    # 静电边缘、轴荷、质量偏心与扭转忽略。梁宽和间隙均沿高度线性变化。
    dw=(w-wb)/2
    wm=(w+wb)/2
    shifted=sqrt(wm**2+dw**2)/w
    eta_rel=g/gb
    soft_rel=g*(g+gb)/(2*gb**2)
    assert isclose(shifted**2,integrate(lambda x:(w+(wb-w)*x)**3)/wm/w**2,rel_tol=1e-10)
    for n,ratio in ((2,eta_rel),(3,soft_rel)):
        assert isclose(integrate(lambda x:(g/(g+(gb-g)*x))**n),ratio,rel_tol=1e-10)
    print("TAPER f/f0,eta/eta0,soft/soft0,Rm/Rm0 for fixed Q",
          shifted,eta_rel,soft_rel,(wm/w)*shifted/eta_rel**2)
    # 热弹性损耗。用 exp(-r) 缩放分子分母，避免大参数下 cosh/sinh 溢出。
    Cv = rho*cp
    chi = kappa/Cv
    strength=E*alpha**2*T/Cv
    def te(r):
        if r<.05:
            return r*r/5 - 31*r**6/3780
        a=exp(-r)
        return 6/r**2*(1-(1-a*a+2*a*sin(r))/(1+a*a+2*a*cos(r))/r)
    assert abs(te(2.225)-.494)<5e-4
    def thermal_sum(r):
        x=2*r**2/pi**2
        return fsum(96/(pi*n)**4*(x/n**2)/(1+(x/n**2)**2)
                    for n in range(1,401,2))
    for r in (.01,.175,.495,1.,2.225,4.,20.):
        assert isclose(te(r),thermal_sum(r),rel_tol=1e-9)
    print("TED chi, strength, LR peak",chi,strength,te(2.225))
    for uw in [2.,4.,8.,12.,16.,20.]:
        b=uw*1e-6
        fx=f*b/w
        xi=b*sqrt(pi*fx/chi)
        x=2*xi**2/pi**2
        print("TED w_um, f_Hz, xi, omega_tau, QLR, QZ",
              uw,fx,xi,x,1/(strength*te(xi)),(1+x*x)/x/strength)
    print("TED peak width um",1e6*(2.225**2*w*chi/(pi*f))**(1/3))
    print("LOSS qtotal with Qgas=60000,Qanchor=40000,Qted=30000",
          *[1/(1/60000+1/qa+1/30000) for qa in (40000,80000)])
    span = f-om/(2*pi)
    for correlation in [0,.9,.99]:
        sf = f*.01e-6/w*sqrt(2*(1-correlation))
        # 零均值正态裸频差。独立偏置可选初始较高一侧，单侧偏置只可选固定一侧。
        dual = erf(span/(sqrt(2)*sf))
        print("MATCH r, standard deviation Hz, ideal coverage dual/single",
              correlation,sf,dual,dual/2)
    print("MASS first load, ag/Hz",5.31e-13*1e18/((5.35-5.04)*1e6))
    print("UNCERTAINTY difference, relative percent",100*abs(34.10-34.48)/34.48)
    print("RATIO high/low and departure Hz",166710/76076,166710-2*76076)
    print("All checks passed.")


if __name__ == "__main__":
    beam_demo()
