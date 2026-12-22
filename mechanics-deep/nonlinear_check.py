"""《非线性设计》独立复算。Python 3.8+，与 beam_check.py 放在同一目录。
仅用标准库和本目录的梁振型积分函数。全部计算用 SI 单位，不读写实验数据。
V 是每侧电极相对梁的理想恒定电位差，不是实验操作建议。驱动与调谐分开。
"""
from math import sqrt, pi, fsum, expm1, log1p, isclose, log10
from beam_check import mode, samples, zero


def model():
    E, rho, eps = 169e9, 2330., 8.8541878128e-12
    L, w, h, g = 300e-6, 4e-6, 20e-6, 1.5e-6
    temperature, kb, Q = 300., 1.380649e-23, 12000.
    z, phi = mode(1)
    shape = samples(phi)
    j2, j4, j6 = [fsum(s*r**n for r,s in shape) for n in (2,4,6)]
    dphi = fsum(s*p**2 for p,s in samples(lambda t:phi(t,1)))
    M = rho*w*h*L*j2
    K0 = E*h*w**3/12/L**3*z**4*j2
    K3 = E*h*w*dphi**2/(2*L**3)
    Ce = eps*h*L
    # 电极对贡献 k1 - B1 V²、k3 - B3 V²、k5 - B5 V²。
    b1, b3, b5 = 2*Ce*j2/g**3, 4*Ce*j4/g**5, 6*Ce*j6/g**7
    vstar = sqrt(K3/b3)
    v0 = sqrt(K0/b1)
    assert 0 < vstar < v0
    d = 1/(2*Q)
    print("MODEL J2 J4 J6", j2,j4,j6)
    print("MODEL K0 K3, B1 B3 B5, Vstar V0",K0,K3,b1,b3,b5,vstar,v0)
    print("MODEL Vstar ratio for gap +5%",1.05**2.5)
    print("MODEL fitted cubic fraction for gap +5% at old bias",1-1.05**(-5))
    for ratio in [0.,.8,.95,1.,1.05,1.2]:
        V = vstar*ratio
        k = K0-b1*V**2
        k3 = K3*(1-ratio**2)
        k5 = -b5*V**2
        nu = 3*k3/(8*k)
        chi = 5*k5/(16*k)
        freq = sqrt(k/M)/(2*pi)
        noise = sqrt(4*kb*temperature*Q/(k*2*pi*freq))
        if ratio == 1.:
            ac = (3*d/(sqrt(20)*abs(chi)))**.25
            shift = chi*ac**4
            dc = -sqrt(5)*d/2
        else:
            ac = sqrt(2*d/(sqrt(3)*abs(nu)))
            shift = nu*ac**2
            dc = (1 if nu>0 else -1)*sqrt(3)*d
            assert isclose(ac,(64/27)**.25/sqrt(Q*abs(k3/k)),rel_tol=1e-12)
        # 用归一化振幅平方 x=A²/g² 写出任意骨架曲线的两个尖点导数条件。
        def cusp(x,delta,detuning,zp,zpp):
            r = delta-detuning
            P1 = r*r+d*d-2*x*r*zp
            P2 = 2*x*zp*zp-2*(2*zp+x*zpp)*r
            return P1,P2
        xp = (ac/g)**2
        n = 2 if ratio==1. else 1
        p1,p2 = cusp(xp,dc,shift,n*shift/xp,n*(n-1)*shift/xp**2)
        assert abs(p1/d**2)<1e-10 and abs(xp*p2/d**2)<1e-10
        print("MODEL V/Vstar V K1 f_Hz nu_per_um2 chi_per_um4, Ac_nm, thermo_pm_rtHz, DR_dB_1Hz",
              ratio,V,k,freq,nu*1e-12,chi*1e-24,ac*1e9,noise*1e12,
              20*log10(ac/(sqrt(2)*noise)))
        if ratio != 1.:
            print("  quintic/cubic shift magnitude at cubic cusp",abs(chi*ac**2/nu))
            continue
        # 补偿点不截断静电间隙级数，仅投影其基波。此处仍忽略位移高次谐波。
        lam = Ce*V**2/(k*g**3)
        mech = 3*K3*g**2/(8*k)
        assert isclose(mech,lam*1.5*j4,rel_tol=1e-12)
        def exact(x):
            val = mech*x - lam*fsum(s*p**2*expm1(-1.5*log1p(-x*p**2))
                                    for p,s in shape)
            zp = mech - 1.5*lam*fsum(s*p**4/(1-x*p*p)**2.5 for p,s in shape)
            zpp = -3.75*lam*fsum(s*p**6/(1-x*p*p)**3.5 for p,s in shape)
            delta = val+x*zp**2/(2*zp+x*zpp)
            p1,p2 = cusp(x,delta,val,zp,zpp)
            return p1,p2,delta,val
        x = zero(lambda xx:exact(xx)[0],xp/4,4*xp)
        p1,p2,delta,val = exact(x)
        assert abs(p1/d**2)<1e-9 and abs(x*p2/d**2)<1e-9
        print("  full gap force fundamental Ac_nm, detuning_Hz, shift_Hz, relative difference percent",
              sqrt(x)*g*1e9,delta*freq,val*freq,100*(sqrt(x)*g/ac-1))
        # 正弦运动下直接对时间作周期积分，独立检查电场力基波系数。
        r = .2
        from math import cos
        numerical = fsum(s*cos(t)*((1-r*cos(t))**-2-(1+r*cos(t))**-2)
                         for t,s in samples(lambda t:t,0,2*pi))/pi
        assert isclose(numerical,4*r/(1-r*r)**1.5,rel_tol=1e-12)


def papers():
    print("Shape Ac and frequency ratios for the optimized beam, equal Q",
          sqrt(.0188/.0072),190.9/134.5)
    print("DETF DF reduction and side width ratios",
          1-.54/.76,(1+.76)/(1-.76),(1+.54)/(1-.54))
    print("DETF frequency std reduction, effective Q increase",1-183.2/470.3,2882/1646-1)
    print("Compensation difference dB, measured DR gain dB, SNR dB and ratio, resolution ratio",
          132.6-110.1,110.1-93.7,68.7-55.9,10**((68.7-55.9)/20),4.8/.88)
    print("Compensation sensitivity change, dimensionless",921/936-1)
    print("Three-to-one frequency check kHz, rate ratio",3*64.9,1.39/.68)
    f1,f2 = 107043,107049
    print("PT two-tone IM3 frequencies Hz",2*f1-f2,2*f2-f1)
    print("All checks passed.")


if __name__ == "__main__":
    model()
    papers()
