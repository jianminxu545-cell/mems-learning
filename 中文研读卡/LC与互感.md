# 无源 LC 与互感读出 · 正文研读卡

[全部方向](../中文研读卡索引.md)　·　[图式检索](../论文图式检索.html)　·　[综合检索](../综合检索.html)

本组 23 篇，按题录年份倒序。数字与结论按正文、图表或原式摘记。每条“借鉴”均为独立的设计建议、复算或核查提示。第一作者后列出期刊与年份，完整著录可从 DOI 回查。

## 按题查找

- [跟踪两侧过零点读出热敏电阻](#pmc12567767)　2025
- [喷墨线圈形变同时影响电阻与频谱](#pmc10934059)　2024
- [复合湿敏膜的分段频率响应](#pmc10343782)　2023
- [关断寄生电容进入三态反演](#pmc9025355)　2022
- [旋转轴承上的共形 LC 测温](#pmc9457534)　2022
- [柔性 LC 阵列的分区受压试验](#pmc8399622)　2021
- [单晶氧化镁压力传感器的跨温区增益](#pmc8512693)　2021
- [从线圈耦合的周期变化反演转速](#pmc8659841)　2021
- [悬空复合膜电容与微线圈的分步表征](#pmc8708556)　2021
- [压电谐振器的读出距离和温漂要分别校验](#pmc7349374)　2020
- [双频温度应变器件的温漂补偿](#pmc7823390)　2020
- [金属靶的尺寸影响 LC 接近灵敏度](#pmc6427309)　2019
- [重叠线圈与附加去耦环抑制串扰](#pmc6928736)　2019
- [陶瓷直接键合腔的回程误差](#pmc6111589)　2018
- [实部峰频与衰减频率的偏差方向相反](#pmc6187290)　2018
- [二硫化钼湿敏膜的温度适用范围](#pmc6308545)　2018
- [硅膜片和电镀铜线圈组成的压力节点](#pmc6189834)　2016
- [从阻抗相位读出高温腔内压力](#pmc4367320)　2015
- [用第二路谐振峰区分温度和压力](#pmc4541903)　2015
- [氮化铝陶瓷的高温介电漂移与读出损耗](#pmc4610433)　2015
- [氧化铝插入式压力节点的标定](#pmc4610600)　2015
- [埋置式 LTCC 压力传感器的温漂](#pmc4299066)　2014
- [多孔材料的含水率与无源谐振读出](#pmc3292119)　2010

<a id="pmc12567767"></a>

### 跟踪两侧过零点读出热敏电阻

**Implementation of an SS-Compensated LC-Thermistor Topology for Passive Wireless Temperature Sensing**  
Sis SA · Sensors (Basel) · 2025 · [DOI](https://doi.org/10.3390/s25206316) · [PMC12567767](https://pmc.ncbi.nlm.nih.gov/articles/PMC12567767/) · [图式与引文](../论文图式检索.html#PMC12567767) · 原索引 W323

- **方法**　两侧均采用串联补偿，扫频寻找输入阻抗虚部的三个零点，比较理想电路、射频模型与台架数据。
- **结果**　标称 10 Ω 负载的实物读数在室温附近约为 36–37 Ω。表 3 的次级电容偏差为 ±1% 时，两侧读数均值分别为 10.11 和 9.91 Ω。
- **借鉴**　先用固定电阻扫描次级电容，实测两支导数再选权重。等权平均仍有一阶残差，见《LC多通道读出与标定》。
- **回查**　式 (20)–(21)、(27)，表 3，图 9–11

<a id="pmc10934059"></a>

### 喷墨线圈形变同时影响电阻与频谱

**Inkjet-Printed Multiwalled Carbon Nanotube Dispersion as Wireless Passive Strain Sensor**  
Benchirouf A · Sensors (Basel) · 2024 · [DOI](https://doi.org/10.3390/s24051585) · [PMC10934059](https://pmc.ncbi.nlm.nih.gov/articles/PMC10934059/) · [图式与引文](../论文图式检索.html#PMC10934059)

- **方法**　喷印多壁碳纳米管平面线圈，改变匝数和内外径约束，比较接触电阻读出与无线耦合谱。
- **结果**　外径固定 30 mm 时，三、四、五匝线圈的电阻应变系数分别为 4.6、24.9、29。固定内径的另一组表现出不同的线性度。
- **借鉴**　无线链路还要用带宽或耦合谱重新标定，电阻应变系数不能直接换算成频移灵敏度。
- **回查**　图 9–11

<a id="pmc10343782"></a>

### 复合湿敏膜的分段频率响应

**GO/CNT-OH/Nafion Nanocomposite Humidity Sensor Based on the LC Wireless Method**  
Wang C · Nanomaterials (Basel) · 2023 · [DOI](https://doi.org/10.3390/nano13131925) · [PMC10343782](https://pmc.ncbi.nlm.nih.gov/articles/PMC10343782/) · [图式与引文](../论文图式检索.html#PMC10343782) · 原索引 W299

- **方法**　以氧化石墨烯、羟基化碳纳米管与 Nafion 作为湿敏材料，按 5%RH 步进记录 LC 频率。
- **结果**　30%RH 至 95%RH 内频率变化 35.6 MHz，整体约 547 kHz/%RH，高湿段可达 931 kHz/%RH。
- **借鉴**　将全量程平均斜率和局部最大斜率分列。高湿段若采用三次拟合，应同时给出残差曲线。
- **回查**　图 5、9

<a id="pmc9025355"></a>

### 关断寄生电容进入三态反演

**LC Passive Wireless Sensor System Based on Two Switches for Detection of Triple Parameters**  
Mustafa M · Sensors (Basel) · 2022 · [DOI](https://doi.org/10.3390/s22083024) · [PMC9025355](https://pmc.ncbi.nlm.nih.gov/articles/PMC9025355/) · [图式与引文](../论文图式检索.html#PMC9025355) · 原索引 W72

- **方法**　用两只机械开关切换三个电容的接入状态，通过 0.5 μH 平面线圈逐态测频。
- **结果**　实物在 6 mm 间距下按开关状态读出。第三态在三电容分别为 44.6、47、20 pF 时，最高读数约 21 MHz。
- **借鉴**　把频率换成等效电容再相减，保留关断开关的串联寄生。三态的采集周期限制了可测输入的变化速度。
- **回查**　式 (3)–(5)，图 6–8

<a id="pmc9457534"></a>

### 旋转轴承上的共形 LC 测温

**Wireless LC Conformal Temperature Sensor Based on Ag Film (9912-K FL) for Bearing Temperature Measurement**  
Li C · Nanomaterials (Basel) · 2022 · [DOI](https://doi.org/10.3390/nano12172899) · [PMC9457534](https://pmc.ncbi.nlm.nih.gov/articles/PMC9457534/) · [图式与引文](../论文图式检索.html#PMC9457534)

- **方法**　以银膜制成贴合轴承的 LC 节点，在多个转速下做温度扫描和重复测量。
- **结果**　20–270 ℃ 的五组重复测试外，作者另在 300 ℃ 保温 10 h 逐时读谱。转速升高时测温灵敏度略有增加。
- **借鉴**　把不同转速下的斜率和恒温时的漂移分开统计，再判断旋转状态能否沿用静态标定。
- **回查**　图 8–11、13

<a id="pmc8399622"></a>

### 柔性 LC 阵列的分区受压试验

**Flexible Wireless Passive LC Pressure Sensor with Design Methodology and Cost-Effective Preparation**  
Sun Z · Micromachines (Basel) · 2021 · [DOI](https://doi.org/10.3390/mi12080976) · [PMC8399622](https://pmc.ncbi.nlm.nih.gov/articles/PMC8399622/) · [图式与引文](../论文图式检索.html#PMC8399622) · 原索引 W256

- **方法**　将两个感压单元与单极天线配合，给其中一个单元加压，观察三处频率特征。
- **结果**　第二单元受压时对应频率由 340 降至 320 MHz，第一单元和天线的频率在该图中保持稳定。
- **借鉴**　增设整体弯曲的对照，检验线圈变形和单点受压是否可区分。
- **回查**　图 7

<a id="pmc8512693"></a>

### 单晶氧化镁压力传感器的跨温区增益

**An LC Wireless Passive Pressure Sensor Based on Single-Crystal MgO MEMS Processing Technique for High Temperature Applications**  
Jia P · Sensors (Basel) · 2021 · [DOI](https://doi.org/10.3390/s21196602) · [PMC8512693](https://pmc.ncbi.nlm.nih.gov/articles/PMC8512693/) · [图式与引文](../论文图式检索.html#PMC8512693) · 原索引 W275

- **方法**　在单晶 MgO 上加工 LC 压力器件，跨多个温度点比较压力响应曲线。
- **结果**　温度由 22 升至 900 ℃，压力灵敏度幅值由 14.52 增至 16.72 kHz/kPa。
- **借鉴**　即使能修正零点，灵敏度仍相差约 15%。应在高温端另取压力点检验斜率。
- **回查**　图 7–8

<a id="pmc8659841"></a>

### 从线圈耦合的周期变化反演转速

**Rotational Speed Measurement Based on LC Wireless Sensors**  
Zhou Y · Sensors (Basel) · 2021 · [DOI](https://doi.org/10.3390/s21238055) · [PMC8659841](https://pmc.ncbi.nlm.nih.gov/articles/PMC8659841/) · [图式与引文](../论文图式检索.html#PMC8659841)

- **方法**　将两个谐振回路调到同频，利用相对运动改变耦合，用同步检波读取包络周期。
- **结果**　两回路实测频率为 15.960 MHz，输出频率随转速的拟合斜率为 1.02 ± 0.006 Hz/rps。
- **借鉴**　将载频与包络频率分开报告，改变每转的耦合事件数后重新确定转速比例。
- **回查**　图 6、8–10

<a id="pmc8708556"></a>

### 悬空复合膜电容与微线圈的分步表征

**Fabrication of Suspended PMMA-Graphene Membrane for High Sensitivity LC-MEMS Pressure Sensor**  
Yusof N · Membranes (Basel) · 2021 · [DOI](https://doi.org/10.3390/membranes11120996) · [PMC8708556](https://pmc.ncbi.nlm.nih.gov/articles/PMC8708556/) · [图式与引文](../论文图式检索.html#PMC8708556)

- **方法**　将悬空 PMMA 与石墨烯复合膜和铝平面线圈配合，表征压力电容与微线圈参数。
- **结果**　制得的微线圈平均电阻和电感分别为 58.4 Ω 与 2.49 μH。作者按式 (4) 估算 78.76 MHz 时的 Q 约为 21。
- **借鉴**　先用线圈的交流损耗重算 Q，再以无线扫频的实测线宽判断加载损失，区分元件估算值与系统值。
- **回查**　式 (4)，图 8–10，表 2

<a id="pmc7349374"></a>

### 压电谐振器的读出距离和温漂要分别校验

**Technique and Circuit for Contactless Readout of Piezoelectric MEMS Resonator Sensors**  
Baù M · Sensors (Basel) · 2020 · [DOI](https://doi.org/10.3390/s20123483) · [PMC7349374](https://pmc.ncbi.nlm.nih.gov/articles/PMC7349374/) · [图式与引文](../论文图式检索.html#PMC7349374)

- **方法**　用耦合线圈非接触读取压电 MEMS 谐振器，分开测试距离变化、温度变化与附加质量的影响。
- **结果**　文中所扫距离内频率相对变化约 90 ppm，独立温度试验的线性拟合斜率约为 −41.6 ppm/℃。
- **借鉴**　做质量加载前用同一器件标定温漂，同时限制线圈位置变化，以免把环境扰动归入附加质量。
- **回查**　图 7–9、11–12

<a id="pmc7823390"></a>

### 双频温度应变器件的温漂补偿

**Wireless Passive LC Temperature and Strain Dual-Parameter Sensor**  
Wang Y · Micromachines (Basel) · 2020 · [DOI](https://doi.org/10.3390/mi12010034) · [PMC7823390](https://pmc.ncbi.nlm.nih.gov/articles/PMC7823390/) · [图式与引文](../论文图式检索.html#PMC7823390) · 原索引 W316

- **方法**　平板温敏电容和叉指应变电容共用电感，分别做应变试验与温度扫描。
- **结果**　25 ℃ 下应变支斜率约 100 Hz/με。温度扫描中同一支约 −56 kHz/℃，温度支约 −27.3 kHz/℃。
- **借鉴**　以 100 Hz/με 直接换算，1 ℃ 温差会引入约 −560 με 的表观应变。应先同时标定两支温漂。
- **回查**　式 (1)–(4)，图 4e、5e–f

<a id="pmc6427309"></a>

### 金属靶的尺寸影响 LC 接近灵敏度

**Passive Wireless LC Proximity Sensor Based on LTCC Technology**  
Ma M · Sensors (Basel) · 2019 · [DOI](https://doi.org/10.3390/s19051110) · [PMC6427309](https://pmc.ncbi.nlm.nih.gov/articles/PMC6427309/) · [图式与引文](../论文图式检索.html#PMC6427309) · 原索引 W264

- **方法**　用 LTCC 集成无源 LC 接近传感器，分别改变金属目标的距离、面积和厚度。
- **结果**　在 1–3 mm 范围作者给出 11.2 MHz/mm 的灵敏度。靶面积或厚度减小，灵敏度随之降低。
- **借鉴**　校准距离时固定材料和靶尺寸，另将传感线圈至读出线圈距离列为独立变量。
- **回查**　图 5–8

<a id="pmc6928736"></a>

### 重叠线圈与附加去耦环抑制串扰

**Implementation of Simultaneous Multi-Parameter Monitoring Based in LC-Type Passive Wireless Sensing with Partial Overlapping and Decoupling Coils**  
Sancho JI · Sensors (Basel) · 2019 · [DOI](https://doi.org/10.3390/s19235183) · [PMC6928736](https://pmc.ncbi.nlm.nih.gov/articles/PMC6928736/) · [图式与引文](../论文图式检索.html#PMC6928736) · 原索引 W320

- **方法**　调整矩形线圈重叠区，再用附加回路抵消剩余互感，逐一改变四个传感回路的电容。
- **结果**　在 20 mm 的读出距离，第三支电容从 150 增到 190 pF，频率由 43.60 降至 38.55 MHz，第一支由 53.67 变为 53.80 MHz。
- **借鉴**　两行数据对应的非目标与目标频移幅值比约 2.57%。逐路扫电容，才能检查整个串扰矩阵。
- **回查**　式 (5)–(8)，表 2，图 7

<a id="pmc6111589"></a>

### 陶瓷直接键合腔的回程误差

**A Ceramic Diffusion Bonding Method for Passive LC High-Temperature Pressure Sensor**  
Li C · Sensors (Basel) · 2018 · [DOI](https://doi.org/10.3390/s18082676) · [PMC6111589](https://pmc.ncbi.nlm.nih.gov/articles/PMC6111589/) · [图式与引文](../论文图式检索.html#PMC6111589) · 原索引 W332

- **方法**　通过氧化铝基片扩散键合形成敏感腔，制备无源 LC 样件并在高温下测压。
- **结果**　在 900 ℃、0–2.60 bar 范围，频率由约 27.25 降至 26.60 MHz，迟滞与重复性误差约为 9.3% 和 13%。
- **借鉴**　由端点复算约 −0.25 MHz/bar。要评价键合改进，还需长期保压后重复测量零点和循环误差。
- **回查**　图 8

<a id="pmc6187290"></a>

### 实部峰频与衰减频率的偏差方向相反

**Interrogation Techniques and Interface Circuits for Coil-Coupled Passive Sensors**  
Demori M · Micromachines (Basel) · 2018 · [DOI](https://doi.org/10.3390/mi9090449) · [PMC6187290](https://pmc.ncbi.nlm.nih.gov/articles/PMC6187290/) · [图式与引文](../论文图式检索.html#PMC6187290)

- **方法**　比较线圈耦合电容节点和压电谐振器的扫频实部峰值读出与关断后时域衰减读出。
- **结果**　电容节点在约 48 pF 补偿下，时域读数随距离变化的残差在约 17.6 mm 范围内小于 300 ppm；Q 为 91 时理想衰减频率的固有相对偏差约 15 ppm。
- **借鉴**　把距离引入的变化和估计量本身的系统偏差分别报告。复算步骤见《LC读出与估频推导》。
- **回查**　式 (5)、(8)，图 19、23

<a id="pmc6308545"></a>

### 二硫化钼湿敏膜的温度适用范围

**A MoS₂ Nanoflakes-Based LC Wireless Passive Humidity Sensor**  
Su S · Sensors (Basel) · 2018 · [DOI](https://doi.org/10.3390/s18124466) · [PMC6308545](https://pmc.ncbi.nlm.nih.gov/articles/PMC6308545/) · [图式与引文](../论文图式检索.html#PMC6308545) · 原索引 W295

- **方法**　采用 MoS₂ 纳米片制成 LC 湿度传感器，在多个固定湿度下改变温度。
- **结果**　10%RH 至 80%RH 时，15–40 ℃ 内温度影响较小。在 90%RH 下，超过 25 ℃ 后温度响应曲线明显变陡。
- **借鉴**　将高湿且高温的组合单列作校验点，若只用中湿数据标定，容易漏掉交叉响应。
- **回查**　图 8

<a id="pmc6189834"></a>

### 硅膜片和电镀铜线圈组成的压力节点

**Design and Manufacturing of a Passive Pressure Sensor Based on LC Resonance**  
Zheng C · Micromachines (Basel) · 2016 · [DOI](https://doi.org/10.3390/mi7050087) · [PMC6189834](https://pmc.ncbi.nlm.nih.gov/articles/PMC6189834/) · [图式与引文](../论文图式检索.html#PMC6189834)

- **方法**　通过体硅微加工、电镀和阳极键合集成可变电容与线圈，有限元将膜片挠度映射到电容。
- **结果**　5–100 kPa 量程内报告灵敏度 0.052 MHz/kPa。相对 27 ℃，140 ℃ 下灵敏度降低约 3.53%。
- **借鉴**　对温度变化下的每条压力曲线分别拟合斜率，避免用单一频率偏置代替灵敏度修正。
- **回查**　图 7–8

<a id="pmc4367320"></a>

### 从阻抗相位读出高温腔内压力

**Phase interrogation used for a wireless passive pressure sensor in an 800 °C high-temperature environment**  
Zhang H · Sensors (Basel) · 2015 · [DOI](https://doi.org/10.3390/s150202548) · [PMC4367320](https://pmc.ncbi.nlm.nih.gov/articles/PMC4367320/) · [图式与引文](../论文图式检索.html#PMC4367320) · 原索引 W259

- **方法**　将陶瓷 LC 节点放入高温环境，利用互感改变读出端阻抗相位，热平衡后再加载压力。
- **结果**　作者在 800 ℃ 保温 90 min 后做压力试验，报告灵敏度约 374 kHz/bar、迟滞误差 1.67%。
- **借鉴**　将恒压升温的基线漂移与恒温加载的频移分别作图，记录相位特征点的提取方法。
- **回查**　图 11、13–15，结果与结论

<a id="pmc4541903"></a>

### 用第二路谐振峰区分温度和压力

**A Wireless Passive LC Resonant Sensor Based on LTCC under High-Temperature/Pressure Environments**  
Qin L · Sensors (Basel) · 2015 · [DOI](https://doi.org/10.3390/s150716729) · [PMC4541903](https://pmc.ncbi.nlm.nih.gov/articles/PMC4541903/) · [图式与引文](../论文图式检索.html#PMC4541903) · 原索引 W331

- **方法**　以 DuPont 951 陶瓷构成 LC 压力结构，比较高温下薄膜力学特性与补偿前后的读出。
- **结果**　由测试结果推算，温度升至 400 ℃ 时弹性模量降至约 65 GPa。200 ℃ 时补偿结构出现可区分的温度与压力响应峰。
- **借鉴**　温漂可同时改变介电常数与膜片柔度。需检查斜率是否随温度改变，再选择截距修正或二维标定。
- **回查**　图 8–10

<a id="pmc4610433"></a>

### 氮化铝陶瓷的高温介电漂移与读出损耗

**High-Temperature Dielectric Properties of Aluminum Nitride Ceramic for Wireless Passive Sensing Applications**  
Liu J · Sensors (Basel) · 2015 · [DOI](https://doi.org/10.3390/s150922660) · [PMC4610433](https://pmc.ncbi.nlm.nih.gov/articles/PMC4610433/) · [图式与引文](../论文图式检索.html#PMC4610433) · 原索引 W311

- **方法**　以谐振节点跟踪氮化铝陶瓷的介电参数和品质因数随温度的变化。
- **结果**　从室温升至 600 ℃，相对介电常数由 9.21 增至 10.79，谐振器 Q 从 29.77 降至 3.61。
- **借鉴**　除校正电容温漂，还需在最热工况核验峰宽和可读距离。只按介电常数选材料会漏掉损耗。
- **回查**　图 9 与结论

<a id="pmc4610600"></a>

### 氧化铝插入式压力节点的标定

**An Insertable Passive LC Pressure Sensor Based on an Alumina Ceramic for In Situ Pressure Sensing in High-Temperature Environments**  
Xiong J · Sensors (Basel) · 2015 · [DOI](https://doi.org/10.3390/s150921844) · [PMC4610600](https://pmc.ncbi.nlm.nih.gov/articles/PMC4610600/) · [图式与引文](../论文图式检索.html#PMC4610600) · 原索引 W277

- **方法**　在氧化铝陶瓷上制备 LC 压力节点，在高温下循环改变压力，拟合频率与压力的关系。
- **结果**　800 ℃、0–2 bar 下，拟合截距为 26.75 MHz，斜率为 −0.225 MHz/bar，重复性与迟滞误差分别为 5.5% 和 6.2%。
- **借鉴**　用量程端点复算得到 0.45 MHz 的满量程变化。判断可用性时将它与循环误差及读出分辨率并列。
- **回查**　图 12

<a id="pmc4299066"></a>

### 埋置式 LTCC 压力传感器的温漂

**A high-performance LC wireless passive pressure sensor fabricated using low-temperature co-fired ceramic (LTCC) technology**  
Li C · Sensors (Basel) · 2014 · [DOI](https://doi.org/10.3390/s141223337) · [PMC4299066](https://pmc.ncbi.nlm.nih.gov/articles/PMC4299066/) · [图式与引文](../论文图式检索.html#PMC4299066) · 原索引 W333

- **方法**　用埋置结构保护 LC 元件，先在大气压下扫温，再考察压力变化时的频移。
- **结果**　室温至 600 ℃ 的平均温度斜率约 −0.75 kHz/℃。大气压至 60 bar 范围的压力响应幅值约 31 kHz/bar。
- **借鉴**　分开列出温度和压力试验的加载条件。只有两个斜率在同一工作点有效时，才能将温漂折算成压力误差。
- **回查**　图 2、7、9–10

<a id="pmc3292119"></a>

### 多孔材料的含水率与无源谐振读出

**Monitoring of water content in building materials using a wireless passive sensor**  
Stojanović G · Sensors (Basel) · 2010 · [DOI](https://doi.org/10.3390/s100504270) · [PMC3292119](https://pmc.ncbi.nlm.nih.gov/articles/PMC3292119/) · [图式与引文](../论文图式检索.html#PMC3292119)

- **方法**　在黏土砖和蒸压加气混凝土砌块中对照无源谐振读数与称重给出的吸水量。
- **结果**　室温下，蒸压加气混凝土砌块的吸水百分比从 1% 增至 59% 时，读数从 35.1 降至 31.8 MHz。
- **借鉴**　按干质量归一化标定，比较吸湿、脱湿两条路径。更换基材后需检查介电基线和滞后。
- **回查**　图 5–8
