"""《结构工艺案例》的独立复算。Python 3.8+，仅用标准库，无网络或外部文件操作。

前缀是文稿中的文献编号。输入来自相应表格、图中数字标注或正文。
MODEL 行是为阐明方法设定的算例，不是论文数据。所有时间拟合以小时为单位。
"""
from math import exp, expm1, sqrt, tan, radians, isclose, log
from statistics import mean, stdev


def extrapolate_last(times, qvals):
    """只用前三个点拟合 1/Q=a-b*exp(-ct)，第四点用于检验。"""
    assert times[0] == 0 and 0 < times[1] < times[2] < times[3]
    y0, y1, y2 = [1/q for q in qvals[:3]]
    target = (y1-y0)/(y2-y0)
    assert times[1]/times[2] < target < 1
    lo, hi = 0., 1.
    for _ in range(80):
        c = (lo + hi)/2
        r = expm1(-c*times[1])/expm1(-c*times[2])
        if r < target:
            lo = c
        else:
            hi = c
    b = (y1-y0)/(-expm1(-c*times[1]))
    a = y0 + b
    q_model = [1/(a-b*exp(-c*t)) for t in times]
    assert all(isclose(p, q, rel_tol=1e-10) for p, q in zip(q_model[:3], qvals[:3]))
    return a, b, c, q_model[-1], 100*(q_model[-1]/qvals[-1]-1)


def run():
    # BM14，表 2。图 7 组均值增幅另列，不能混用。
    f0, q0, f1, q1 = 140.9e6, 2510, 140.5e6, 10492
    print("BM14 Q ratio, fractional loss reduction, fQ before/after",
          q1/q0, 1-q0/q1, f0*q0, f1*q1)
    print("BM15 Q ratio, linewidths (Hz) assuming unchanged center",
          82690/42960, 5.79e6/42960, 5.79e6/82690)
    print("BM16 fQ (Hz)", 10e6*2e6, 20e6*1e6)
    print("BM16 residual at 120 K, loss and Q-equivalent",
          1/1.6e6-1/2.2e6, 1/(1/1.6e6-1/2.2e6))
    print("W148 recipe a-to-c, reduction percent and time ratio",
          100*(1-2.56/4.67), 4.67/2.56)
    # 对称侧壁每侧向内倾斜 0.5 度。单位微米。两电极侧壁均退让。
    h, wtop, gtop = 20., 4., 1.5
    shift = h*tan(radians(.5))
    wbot, gbot = wtop-2*shift, gtop+2*shift
    r_m = (wtop+wbot)/(2*wtop)
    r_f = sqrt((wtop**2+wbot**2)/2)/wtop
    r_eta = gtop/gbot
    print("MODEL lateral retreat per side, bottom width, bottom gap (um)",
          shift, wbot, gbot)
    print("MODEL frequency, transduction, motional resistance ratios",
          r_f, r_eta, r_m*r_f/r_eta**2)
    print("BM17 split residual Hz and relative percent",625-593,100*(625-593)/625)
    # BM18 表 1 和表 2 中电学测角与截面 SEM 读数。
    for idx, elec, sem in (
        (1, [77.64,77.04,77.58,78.36,76.92], [80.77,80.35,80.17,80.44,79.89]),
        (2, [76.03,75.82,75.29,77.56,76.15], [80.22,80.64,80.96,81.03,80.88])):
        delta = [x-y for x,y in zip(elec,sem)]
        assert all(v < 0 for v in delta)
        print("BM18 table, mean electrical/SEM, mean difference, sample SD of difference (deg)",
              idx, mean(elec), mean(sem), mean(delta), stdev(delta))
    print("BM19 devices and nominal chamber pressure in Pa",300+160,5e-3*100)
    # TCF 的独立估计，针对主文中 300 um x 4 um 的无初始应力理想基准梁。
    free_tcf = (-60+2.6)/2
    partial_sigma = .29493022/2*(300/4)**2/169e9
    print("MODEL free TCF (ppm/K), stress sensitivity (1/Pa), stress slope (Pa/K)",
          free_tcf, partial_sigma, (-52-free_tcf)*1e-6/partial_sigma)
    print("BM21 measured endpoint TCF (ppm/K), reduction percent with Si interlayer",
          (186.02-186.89)/186.89/90*1e6,100*(1-51.74/60.15))
    for h,sim,obs in [(100,59.28,51.74), (150,76.11,68.81), (200,121.56,109.56)]:
        print("BM21 solder um, absolute relative difference percent",
              h,100*abs(sim-obs)/obs)
    print("BM21 measured TCF magnitude ratio, 200/100 um",109.56/51.74)
    # BM22 表 4。末点不参与拟合，Q 偏差保留符号。
    t = [0.,111.5,229.,425.]
    rows = [(13048,2721,2201,2030), (16388,3200,2591,2403),
            (7710,2572,2202,2076), (7744,2535,2157,2029),
            (2072,1439,1320,1265), (2061,1407,1292,1242)]
    for label,q in zip(('H3','H4','M3','M4','L3','L4'),rows):
        print("BM22 held out",label,"a,b,c per h, prediction, error percent",
              *extrapolate_last(t,q))
    print("BM22 M4 retained fraction",2029/7744)
    print("BM22 M4 full fit per Table 7",*[1/(4.93e-4-3.64e-4*exp(-.0115*tj)) for tj in t])
    for tag,a,b,c in [
        ("short drive",1.369e-4,1.052e-4,3.35e-3),
        ("short sense",7.477e-4,1.802e-4,3.269e-3),
        ("long drive",1.513e-4,1.115e-4,2.159e-3),
        ("long sense",8.298e-4,7.393e-4,2.448e-3)]:
        print("BM23",tag,"Q(0), Q(inf), tau h, time for 95 percent approach in 1/Q",
              1/(a-b), 1/a, 1/c, log(20)/c)
    print("BM24 inferred pressure example from empirical calibration in Fig. 18 (Pa)",
          (1177/4259.5649)**(-1/1.10127))
    print("MODEL pressure conditioning at Q=0.9 Qint",1/(1-.9))
    print("All checks passed.")


if __name__ == "__main__":
    run()
