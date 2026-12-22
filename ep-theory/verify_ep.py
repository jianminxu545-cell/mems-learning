"""复算《双谐振器的极点、反射零点与谱峰》中的算例。

Python 3.9 以上，标准库。全部计算离线完成。输入为公开论文中的参数或注明的教学设定。
"""
import cmath
import math


def near(x, y, tol=3e-11):
    if abs(x - y) > tol * max(1.0, abs(x), abs(y)):
        raise ArithmeticError(f"{x!r} vs {y!r}")


def poles(alpha, beta, j, d=0.0):
    w = cmath.sqrt(j*j + (d + 1j*beta)**2)
    return -1j*alpha + w, -1j*alpha - w


def inv_power(x, alpha, beta, j, d):
    return abs((x + 1j*alpha)**2 - j*j - (d + 1j*beta)**2)**2


def stationary(alpha, beta, j, d):
    """返回交叉读出驻点三次式 x^3 + p*x + q 的 p、q 和判别式。"""
    p = alpha**2 - j**2 - d**2 + beta**2
    q = -2*alpha*beta*d
    return p, q, -4*p**3 - 27*q*q


def thresholds():
    a, b = 0.4, 1.0
    jc, je, jt = math.sqrt(b*b-a*a), b, math.hypot(a, b)
    near(max(z.imag for z in poles(a,b,jc)),0)
    near(*poles(a,b,je))
    near(stationary(a,b,jt,0)[2],0)
    print("1  教学参数  CP %.9f  EP %.9f  双峰边界 %.9f" % (jc,je,jt))
    for j in (0.95,1.0,1.05,1.20):
        z1,z2=poles(a,b,j)
        p,q,disc=stationary(a,b,j,0)
        split=2*math.sqrt(max(0,-p))
        if disc>1e-14:
            x=split/2
            near(x**3+p*x+q,0)
            if not inv_power(x,a,b,j,0)<inv_power(0,a,b,j,0):
                raise ArithmeticError("Peak position")
        print(f"   J={j:.2f}  极点实部分裂 {abs(z1.real-z2.real):.7f}  峰距 {split:.7f}  最小衰减率 {-max(z1.imag,z2.imag):.7f}")
    for d in (-0.12,0.02,0.12):
        js=jc*math.sqrt(1+(d/a)**2)
        near(min(abs(z-b*d/a) for z in poles(a,b,js,d)),0)
        jt2=a*a+b*b-d*d+3*abs(a*b*d)**(2/3)
        near(stationary(a,b,math.sqrt(jt2),d)[2],0)
        # 有限差分独立检验功率分母微分式
        x,h=0.31,1e-5
        p,q,_=stationary(a,b,je,d)
        diff=(inv_power(x+h,a,b,je,d)-inv_power(x-h,a,b,je,d))/(2*h)
        near(diff,4*(x**3+p*x+q),1e-8)
        print(f"   d={d:+.2f}  稳定边界 J={js:.7f}  过轴频偏 {b*d/a:+.6f}  交叉双峰边界 J={math.sqrt(jt2):.7f}")
    h=a*math.sqrt(math.sqrt(2)-1)
    near(inv_power(h,a,b,je,0),2*inv_power(0,a,b,je,0))
    print("   EP 相同衰减率下线宽比 %.9f，Q 比 %.9f" % (h/a,a/h))


def channel_boundaries():
    """第 4.4–4.5 节。直接计算各端口响应，用独立数值微分核对解析驻点。"""
    a, b, j = 0.4, 1.0, 1.05
    c = j*j - b*b + a*a
    p = 2*a*a - c
    for name, u in (("11", (b+a)**2), ("22", (b-a)**2)):
        jt = math.sqrt(b*b-a*a-u+math.sqrt(u*u+4*a*a*u))
        ct = jt*jt - b*b + a*a
        near(ct*ct - 2*(2*a*a-ct)*u, 0)
        x = math.sqrt(max(0, math.sqrt(u*u+c*c-2*p*u)-u))
        def power(v):
            return (v*v+u)/inv_power(v, a, b, j, 0)
        step = 1e-5
        near((power(x+step)-power(x-step))/(2*step), 0, 1e-7)
        if not power(x+step) < power(x) or (j > jt) != (x > 0):
            raise ArithmeticError("同端读出极大值错误")
        print(f"   端口 {name}  双峰阈值 {jt:.9f}  J=1.05 时非负峰位 {x:.9f}")
    # 唐江山等作者稿式 (2) 的三种偏振测量。取 h=1，s=gB/h。
    for label, sign in (("VP", -1), ("AP", 0), ("HP", 1)):
        def x2(s):
            return -(1+s*s+2*sign*s) + 2*s*math.sqrt(2+s*s+2*sign*s) if sign else -(1+s*s)+2*s*math.sqrt(1+s*s)
        lo, hi = 0.0, 1.0
        for _ in range(70):
            s = (lo+hi)/2
            c, p, u = 1+s*s, 1-s*s, 1+s*s+2*sign*s
            if c*c > 2*p*u:
                hi = s
            else:
                lo = s
        near(x2(s), 0)
        if not sign:
            near(s, 1/math.sqrt(3))
            near((x2(s+1e-5)-x2(s-1e-5))/2e-5, math.sqrt(3), 1e-9)
        print(f"   {label}  双峰阈值 gB/h={s:.9f}")


def mech(s, mu, g, gam, eta=0.0):
    b=1+mu
    return (s*s-g*s+b+eta)*(s*s+gam*s+b-eta)-mu*mu


def exact_mechanics():
    print("2  二阶机械方程的精确检查")
    for g,gam in ((0.02,0.06),(0.002,0.00285),(0.00285,0.00285)):
        a=(gam-g)/2
        h=(gam+g)/2
        eta=-a*h/2
        mu=h*h/2+h*math.sqrt(1-a*a/4)
        b=1+mu-h*h/2
        for s in (1j,0,0.2+0.8j,1+1j,-1):
            near(mech(s,mu,g,gam,eta),(s*s+a*s+b)**2)
        root=-a/2-1j*math.sqrt(b-a*a/4)
        near(mech(root,mu,g,gam,eta),0)
        cp_info="平衡情形"
        if gam>g:
            v=g*gam
            mc=v/2+math.sqrt(v+v*v/4)
            near(mech(-1j*math.sqrt(1+mc),mc,g,gam),0)
            cp_info=f"无失谐稳定边界 μ={mc:.10f}"
        print(f"   g={g:g}, gamma={gam:g}  {cp_info}  复重根 μ={mu:.10f}, η={eta:+.10f}")
    x=0.04
    print("   δ=4%% 理想分裂比 %.6f，局部斜率比 %.6f" %
          (math.sqrt(2*x+x*x)/x,(1+x)/math.sqrt(2*x+x*x)))


def ma_roots(g,gam,eps):
    d=g-gam
    q=cmath.sqrt(eps**2-d*d-2j*(g+gam)*eps)
    vals=[(eps+1j*d+s*q)/4 for s in (-1,1)]
    for z in vals:
        near(z*z-(eps+1j*d)*z/2+1j*g*eps/4,0)
    return sorted(vals,key=abs)


def rlc():
    print("3  双槽和三槽 RLC")
    g=0.2215
    for gam in (0.0330,0.1272,0.3204,0.4712):
        d=g-gam
        z,z1=ma_roots(g,gam,0)
        near(z,0)
        near(z1,1j*d/2)
        step=1e-6
        z=ma_roots(g,gam,step)[0]
        zp=ma_roots(g,gam,-step)[0]
        slope=(z-zp)/(2*step)
        near(slope,g/(2*d),1e-8)
        near((z+zp).imag/(2*step*step),-g*gam/(2*d**3),2e-5)
        print("   γ=%.4f  零根斜率 %+.7f，检验值 %+.7f" % (gam,g/(2*d),slope.real))
    # 以下为教学算例，使用 e^(-iωt)，实阻抗归一化为 ω0 L
    g,gam=0.08,0.02
    z0=0.10
    r=z0-g
    k=math.sqrt(g*gam)
    for w in (0.999,1,1.001):
        zr=r-1j*(w-1/w)
        zs=gam-1j*(w-1/w)
        zin=zr+(w*k)**2/zs
        n=(zr-z0)*zs+(w*k)**2
        m=(zr+z0)*zs+(w*k)**2
        near((zin-z0)/(zin+z0),n/m)
        if w==1:
            near(n,0)
            near(m,2*z0*gam)
            print("   归一化中心处 S11 分子 %.7f  分母 %.7f" % (n.real,m.real))
    # 三槽例子的参数为教学设置。直接检验 3×3 矩阵的行列式。
    g,gam,gm,km=0.10,0.04,0.20,0.08
    k2=g*gam+g*km*km/gm
    det=1j*g*((-1j*gam)*(-1j*gm)-km**2)-k2*(-1j*gm)
    near(det,0)
    print("   三槽 κ=%.7f，det[2(H-I)] 模 %.3g" % (math.sqrt(k2),abs(det)))


def saturating_gain():
    print("4  稳态方程的立方根近似，μ=γ=5.2e-4")
    mu=5.2e-4
    for delta in (4e-8,4e-6,4e-5):
        lead=(delta*mu**2)**(1/3)
        lo,hi=0,lead
        for _ in range(80):
            v=(lo+hi)/2
            if v*(v+delta)**2 > delta*mu**2:
                hi=v
            else:
                lo=v
        v=(lo+hi)/2
        near(v*(v+delta)**2/(delta*mu**2),1)
        gs=mu*v/(v+delta)
        near((v*(v+delta)+gs*mu)/mu**2,1)
        deriv=(mu**2-2*v*(v+delta))/(v+delta)/(3*v+delta)
        print(f"   δ={delta:.2g}  精确稳态 |Δλ|={v/2:.9g}  首项={lead/2:.9g}  首项偏差 {100*(lead/v-1):.4f}%  斜率 {abs(deriv)/2:.7f}")


if __name__ == "__main__":
    thresholds()
    channel_boundaries()
    exact_mechanics()
    rlc()
    saturating_gain()
    print("全部检查通过。")
