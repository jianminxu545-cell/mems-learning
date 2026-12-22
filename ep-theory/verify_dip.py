"""复算《反射谷到底跟着谁走》。Python 3.9 以上，仅用标准库。

时间因子 exp(-iωt)，w 为归一化频率，Q 为互感耦合系数的平方（与品质因数无关）。
只使用文中注明的公开参数和合成例子。参数估计函数不访问文件和网络。
"""
from decimal import Decimal as D, localcontext
import cmath
import math
import random


def near(x, y, tol=2e-9):
    if not abs(x-y) <= tol*max(1.0, abs(x), abs(y)):
        raise ArithmeticError(f"{x!r} vs {y!r}")


def port(w, g, z0, Q, gam, eps):
    """归一化端口反射系数，后面三项是 S11 对 Q、γ、ε 的复导数。"""
    zs = gam - 1j*(w-(1+eps)/w)
    zin = z0-g - 1j*(w-1/w) + w*w*Q/zs
    s = (zin-z0)/(zin+z0)
    f = 2*z0*w*w/((zin+z0)**2*zs)
    return s, (f, -f*Q/zs, -1j*f*Q/(w*zs))


def zero(w, g, Q, gam, eps):
    """按给定初值求一个复零点。以残差和邻近性选取所跟踪的局部分支。"""
    def equation(v):
        a = -g-1j*(v-1/v)
        b = gam-1j*(v-(1+eps)/v)
        val = a*b + Q*v*v
        grad = -1j*((1+1/v**2)*b + (1+(1+eps)/v**2)*a) + 2*Q*v
        return val, grad
    for _ in range(50):
        n, dn = equation(w)
        step = n/dn
        w -= step
        if abs(step) < 1e-14:
            near(equation(w)[0], 0, 1e-14)
            return w
    raise ArithmeticError("复零点未收敛")


# 以下低阶多项式按幂次从小到大存储。采用十进制高精度，避免把很近的驻点并到同一网格。
def add(p, q, factor=1):
    r = [D(0)]*max(len(p),len(q))
    for i, v in enumerate(p):
        r[i] += v
    for i, v in enumerate(q):
        r[i] += factor*v
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return r


def mult(p, q):
    r = [D(0)]*(len(p)+len(q)-1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            r[i+j] += x*y
    return r


def derivative(p):
    return [i*x for i,x in enumerate(p)][1:]


def value(p, x):
    acc = 0
    for c in reversed(p):
        acc = acc*x+c
    return acc


def crossing_roots(p, lo, hi):
    """导数变号根切分单调段。只保留区间内变号的根，水平拐点不算极值。"""
    if len(p) < 2:
        return []
    if len(p) == 2:
        root = -p[0]/p[1]
        return [root] if lo < root < hi else []
    marks = [lo] + crossing_roots(derivative(p), lo, hi) + [hi]
    ans = []
    for left, right in zip(marks, marks[1:]):
        fl = value(p, left)
        if fl*value(p, right) >= 0:
            continue
        for _ in range(145):
            middle = (left+right)/2
            if value(p, middle)*fl <= 0:
                right = middle
            else:
                left = middle
        ans.append((left+right)/2)
    return ans


def dips(g, z0, Q, gam, eps, band=(0.92, 1.08)):
    """找出指定频带内部所有局部谷。把 |S11|² 写成 y=w²−1 的有理式。"""
    with localcontext() as ctx:
        ctx.prec = 60
        g, z0, Q, gam, eps = [D(str(v)) for v in (g,z0,Q,gam,eps)]
        def norm_poly(r):
            a = [Q+r*gam, 2*Q+r*gam+eps, Q-1]
            b = [r*eps, -(r+gam)]
            return add(mult(a,a), mult([D(1),D(1)],mult(b,b)))
        num, den = norm_poly(-g), norm_poly(2*z0-g)
        grad = add(mult(derivative(num),den),mult(num,derivative(den)),-1)
        lo, hi = [D(str(w))**2-1 for w in band]
        marks = [lo] + crossing_roots(grad,lo,hi) + [hi]
        out = []
        for left, y, right in zip(marks, marks[1:], marks[2:]):
            if value(grad,(left+y)/2)<0<value(grad,(y+right)/2):
                w = (1+y).sqrt()
                power = value(num,y)/value(den,y)
                s = port(float(w),float(g),float(z0),float(Q),float(gam),float(eps))[0]
                near(float(power), abs(s)**2, 2e-13)
                out.append((float(w), abs(s)))
        return out


def cp_examples():
    print("1  双槽 CP。先算两种模型的斜率，再沿分支查看有限扰动。")
    g, z0 = 0.2215, 0.25
    for gam in (0.0330,0.1272,0.3204,0.4712,0.2215):
        q = g*gam
        delta = g-gam
        scale = q*q+delta*delta
        slope = 1j*g/(2*(q+1j*delta))
        slope_q = -1/(2*(q+1j*delta))
        slope_k = 2*math.sqrt(q)*slope_q
        h = 1e-7
        for dq, de, pred in ((0,h,slope),(h,0,slope_q)):
            plus = zero(1,g,q+dq,gam,de)
            minus = zero(1,g,q-dq,gam,-de)
            near((plus-minus)/(2*h),pred,2e-8)
            def dip(sign):
                return min(dips(g,z0,q+sign*dq,gam,sign*de),key=lambda t: abs(t[0]-1))[0]
            near((dip(1)-dip(-1))/(2*h),pred.real,2e-8)
        cmt = f"{g/(2*delta):+.6f}" if delta else "不适用"
        print(f"   γ={gam:.4f}  耦合模 {cmt}  谷位/ε {slope.real:+.6f}  谷位/κ {slope_k.real:+.6f}")
        if gam==0.3204:
            for eps in (0.0001,0.001,0.005,0.01,0.02):
                wz = zero(1+slope*eps,g,q,gam,eps)
                wd,smin = min(dips(g,z0,q,gam,eps),key=lambda t:abs(t[0]-1))
                print(f"     ε={eps:.4f}  一阶 x={slope.real*eps:+.8f}  复零点偏移={wz-1:+.8f}  谷位偏移={wd-1:+.8f}  谷深={20*math.log10(smin):+.3f} dB")
        # 微小双扰动直接核对谷位、谷底残差及固定频点下的复数响应
        for eps, dq in ((2e-7,4e-8),(-2e-7,1e-8),(1e-7,-5e-8)):
            wd, amp = min(dips(g,z0,q+dq,gam,eps),key=lambda t: abs(t[0]-1))
            near(wd-1,(delta*g*eps-q*dq)/(2*scale),2e-11)
            near(amp,abs(delta*dq+q*g*eps)/(2*z0*gam*math.sqrt(scale)),5e-10)
            s = port(1,g,z0,q+dq,gam,eps)[0]
            near(s,(dq-1j*g*eps)/(2*z0*gam),5e-10)


def balanced_example():
    print("2  平衡情形。采用 Zhou 等 2023 年图 3 的仿真元件值。")
    inductance, cap = 5.08e-6, 21.66e-12
    g = 13.5*math.sqrt(cap/inductance)
    z0 = 50*math.sqrt(cap/inductance)
    f0 = 1/(2*math.pi*math.sqrt(inductance*cap))
    a = 1-g*g/2
    qe, we = g*g*(1-g*g/4), 1/math.sqrt(a)
    print(f"   f0={f0:.4f} Hz  g={g:.10f}  κe={math.sqrt(qe):.10f}  双零点相对 f0 偏移 {(we-1)*f0:.5f} Hz")
    dd = dips(g,z0,g*g,g,0)
    near(dd[0][0],1)
    near(dd[1][0],1/math.sqrt(1-g*g))
    print(f"   κ=g 时两个实零点相距 {(dd[1][0]-dd[0][0])*f0:.6f} Hz")
    c = g*g/2-1j*g*math.sqrt(a)
    print(f"   ε 趋近零正侧时中心凸起 {10*math.log10(1+g*g/(4*a)):.9f} dB")
    for eps in (1e-8,1e-6,1e-4,0.001,-1e-6):
        zz = [zero(we+sign*cmath.sqrt(c*eps)/(2*a),g,qe,g,eps) for sign in (-1,1)]
        raw = dips(g,z0,qe,g,eps)
        # 绕过有理多项式代码，用直接电路导数在 ±20 kHz 内每 2 Hz 验证谷数。
        def grad(w):
            zs = g-1j*(w-(1+eps)/w)
            zin = z0-g-1j*(w-1/w) + w*w*qe/zs
            dz = -1j*(1+1/w**2) + 2*w*qe/zs + 1j*qe*(w*w+1+eps)/zs**2
            s = (zin-z0)/(zin+z0)
            return 2*(s.conjugate()*2*z0*dz/(zin+z0)**2).real
        signs = [grad(we+2*i/f0) for i in range(-10000,10001)]
        found = [we+2*(i-10000)/f0 for i,(l,r) in enumerate(zip(signs,signs[1:])) if l<0<=r]
        near(len(raw), len(found))
        for (w,_),v in zip(raw,found):
            near(w,v,2/f0)
        if eps==1e-8:
            near((zz[1]-zz[0]).real,(cmath.sqrt(c*eps)/a).real,1e-10)
            near(raw[1][0]-raw[0][0],g*math.sqrt(eps/2)/a,1e-9)
        diptext = "，".join(f"{(w-we)*f0:+.4f}" for w,_ in raw)
        print(f"   ε={eps:+.2g}  复零点实部间距 {(zz[1]-zz[0]).real*f0:.5f} Hz  谷位相对双零点 {diptext} Hz")


def linear_start(data, g, z0):
    """data 为 (w, S11) 列表。已换到本文相位约定，读头已标定。"""
    pts = []
    for w, s in data:
        delta = z0*(1+s)/(1-s) - (z0-g-1j*(w-1/w))
        t = w*w/delta
        pts.append((w*w-1,w*t.imag,t.real))
    mx,my,mr = [sum(col)/len(pts) for col in zip(*pts)]
    slope = sum((x-mx)*(y-my) for x,y,_ in pts)/sum((x-mx)**2 for x,_,_ in pts)
    Q = -1/slope
    return Q, Q*mr, Q*(my-slope*mx)


def solve3(A,b):
    """小规模实方程，用部分选主元消去。病态问题应改用带秩判断的 QR 或 SVD。"""
    c = [row[:]+[v] for row,v in zip(A,b)]
    for i in range(3):
        k = max(range(i,3),key=lambda k: abs(c[k][i]))
        if abs(c[k][i]) < 1e-13:
            raise ArithmeticError("参数不可辨识或矩阵病态")
        c[i],c[k] = c[k],c[i]
        c[i] = [z/c[i][i] for z in c[i]]
        for j in range(3):
            if i!=j:
                c[j] = [y-c[j][i]*x for x,y in zip(c[i],c[j])]
    return tuple(row[-1] for row in c)


def fit(data, g, z0, p):
    """对原始复反射做等权高斯–牛顿。用于基线附近的合成例子。"""
    def rms(params):
        return math.sqrt(sum(abs(s-port(w,g,z0,*params)[0])**2 for w,s in data)/len(data))
    if not (0<p[0]<1 and p[1]>0 and p[2]>-1):
        raise ValueError("初值超出物理范围，检查参考面、相位、带宽及模型")
    err = rms(p)
    for _ in range(12):
        A, b = [[0.0]*3 for _ in range(3)], [0.0]*3
        for w,s in data:
            pred,grad = port(w,g,z0,*p)
            for i, di in enumerate(grad):
                b[i] += (di.conjugate()*(s-pred)).real
                for j, dj in enumerate(grad):
                    A[i][j] += (di.conjugate()*dj).real
        dp = solve3(A,b)
        for k in range(14):
            new = tuple(v+d*2**(-k) for v,d in zip(p,dp))
            if 0<new[0]<1 and new[1]>0 and new[2]>-1 and rms(new)<err:
                p, err = new, rms(new)
                break
        else:
            break
    return p, err


def fit_examples():
    print("3  合成复反射拟合。输出顺序为 κ²、γ、ε 和复数残差均方根。")
    g,z0 = 0.2215,0.25
    params = (g*0.1272+0.001,0.1292,0.002)
    for w in (0.94,1,1.01):
        _, j = port(w,g,z0,*params)
        for k, slope in enumerate(j):
            def response(h):
                p = list(params)
                p[k] += h
                return port(w,g,z0,*p)[0]
            near((response(1e-7)-response(-1e-7))/2e-7,slope,1e-8)
    rng = random.Random(2026)
    freq = [0.94+i*0.001 for i in range(121)]
    ideal = [(w,port(w,g,z0,*params)[0]) for w in freq]
    noise = [complex(rng.gauss(0,1e-4),rng.gauss(0,1e-4)) for _ in freq]
    noisy = [(w,s+n) for (w,s),n in zip(ideal,noise)]
    phase = [(w,s*cmath.exp(1j*(0.03+2*(w-1)))+n) for (w,s),n in zip(ideal,noise)]
    for label,data in (("无噪声",ideal),("含噪声",noisy),("相位未校准",phase)):
        p0 = linear_start(data,g,z0)
        p,err = fit(data,g,z0,p0)
        print(f"   {label}  " + "  ".join(f"{v:.9g}" for v in p) + f"  {err:.4g}")
        if label=="无噪声":
            for a,b,c in zip(p,p0,params):
                near(a,c,1e-12)
                near(b,c,1e-12)
        elif label=="含噪声":
            for a,b in zip(p,params):
                near(a,b,4e-5)
            if err>2e-4:
                raise ArithmeticError("拟合残差超过合成噪声量级")


def more_checks():
    print("4  三槽、六阶简并、两端口负载与并联 LC 的核对")
    k = 0.5
    gamma = math.sqrt(1+math.sqrt(1-2*k*k))/(2*k)
    r = 1/gamma
    w = (1-2*k*k)**(-0.25)
    near((1-2*k*k)*w**4-(2-r*r)*w*w+1,0)
    near(4*(1-2*k*k)*w**3-2*(2-r*r)*w,0)
    print(f"   三槽 κ={k:g}  γ={gamma:.9f}  固定根 1  另两根合并于 {w:.9f}")
    gm, mu = (math.sqrt(5)+1)/2, (math.sqrt(5)-1)/4
    for e in (1e-8,1e-4,1e-2):
        v = mu*(1+e)
        omega = math.sqrt(mu*e + math.sqrt(e+mu**2*e**2))
        near(omega**4+(gm*gm-2-2*v)*omega**2+1+2*v-2*v*gm*gm,0,1e-13)
        print(f"   六阶简并 ε={e:g}  四次根频移比 {omega/e**0.25:.8f}")
    eta = 0.1
    root = math.sqrt(1-eta**2)-1j*eta
    peak = math.sqrt((-(2-4*eta**2)+math.sqrt((2-4*eta**2)**2+12))/2)
    near(1-2j*eta*root-root*root,0)
    print(f"   两端口 η={eta:g}  极点 {root:+.9f}  传输峰 {peak:.9f}")
    L,C = 1.2e-6,200e-12
    print(f"   并联 LC 归一化损耗 {math.sqrt(L/C)/800:.9f}  初始增益 {math.sqrt(L/C)/780:.9f}")


if __name__ == "__main__":
    cp_examples()
    balanced_example()
    fit_examples()
    more_checks()
    print("全部检查通过。")
