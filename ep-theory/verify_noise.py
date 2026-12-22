"""《从噪声谱到实际检测限》复算脚本。Python 3.9 起，只用标准库。

不带参数复算文中示例。可选 --csv 读取一条等时间间隔、无缺样的测量记录。
所有计算在本地进行。程序只向标准输出打印结果，不覆盖原始数据。
"""
import argparse
import csv
import math
import random
import statistics


def near(x, y, tol=1e-10):
    if not abs(x-y) <= tol*max(1.0, abs(x), abs(y)):
        raise ArithmeticError(f"{x!r} vs {y!r}")


def allan(series, m, overlap=True):
    """等间隔序列、门时为 m 点。输出 Allan 偏差及实际参与计算的差分对个数。"""
    n = len(series)
    if not isinstance(m,int) or not 1 <= m <= n//2:
        raise ValueError("m 必须是正整数，至少需要 2m 个样本")
    # 先扣去共同常数，避免在较大的载频上累计前缀和。
    mean = math.fsum(series)/n
    sums = [0.0]
    for v in series:
        sums.append(sums[-1]+(v-mean))
    starts = range(0,n-2*m+1,1 if overlap else m)
    ss = math.fsum((sums[j+2*m]-2*sums[j+m]+sums[j])**2 for j in starts)
    pairs = len(starts)
    return math.sqrt(ss/(2*m*m*pairs)),pairs


def csv_report(args):
    if not args.gain or not math.isfinite(args.gain):
        raise ValueError("灵敏度必须为有限的非零实数")
    if args.jitter < 0 or not math.isfinite(args.jitter):
        raise ValueError("相对采样间隔容差应为有限非负数")
    with open(args.csv,encoding="utf-8-sig",newline="") as stream:
        rows = csv.DictReader(stream)
        if not rows.fieldnames or args.time not in rows.fieldnames or args.column not in rows.fieldnames:
            raise ValueError("未找到相应的时间列或测量列，请检查 CSV 表头")
        if args.time == args.column or len(set(rows.fieldnames)) != len(rows.fieldnames):
            raise ValueError("时间列和测量列须不同，请勿使用重名列")
        ts,signal = [],[]
        for line,row in enumerate(rows,2):
            try:
                t,x = float(row[args.time]),float(row[args.column])
                if not (math.isfinite(t) and math.isfinite(x)):
                    raise ValueError
            except (TypeError,ValueError) as exc:
                raise ValueError(f"第 {line} 行存在缺失值或无效数字") from exc
            ts.append(t)
            signal.append(x)
    n = len(ts)
    if n < 4:
        raise ValueError("至少需要 4 个实数样本")
    delta = [b-a for a,b in zip(ts,ts[1:])]
    dt = statistics.median(delta)
    if min(delta)<=0 or not math.isfinite(dt):
        raise ValueError("时间必须严格递增")
    jitter = max(abs(d/dt-1) for d in delta)
    if jitter > args.jitter:
        raise ValueError(f"最大相对间隔偏差 {jitter:.4g} 超过设定容差，先检查时间戳、缺样或分段数据")
    sizes = args.m
    if not sizes:
        sizes = []
        k = 1
        while k<=max(1,n//10):
            sizes.append(k)
            k *= 2
    if min(sizes)<1 or max(sizes)>n//2:
        raise ValueError("每个门时应满足 1 <= m <= 样本总数/2")
    print(f"# N={n}, dt={dt:.10g} s, 最大相对间隔偏差={jitter:.3g}, gain={args.gain:g}")
    print("# 已保留线性漂移。差分对数不等于统计独立样本数。")
    print("m,tau_s,pairs,blocks,allan_output,allan_input")
    for m in sizes:
        a,pairs = allan(signal,m,not args.nonoverlap)
        print(f"{m},{dt*m:.10g},{pairs},{n//m},{a:.10g},{a/abs(args.gain):.10g}")


def check_kernel():
    print("1  Allan 权函数、白噪声和门时边界")
    # Allan 方差积分，x=π f τ，三个无量纲积分分别对应 1、1/f、1/f²。
    n = 100000
    dx = math.pi/500
    for power, expected in ((2,math.pi/2),(3,2*math.log(2)),(4,2*math.pi/3)):
        v = math.fsum(2*math.sin(x)**4/x**power for x in ((i+0.5)*dx for i in range(n)))*dx
        # sin⁴ 在高频的平均值为 3/8，用于估计截断尾项。
        tail = 0.75/(power-1)/(n*dx)**(power-1)
        near(v+tail,expected,5e-6)
    lo,hi = 1.0,1.35
    for _ in range(60):
        x = (lo+hi)/2
        if math.tan(x)<2*x:
            lo = x
        else:
            hi = x
    peak = 2*x
    print(f"   核主峰 ωτ={peak:.8f}，fτ={peak/(2*math.pi):.8f}")
    f0,Q = 165e3,6500
    tc = Q/(math.pi*f0)
    print(f"   Si 悬臂 τc={1e3*tc:.5f} ms，2.33τc={2330*tc:.5f} ms")
    for bw in (130,100,1000):
        print(f"   PLL 带宽 {bw} Hz，2.33/ωPLL={2330/(2*math.pi*bw):.5f} ms")
    # 精确序列检查。线性漂移的重叠与不重叠实现应完全一致。
    for overlap in (True,False):
        for m in (1,2,7,31):
            val,k = allan([1e7+0.25*i for i in range(101)],m,overlap)
            near(val,m*0.25/math.sqrt(2))
            near(k,102-2*m if overlap else 101//m-1)
    near(allan([0,1,1,3,5,8],2)[0],math.sqrt((1.5**2+3**2+4.5**2)/6))
    dt,asd = 0.01,95.0
    rng = random.Random(2026)
    data = [rng.gauss(0,asd/math.sqrt(2*dt)) for _ in range(100000)]
    for m in (1,10,100):
        tau = m*dt
        measured,count = allan(data,m)
        expected = asd/math.sqrt(2*tau)
        near(measured,expected,0.08)
        print(f"   白噪声示例 τ={tau:g}s，理论 {expected:.5f} ng，合成 {measured:.5f} ng，差分对 {count}")


def resolution():
    print("2  振幅比与微流道质量测量")
    for r in (0.9,0):
        rel = 1e-3
        ar = 1.5
        a = ar*math.sqrt(2*rel**2*(1-r))/100
        print(f"   振幅相对误差相关系数 {r:.1f}，输入标准差 {a*1e6:.5f} μg")
    for name,f_khz,m_ng,sigma in (
            ("空腔二阶",893.287,17.1,3.09e-9),
            ("充水二阶",759.183,23.7,7.96e-9),
            ("充水一阶",126.393,113.0,7.82e-9)):
        mass_ag = 2*m_ng*sigma*1e9
        print(f"   {name} 频率 Allan 偏差 {f_khz*sigma*1e6:.6f} mHz，质量折算 {mass_ag:.5f} ag")
    # 1 fg=10^(-3) pg=10^(-6) ng。金与水的密度差为教学近似 18.3 g/cm³。
    mass_fg = 2*113*0.010/126393*1e6
    fshift = 21.2e-6*126393/(2*113)*1e3
    diameter = (6*21.2e-18/(math.pi*18300))**(1/3)*1e9
    print(f"   充水一阶 10 mHz 折算 {mass_fg:.5f} fg，21.2 fg 反算 {fshift:.5f} mHz，球径 {diameter:.4f} nm")
    near(2*23.7*7.96,377.304)


def pressure():
    print("3  LC 压力读取、温漂及平均")
    slope = 38
    print(f"   46 mbar 折合 {slope*46} Hz，1 mbar 折合 {slope} Hz")
    print(f"   320 次独立平均推算 {46/math.sqrt(320):.6f} mbar，25 s/次对应 {25*320} s")
    print(f"   2.7 kHz/℃ 折合 {2700/slope:.6f} mbar/℃，1 mbar 对应 {slope/2700:.6f} ℃")


def ringdown():
    print("4  复包络读出频率的方差下界，等权白噪声 I/Q")
    f0,Q,fs,n,snr = 13.56e6,100.0,1e7,100,100.0
    alpha = math.pi*f0/Q
    t = [i/fs for i in range(n)]
    weights = [math.exp(-2*alpha*v) for v in t]
    tc = sum(w*u for w,u in zip(weights,t))/sum(weights)
    moment = sum(w*(u-tc)**2 for w,u in zip(weights,t))
    sig = 1/(2*math.pi*math.sqrt(2*snr*moment))
    # Reindl 等式 (36) 的另一写法，分别计算后核对。
    q = math.exp(-2*alpha/fs)
    r = q**n
    exact = (1-r)*(1-q)**3*fs**2/(2*snr*(q*(1-r)**2-n*n*r*(1-q)**2))
    near(math.sqrt(exact)/(2*math.pi),sig)
    print(f"   无延迟 {sig:.5f} Hz，延后一衰减时间 {sig*math.e:.5f} Hz，FFT 频点间距 {fs/n:.1f} Hz")
    print(f"   相干平均 50 次后，不相关噪声标准差约为原先的 {1/math.sqrt(50):.6f}")


def enhancement():
    print("5  近简并响应与噪声")
    ratio = 1.01
    pf = ratio**2/(ratio**2-1)
    nef = (ratio**2+0.5)/(ratio**2-1)
    print(f"   D/E=1.01，PF={pf:.6f}，斜率增益 {math.sqrt(pf):.6f}，NEF={nef:.6f}")
    print(f"   PF 模型输入标准差比 1，NEF 模型输入标准差比 {math.sqrt(nef/pf):.6f}")
    print(f"   20000 次 / 192.01 s，平均一轮 {192.01e3/20000:.6f} ms")
    print(f"   压电测温 频差 Allan 偏差 {210919*5.33e-6:.6f} Hz，512 点平均时长 {512*0.05:.1f} s")
    print(f"   0.03 K 阶跃与噪声波动之比 {6.7/3.50:.6f} 和 {9.3/8.05:.6f}")
    near(512/(10241-1),0.05)
    near((1e-3)**(2/3),0.01)
    near((1e-3)**(-1/3),10)


def detection():
    print("6  单次单边检测，已知均值与标准差")
    norm = statistics.NormalDist()
    fa,miss,noise,gain = 0.05,0.05,0.4,250.0
    z1,z2 = norm.inv_cdf(1-fa),norm.inv_cdf(1-miss)
    threshold = z1*noise
    lod = (z1+z2)*noise/gain
    near(1-norm.cdf(threshold/noise),fa)
    near(norm.cdf((threshold-lod*gain)/noise),miss)
    print(f"   输出门槛 {threshold:.7f} Hz，输入门槛 {1e3*threshold/gain:.7f} fF")
    print(f"   检出率 95% 下检测限 {1e3*lod:.7f} fF，3σ 规则折算 {3e3*noise/gain:.7f} fF")
    print(f"   单边 3σ 门槛对 1000 个独立空白窗的至少一次误警概率 {1-norm.cdf(3)**1000:.8f}")


def main():
    parser = argparse.ArgumentParser(description="复算噪声与检测限示例，或按等间隔 CSV 计算 Allan 偏差")
    parser.add_argument("--csv", help="UTF-8 CSV 路径，逗号分隔，第一行为列名")
    parser.add_argument("--time",default="time_s",help="以秒为单位的时间列，默认 time_s")
    parser.add_argument("--column",default="f_Hz",help="输出观测量列，默认 f_Hz")
    parser.add_argument("--gain",type=float,default=1.0,help="局部斜率，单位为输出单位/输入单位")
    parser.add_argument("--m",nargs="+",type=int,help="以样本数表示的门时，支持多个整数")
    parser.add_argument("--nonoverlap",action="store_true",help="使用不重叠的分块均值")
    parser.add_argument("--jitter",type=float,default=0.001,help="时间间隔相对偏差的容差，默认 0.001")
    args = parser.parse_args()
    if args.csv:
        try:
            csv_report(args)
        except (OSError,ValueError,csv.Error) as exc:
            parser.error(str(exc))
    else:
        check_kernel()
        resolution()
        pressure()
        ringdown()
        enhancement()
        detection()
        print("全部检查通过。")


if __name__=="__main__":
    main()
