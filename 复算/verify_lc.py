"""LC 例题的标准库复算。运行 python verify_lc.py 即可，无联网和文件写入。"""
from math import pi, sqrt, exp, isclose


def features(Ls, Cs, Rs):
    omega = 1/sqrt(Ls*Cs)
    q = omega*Ls/Rs
    if q <= 1/sqrt(2):
        raise ValueError("阻抗实部没有有限的内部最大点")
    fs = omega/(2*pi)
    fm = fs/sqrt(1-1/(2*q*q))
    fd = fs*sqrt(1-1/(4*q*q))
    return fs, q, fm, fd, 2*Ls/Rs


def zin(f, k, cp, *, ls=8.51e-6, cs=100e-12, rs=3.2, lr=8.5e-6, rr=5.0):
    w = 2*pi*f
    zs = rs + 1j*(w*ls - 1/(w*cs))
    z = rr + 1j*w*lr + (w*k)**2*lr*ls/zs
    return z/(1+1j*w*cp*z)


def local_peak(fs, k, cp):
    # 只取感知支路附近的一支峰，不在自谐振峰中择全局最大。
    def y(f):
        return zin(f,k,cp).real
    df = fs*0.10/2000
    freq = [fs*0.95+i*df for i in range(2001)]
    x = [y(f) for f in freq]
    maxima = [i for i in range(1,2000) if x[i-1] < x[i] > x[i+1]]
    if len(maxima) != 1:
        raise ValueError("峰数不是 1，请重新选频窗并识别分支")
    i = maxima[0]
    a, b = freq[i-1], freq[i+1]
    for _ in range(54):
        u, v = (2*a+b)/3, (a+2*b)/3
        if y(u)<y(v):
            a=u
        else:
            b=v
    return (a+b)/2


def bound(alpha, sample_dt, n, eta):
    """圆复白噪声，两正交分量每维方差为总噪声功率的一半。返回 Hz。"""
    assert alpha > 0 and sample_dt>0 and n>=2 and eta>0
    q=exp(-2*alpha*sample_dt)
    s0,s1,s2=[sum((i*sample_dt)**j*q**i for i in range(n)) for j in range(3)]
    var=1/(2*eta*(s2-s1**2/s0))
    alternative=((1-q)**3*(1-q**n))/(2*eta*sample_dt**2*(q*(1-q**n)**2-n**2*q**n*(1-q)**2))
    assert isclose(var,alternative,rel_tol=1e-8)
    floor=(1-q)**3/(2*eta*sample_dt**2*q)
    return sqrt(var)/(2*pi),sqrt(floor)/(2*pi)


if __name__=='__main__':
    fs,q,fm,fd,tau=features(8.51e-6,100e-12,3.2)
    print("f_s (Hz), Q, f_m (Hz), f_d (Hz), tau (s)",fs,q,fm,fd,tau)
    print("offsets (ppm)",(fm/fs-1)*1e6,(fd/fs-1)*1e6)
    recovered=sqrt(fd**2+1/(2*pi*tau)**2)
    assert isclose(fs,recovered,rel_tol=1e-12)
    for k in (0.03,0.06,0.10):
        for cp in (0,3e-12,22e-12):
            peak=local_peak(fs,k,cp)
            if cp==0:
                assert abs(peak-fm)<.02
            z=zin(peak,k,0)
            w=2*pi*peak
            res=z.real/((1-w*cp*z.imag)**2+(w*cp*z.real)**2)
            assert isclose(res,zin(peak,k,cp).real,rel_tol=1e-12)
            print(f"k={k:.2f}, Cp={cp*1e12:.0f} pF, f_m={peak:.2f} Hz, offset={(peak/fs-1)*1e6:.2f} ppm")
    for n in (20,50,100,200,500):
        print(f"N={n}, standard deviation bounds: finite window / infinite (Hz)",bound(1e4,2e-6,n,100))
    print("全部自检通过")
