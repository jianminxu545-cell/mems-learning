# LC与无源传感 · 期刊与会议摘要补读

[返回阅读路线](../期刊与会议摘要补读.md) · [逐篇数据](摘要记录.jsonl)

本组共 63 篇，依据公开摘要整理。每条保留文献的第一作者、发表来源与 DOI。下方“借鉴”写的是本笔记的建议。标为仿真或理论的工作，不能直接当作芯片实测。

<a id="al001"></a>

### AL001　牺牲通道灌银制成三维 LC 瓶盖

**3D-printed microelectronics for integrated circuitry and passive wireless sensors**  
Sung-Yueh Wu 等 · 2015 · Microsystems &amp; Nanoengineering · [DOI](https://doi.org/10.1038/micronano.2015.13) · [公开题录](https://openalex.org/W2227388478)

- **方法**　以多喷头熔融沉积打印支撑与牺牲结构，去除牺牲材料后灌入含银颗粒的悬液，固化成嵌入式导线。
- **摘要结果**　原型 LC 回路在 0.53 GHz 谐振，另用智能瓶盖监测室温放置 36 h 的牛奶，测得相对频移 4.3%。
- **借鉴**　用等体积液体和恒温空白瓶作对照，同步测线圈直流电阻及谐振峰宽，排查灌银不连续和温漂。

<a id="al002"></a>

### AL002　特殊绕向降低同轴堆叠线圈互感

**Implementation of Multiparameter Monitoring by an LC-Type Passive Wireless Sensor Through Specific Winding Stacked Inductors**  
Lei Dong 等 · 2014 · IEEE Internet of Things Journal · [DOI](https://doi.org/10.1109/jiot.2014.2385798) · [公开题录](https://openalex.org/W2061567682)

- **方法**　按部分电感理论设计堆叠绕组，用多层 PCB 实现两路谐振回路，分别接温敏和压敏电容。
- **摘要结果**　仿真与样片均显示互感受抑，实测 −20 至 100 °C 的温度灵敏度约 41.67 kHz/°C，50–110 kPa 的压力灵敏度约 −133.33 kHz/kPa。
- **借鉴**　保持层距和外径相同，只改绕向并测互感，再分别扫描温度与压力，检查非目标峰的偏移。

<a id="al003"></a>

### AL003　高温共烧陶瓷自身介电变化用于测温

**Wireless Passive Temperature Sensor Realized on Multilayer HTCC Tapes for Harsh Environment**  
Qiulin Tan 等 · 2015 · Journal of Sensors · [DOI](https://doi.org/10.1155/2015/124058) · [公开题录](https://openalex.org/W2115167143)

- **方法**　层压烧结氧化铝基板，以丝印和后烧形成螺旋电感与平板电容，通过天线输入阻抗跟踪谐振。
- **摘要结果**　在 19–900 °C 的无线耦合实验中，温升使介电常数和电容升高、谐振频率下降，平均灵敏度幅值达 5.22 kHz/°C。
- **借鉴**　保留同片独立电容和线圈，随温度分别测介电常数及线圈损耗，检查峰展宽对测温精度的影响。

<a id="al004"></a>

### AL004　软木介电变化可转成 RFID 启动功率变化

**RFID-Based Wireless Passive Sensors Utilizing Cork Materials**  
Ricardo Gonçalves 等 · 2015 · IEEE Sensors Journal · [DOI](https://doi.org/10.1109/jsen.2015.2472980) · [公开题录](https://openalex.org/W1909578053)

- **方法**　比较天然与复合软木的介电各向异性和吸湿特性，并在软木上喷印共形 UHF 标签进行读写测试。
- **摘要结果**　印刷湿度标签实测读取距离超过 3 m，不同湿度条件下的启动功率变化超过 5 dB。
- **借鉴**　先固定标签与读写器的角度和距离，再按木纹方向分组测吸湿、脱湿曲线，分离极化失配与含水量变化。

<a id="al005"></a>

### AL005　对称双谐振回路分别读出压力和湿度

**Symmetric LC Circuit Configurations for Passive Wireless Multifunctional Sensors**  
Wen-Jun Deng 等 · 2019 · Journal of Microelectromechanical Systems · [DOI](https://doi.org/10.1109/jmems.2019.2901818) · [公开题录](https://openalex.org/W2921944058)

- **方法**　用对称 LC 网络分离两路谐振频率，以带金字塔微结构的 PDMS 和氧化石墨烯分别感压、感湿。
- **摘要结果**　原型实测压力灵敏度为 −48.5 kHz/mmHg，湿度灵敏度为 −67.7 kHz/%RH，作者报告两路独立响应。
- **借鉴**　把压力与湿度做成二维标定网格，测出两个峰对两项输入的四个偏导数，查找失去独立性的工作区。

<a id="al006"></a>

### AL006　并联谐振附近测相位可简化电容读出

**A Linear and High Sensitive Interfacing Scheme for Wireless Passive LC Sensors**  
Anish Babu 等 · 2016 · IEEE Sensors Journal · [DOI](https://doi.org/10.1109/jsen.2016.2614816) · [公开题录](https://openalex.org/W2528565074)

- **方法**　在并联谐振附近测激励电压与读出线圈电流的相位差，用相敏检波得到正切值并从读出侧校准。
- **摘要结果**　电容变化 ±5 pF 的原型试验中，相位灵敏度为 5.5°/pF，最差线性度指标为 0.52%，最大误差小于 0.67%。
- **借鉴**　逐档改变线圈间距及串联电阻，对比校准前后相位与相位正切的线性范围，区分角度灵敏度与电路输出增益。

<a id="al007"></a>

### AL007　氮化铝贴片兼作温敏元件和天线

**AlN-Based Ceramic Patch Antenna-Type Wireless Passive High-Temperature Sensor**  
Dan Yan 等 · 2017 · Micromachines · [DOI](https://doi.org/10.3390/mi8100301) · [公开题录](https://openalex.org/W2762216997)

- **方法**　用电磁仿真确定尺寸，在氮化铝陶瓷上厚膜烧制银钯贴片和地平面，以网络分析仪观察介电温漂。
- **摘要结果**　样件从 25 升至 700 °C 时谐振频率从 2.20 降至 2.13 GHz，摘要报告绝对灵敏度 104.77 kHz/°C。
- **借鉴**　由未舍入的多温点频率拟合灵敏度，另测贴片和地平面的热膨胀以辨别几何尺寸对频漂的贡献。

<a id="al008"></a>

### AL008　频域补偿提取金属腔内的测温峰

**Dielectrically-Loaded Cylindrical Resonator-Based Wireless Passive High-Temperature Sensor**  
Jijun Xiong 等 · 2016 · Sensors · [DOI](https://doi.org/10.3390/s16122037) · [公开题录](https://openalex.org/W2558921691)

- **方法**　以矩形孔耦合氧化铝介质谐振器，配合宽带缝隙天线读取反向散射，用频域补偿削弱金属腔背景。
- **摘要结果**　模型、仿真和实验共同验证方案，金属封闭环境中 27–800 °C 的实测峰位由 2.441 单调移至 2.291 GHz。
- **借鉴**　逐温点采集空腔谱，移动读出天线检查背景峰的位置变化，防止把腔模漂移误认成传感峰。
- **另查**　[原式与图号定位](../论文图式检索.html#PMC5191018)。中文结论据摘要整理。

<a id="al009"></a>

### AL009　低温共烧陶瓷回路用铁电电容测高温

**A Harsh Environment-Oriented Wireless Passive Temperature Sensor Realized by LTCC Technology**  
Qiulin Tan 等 · 2014 · Sensors · [DOI](https://doi.org/10.3390/s140304154) · [公开题录](https://openalex.org/W2049239484)

- **方法**　将温敏铁电陶瓷电容与平面螺旋电感连接，通过近场耦合提取外置天线阻抗中的谐振信息。
- **摘要结果**　样件从室温到 700 °C 做了三次测试，作者报告频率响应具有重复性，摘要未列出各轮偏差。
- **借鉴**　保留首轮升温曲线，分别计算次轮和第三轮相同温点的频差，检查预热是否改变后续标定。
- **另查**　[原式与图号定位](../论文图式检索.html#PMC4003936)。中文结论据摘要整理。

<a id="al011"></a>

### AL011　弯梁位移同步改变叉指和平板电容

**Parallel capacitive temperature micro‐sensor for passive wireless sensing applications**  
Qingying Ren 等 · 2016 · Electronics Letters · [DOI](https://doi.org/10.1049/el.2016.2140) · [公开题录](https://openalex.org/W2466891805)

- **方法**　用金属 MEMS 工艺制备带叉指端的级联弯梁，并联金属与多晶硅构成的平板电容，利用热致水平和垂直位移。
- **摘要结果**　0–100 °C 下实测平均电容灵敏度为 32.45 fF/°C，集成电感后 LC 传感器的频率灵敏度为 46.61 kHz/°C。
- **借鉴**　分别引出叉指和平板支路测电容斜率，确认两路热位移贡献同向，再用总电容与寄生电容复算无线频移。

<a id="al012"></a>

### AL012　以超声穿透导电复合材料读取谐振频率

**Wireless Passive Sensor Technology through Electrically Conductive Media over an Acoustic Channel**  
Thomas Schaechtle 等 · 2023 · Sensors · [DOI](https://doi.org/10.3390/s23042043) · [公开题录](https://openalex.org/W4320495906)

- **方法**　将壁两侧相对的机电换能器及声传播路径等效成电二端口，从反向散射中提取无源温敏谐振频率。
- **摘要结果**　通过 10 mm 厚碳纤维增强聚合物板的实验覆盖 −40 至 110 °C，摘要报告温度分辨率小于 1 mK。
- **借鉴**　先测相同壁厚下声通道的二端口参数，再改变换能器对准和粘接层厚度，确认频率估计噪声与温度分辨率的关系。

<a id="al013"></a>

### AL013　厚壁液压管用近油内线圈检测金属磨粒

**A Highly Sensitive In-Line Oil Wear Debris Sensor Based on Passive Wireless LC Sensing**  
P. Muthuvel 等 · 2020 · IEEE Sensors Journal · [DOI](https://doi.org/10.1109/jsen.2020.3036154) · [公开题录](https://openalex.org/W3096731325)

- **方法**　将无源内线圈靠近油流，外线圈在系统并联谐振频率激励，用相敏检波检测磨粒引起的电流相位变化。
- **摘要结果**　液压回路样机的内外径分别为 25.4 和 80 mm，实验可检出铁磁与非铁磁金属颗粒，输出也有助于区分两者。
- **借鉴**　以粒径和流速相同的两类金属颗粒作对照，记录相位脉冲极性与幅值，再改变颗粒离线圈的距离评估误判。

<a id="al014"></a>

### AL014　电阻分压微分读出弱耦合 LC 标签

**A Portable Device for Passive LC Sensors Readout With Low-Coupling Enhanced Sensitivity**  
Mitar Simić 等 · 2022 · IEEE Transactions on Instrumentation and Measurement · [DOI](https://doi.org/10.1109/tim.2022.3232089) · [公开题录](https://openalex.org/W4312267368)

- **方法**　把初级线圈与参考电阻组成分压器，在便携电路板上对电阻电压作数值微分以识别微弱谐振。
- **摘要结果**　在 1–10 MHz 内测试十个标签，与实验室阻抗分析仪相比，估计频率的相对差异低于 4%，并演示了多标签读取。
- **借鉴**　对同一条弱耦合扫描曲线改变差分步长和滤波宽度，比较电池及适配器供电下的假峰率。

<a id="al016"></a>

### AL016　单环天线读取叉指电容应变片

**Design and characterization of a passive wireless strain sensor**  
Yi Jia 等 · 2006 · Measurement Science and Technology · [DOI](https://doi.org/10.1088/0957-0233/17/11/002) · [公开题录](https://openalex.org/W1976166795)

- **方法**　将平面电感与叉指电容串联，在读端施加交流激励并从单环天线两端电压的频响确定传感器谐振点。
- **摘要结果**　制成的传感器和读出器在等应变悬臂梁上完成标定，摘要报告响应线性良好，未给出斜率数值。
- **借鉴**　将读出天线与传感器的距离及朝向保持不变再标定，与天线固定在台架时的结果对照，量化梁挠曲引起的耦合误差。

<a id="al017"></a>

### AL017　回入式腔与微带贴片集成测高温压力

**Highly Sensitive Reentrant Cavity-Microstrip Patch Antenna Integrated Wireless Passive Pressure Sensor for High Temperature Applications**  
Fei Lu 等 · 2017 · Journal of Sensors · [DOI](https://doi.org/10.1155/2017/3417562) · [公开题录](https://openalex.org/W2765692787)

- **方法**　以分布模型和集总电路优化回入式腔，采用氧化铝、银金属化及焊封制样，在密闭金属罐内用氮气加载。
- **摘要结果**　25 °C、最高 300 kPa 下实测平均灵敏度 981.8 kHz/kPa，在 25–300 °C、60–120 kPa 的另一组测试中最大值为 179.2 kHz/kPa。
- **借鉴**　按共同的压力区间重做各温度下的局部斜率，比较同口径数据后再制定温压查表步长。

<a id="al018"></a>

### AL018　柔性双膜开气道减小封闭空气反力

**Theoretical and Experimental Investigation of a Wireless Passive Pressure Sensor Based on Flexible Printed Circuit Board Technology**  
C.L. Zhang 等 · 2023 · IEEE Sensors Journal · [DOI](https://doi.org/10.1109/jsen.2023.3340213) · [公开题录](https://openalex.org/W4389664768)

- **方法**　在柔性印制电路上布置双面 PI–Cu–PI 夹层膜，开 1 mm 宽气道，并用多物理场模型优化形变。
- **摘要结果**　0–5 kPa 有线测试中频率由 35.4 降至 30.6 MHz，与模型接近，平均相对灵敏度为 −2.71%/kPa，无线读出为 −2.88%/kPa。
- **借鉴**　交替封闭和打开气道，在固定压力下再扫描读距，把空气弹簧造成的形变差异与读出耦合偏差分开。

<a id="al019"></a>

### AL019　双开口环减小旋转角度对测温峰的影响

**High-Linearity Wireless Passive Temperature Sensor Based on Metamaterial Structure with Rotation-Insensitive Distance-Based Warning Ability**  
Chenying Wang 等 · 2023 · Nanomaterials · [DOI](https://doi.org/10.3390/nano13172482) · [公开题录](https://openalex.org/W4386410262)

- **方法**　在氧化铝衬底中央布置方形金属双开口环，用外置天线跟踪介电常数随温度变化造成的谐振频移。
- **摘要结果**　25–135 °C 实测温度灵敏度为 205.22 kHz/°C，拟合 R² 为 0.995，作者报告频移对旋转角度不敏感。
- **借鉴**　在各温度点独立改变转角和轴向间距，分别统计频率误差与峰值衰减，检查是否存在虽不偏频却容易失读的方位。

<a id="al021"></a>

### AL021　陶瓷梁和质量块将振动转成 LC 信号

**A Wireless Passive Vibration Sensor Based on High‐Temperature Ceramic for Harsh Environment**  
Chen Li 等 · 2021 · Journal of Sensors · [DOI](https://doi.org/10.1155/2021/8875907) · [公开题录](https://openalex.org/W3121037436)

- **方法**　以键合实现陶瓷梁和质量块的三维集成，对加速度敏感的射频 LC 回路分别做高温力学仿真与台架测试。
- **摘要结果**　结构仿真覆盖 25–400 °C，样机的高温工作验证至 250 °C，摘要报告高温灵敏度约 0.989 mV/(m/s²)。
- **借鉴**　在相同振动频率和加速度下逐温点测增益，并用无振动对照记录电路温漂，再决定能否扩大实测温区。

<a id="al022"></a>

### AL022　封装滤膜影响密闭环境多参量监测

**Passive Wireless Hermetic Environment Monitoring System for Spray Painting Workshop**  
Li-Feng Wang 等 · 2016 · Sensors · [DOI](https://doi.org/10.3390/s16081207) · [公开题录](https://openalex.org/W2500146646)

- **方法**　通过电感耦合供能、反向散射和通道复用读取温湿压三路频率，比较喷涂环境用的三种封装滤膜。
- **摘要结果**　实验中阳极氧化铝膜与聚四氟乙烯复合膜综合表现最好，系统读取距离达 4 cm，并在喷涂车间玻璃壁上完成演示。
- **借鉴**　把滤膜污染前后的湿度阶跃时间与压力平衡时间列入封装试验，检查透气性下降是否改变动态标定。

<a id="al023"></a>

### AL023　共面电容边缘场实现非接触液位测量

**Design of a Noncontact Passive LC -Based Level Sensor With a Readout System**  
Ishita Bhar 等 · 2022 · IEEE Transactions on Instrumentation and Measurement · [DOI](https://doi.org/10.1109/tim.2022.3145353) · [公开题录](https://openalex.org/W4207081966)

- **方法**　用液面移动对共面电容边缘场的影响改变 LC 参数，以平面螺旋线圈和 LDC1000 实现远端读出。
- **摘要结果**　阻抗分析仪实验跟踪了谐振频率和输入阻抗实部，基于 LDC1000 的读出样机也验证了液位检测方案。
- **借鉴**　对同一液柱分别改变容器壁厚和介电材料，比较芯片输出对频率与阻抗实部的依赖，再选择标定变量。

<a id="al024"></a>

### AL024　磁阻调制天线回波用于深低温测压

**A Wireless Passive Pressure-Sensing Method for Cryogenic Applications Using Magnetoresistors**  
Ziqi Zhao 等 · 2024 · Sensors · [DOI](https://doi.org/10.3390/s24030717) · [公开题录](https://openalex.org/W4391133830)

- **方法**　用压力引起磁体与磁阻元件的相对位移，以电阻变化调制天线回波损耗，并用不同频段区分节点。
- **摘要结果**　样件压力灵敏度在 24 °C 实测为 4.3 dB/MPa，降至 −196 °C 后为 1.3 dB/MPa。
- **借鉴**　分别标定低温下磁阻与磁场的关系、压力与位移的关系，再检查天线失配对回波幅值斜率的影响。

<a id="al025"></a>

### AL025　牺牲层释放的 CMOS 电容压力标签

**A CMOS Pressure Sensor Tag Chip for Passive Wireless Applications**  
Fangming Deng 等 · 2015 · Sensors · [DOI](https://doi.org/10.3390/s150306872) · [公开题录](https://openalex.org/W2111871016)

- **方法**　用 0.18 μm CMOS 制作膜片并释放牺牲层形成间隙，将压力电容接入全数字锁相接口与射频整流电路。
- **摘要结果**　摘要报告 0–600 kPa 内电容灵敏度为 1.2 fF/kPa，标签总功耗为 3.2 μW，未逐项区分仿真与实测。
- **借鉴**　由满量程压力与电容斜率估算电容跨度，再除以接口有效码数求出每码电容增量，检查寄生电容对量程的影响。

<a id="al027"></a>

### AL027　掺锡氧化铟电极用于全陶瓷高温 LC

**All-Ceramic Passive Wireless Temperature Sensor Realized by Tin-Doped Indium Oxide (ITO) Electrodes for Harsh Environment Applications**  
Kavin Sivaneri Varadharajan Idhaiam 等 · 2022 · Sensors · [DOI](https://doi.org/10.3390/s22062165) · [公开题录](https://openalex.org/W4221138136)

- **方法**　在氧化铝上丝印掺锡氧化铟平板电容和电感，空气中以 1250 °C 烧结 4 h，结合电磁建模与热处理后显微检查。
- **摘要结果**　样件在空气中由 200 加热至 1200 °C 时，摘要报告品质因数从 36 增至 43，多次热处理后显微检查未见表面或截面缺陷。
- **借鉴**　同片设计四探针电阻条，随温度记录电极方阻和回路 Q，区分导电改善与陶瓷介电损耗变化。

<a id="al028"></a>

### AL028　纸基叉指 LC 的润湿频移与模型验证

**Optimization and design of bending‐insensitive paper‐based LC wireless passive sensors**  
Guoxuan Qin 等 · 2021 · Microwave and Optical Technology Letters · [DOI](https://doi.org/10.1002/mop.32968) · [公开题录](https://openalex.org/W3179150796)

- **方法**　把含叉指电容的纸基回路贴在包装内壁，建立电路与电磁模型，用外部读出线圈测试样件。
- **摘要结果**　模型与样件的频率差在 1 MHz 内，滴水后实测谐振频率从 102.441 降至 88.195 MHz，摘要未给出弯曲误差。
- **借鉴**　在不同弯曲半径下分别做干态和定量滴水试验，比较弯曲零漂与相同加水量引起的频移。

<a id="al029"></a>

### AL029　轮胎本体作电容并以天线相角读应变

**Passive wireless strain monitoring of a tire using capacitance and electromagnetic induction change**  
Ryosuke Matsuzaki 等 · 2005 · Advanced Composite Materials · [DOI](https://doi.org/10.1163/1568551053970663) · [公开题录](https://openalex.org/W1968523595)

- **方法**　将实际轮胎的一部分接入 LC 回路作为应变电容，通过外部天线与传感线圈的电磁耦合读取相角。
- **摘要结果**　拉伸实验表明轮胎形变引起的谐振变化能从天线相角读出，摘要所述验证限于拉伸试验。
- **借鉴**　在相同伸长率下单独改变天线到轮胎的距离，并记录卸载回程，区分磁耦合变化和橡胶迟滞。

<a id="al031"></a>

### AL031　零压谐振点固定激励实现电压测压

**A novel readout system for wireless passive pressure sensors**  
Huixin Zhang 等 · 2014 · Photonic Sensors · [DOI](https://doi.org/10.1007/s13320-013-0155-y) · [公开题录](https://openalex.org/W2132963571)

- **方法**　按机电模型设计高温共烧陶瓷传感器，把读出天线驱动频率固定在零压谐振点，将电容变化转成电压。
- **摘要结果**　作者用电压与电容测量系统测试读出电路，并在实际压力环境演示功能，摘要未给定压力误差数值。
- **借鉴**　先绘制固定激励下电压随电容的完整曲线，排查斜率换向区，再在变温后复测零压参考频率。

<a id="al032"></a>

### AL032　三同心环喷墨标签以多峰频移辨湿度

**An Inkjet Printed Chipless RFID Sensor for Wireless Humidity Monitoring**  
Michele Borgese 等 · 2017 · IEEE Sensors Journal · [DOI](https://doi.org/10.1109/jsen.2017.2712190) · [公开题录](https://openalex.org/W2623733730)

- **方法**　在涂层纸上喷印由三个同心环组成的阻抗表面单元，配金属背衬，在射频气候箱中标定三个谐振谷。
- **摘要结果**　相对湿度从 50% 变至 90% 时实测最大频移达 270 MHz，作者另以 10 个百分点的湿度间隔评估分类。
- **借鉴**　分别计算各谷的湿度斜率和重复性，留出一个峰作一致性校验，防止把最大单峰位移套用于全部频段。

<a id="al033"></a>

### AL033　固定电容兼作层间互连的 LC–C 压力计

**An Innovative LC-C Resonant Pressure Sensor Based on Capacitive Feedthroughs**  
Zhenxiang Bu 等 · 2021 · IEEE Sensors Journal · [DOI](https://doi.org/10.1109/jsen.2021.3095906) · [公开题录](https://openalex.org/W3182560588)

- **方法**　通过平面电感计算与双电容机电耦合仿真确定尺寸，用 MEMS 工艺制作含固定互连电容的压力敏感回路。
- **摘要结果**　在 5–100 kPa 内实测平均灵敏度大于 69.0 kHz/kPa，最大线性拟合误差小于 4.18%，大气环境下温漂为 2.7 kHz/°C。
- **借鉴**　将固定电容和敏感电容分别做成测试结构，扫描套刻偏差引起的分压变化，并分开拟合零点温漂和斜率温漂。

<a id="al034"></a>

### AL034　以压阻碳材料调制谐振回路损耗

**Design of a Wireless Passive Pressure Measurement System Using Piezoresistive Materials**  
Ishita Bhar 等 · 2022 · IEEE Sensors Journal · [DOI](https://doi.org/10.1109/jsen.2022.3209065) · [公开题录](https://openalex.org/W4309235136)

- **方法**　将 Velostat 薄膜和导电碳泡沫分别作为 LCR 回路可变电阻，用读出线圈及阻抗分析仪测压。
- **摘要结果**　两种材料均单独完成实验，压力引起的电阻变化会同时改变输入阻抗、品质因数及谐振频率。
- **借鉴**　在相同接触面积和预压条件下比较两种材料的峰宽、峰高和频率响应，选取回差最小的读出量。

<a id="al035"></a>

### AL035　减小基底寄生电容对 LC 气敏读数的影响

**A Novel-Structure LC Resonant Passive Wireless Sensor for NO2 Sensing**  
Zhiyang Liu 等 · 2023 · Chemosensors · [DOI](https://doi.org/10.3390/chemosensors11070359) · [公开题录](https://openalex.org/W4382134663)

- **方法**　优化传感和读出天线，结合刻蚀、溅射及 ZnO 纳米线制成减弱基底电容干扰的 NO₂ 传感器。
- **摘要结果**　样件测试报告 NO₂ 检出限为 0.5 ppm，在 180 °C 下响应稳定，作者指出基底电容变化对待测参数影响很小。
- **借鉴**　用相同天线制作无敏感层的空白样件，换用不同介电常数基底测试热漂，再与气体引起的响应比较。

<a id="al036"></a>

### AL036　裂解温度影响复合陶瓷叉指电容损耗

**Development and Performance Study of a Wireless Passive Temperature Sensor Based on Polymer-Derived Ceramic Composites-PZT Thin Film**  
Guangzhou Sui 等 · 2025 · IEEE Sensors Journal · [DOI](https://doi.org/10.1109/jsen.2025.3541133) · [公开题录](https://openalex.org/W4407690520)

- **方法**　以电磁仿真设计叉指和电感，将含 PZT 粉末的聚合物先驱体填入电极间，经交联和裂解形成敏感膜。
- **摘要结果**　样件中 800 °C 裂解的薄膜器件 Q 最高，测温时从室温升到 825 °C，谐振频率约由 5.6 MHz 降至 4.8 MHz。
- **借鉴**　用端点频差除以温差核对摘要列出的 −0.439 kHz/°C，二者不相符，复用前需查明拟合区间和频率单位。

<a id="al037"></a>

### AL037　致密氧化铝包覆钼环兼顾感温与防氧化

**Passive wireless sensors fabricated by spark plasma sintering for ultra-high temperature measurements**  
Lei Yang 等 · 2020 · Smart Materials and Structures · [DOI](https://doi.org/10.1088/1361-665x/aba175) · [公开题录](https://openalex.org/W3038510714)

- **方法**　用化学刻蚀形成钼开口环，在掺少量 MgO 的氧化铝中放电等离子烧结，使包覆层兼作温敏介质。
- **摘要结果**　高温测量系统验证了样件可测至 1200 °C，摘要未给出在该温度下的连续工作时长。
- **借鉴**　做不同致密度的同材包覆样件，保温前后比较截面孔隙、钼环电阻和谐振峰宽，检查氧渗透。

<a id="al038"></a>

### AL038　陶瓷三回路传感器需预留峰间距

**Modeling, simulation and coupling experiment for integrated passive wireless multi-parameters ceramic sensor**  
Tanyong Wei 等 · 2016 · Sensor Review · [DOI](https://doi.org/10.1108/sr-03-2015-0045) · [公开题录](https://openalex.org/W2242640571)

- **方法**　为温度、压力和加速度分别设计 LC 敏感结构，结合力学仿真与电路分析安排三个谐振单元的位置。
- **摘要结果**　仿真和耦合实验支持多路信号分离的可行性，摘要未报告三参量同时加载时的交叉误差。
- **借鉴**　以每路最大频移加半功率峰宽划定频率占用区，在温度、压力和加速度组合极值下检查相邻峰是否交叠。

<a id="al039"></a>

### AL039　隔热层厚度变化引起的读距误差补偿

**A Distance Compensated Approach Used in Wireless Passive Pressure Sensor Readout System for High Temperature Application**  
Yingping Hong 等 · 2015 · Journal of Sensors · [DOI](https://doi.org/10.1155/2016/5923825) · [公开题录](https://openalex.org/W2226271122)

- **方法**　将高温共烧陶瓷测压回路与外部线圈隔热分置，考虑距离相关的漏感和寄生量，利用多个提取频率之间的关系补偿。
- **摘要结果**　样机实验中，距离补偿后的读出结果与参考阻抗分析仪一致性较好，摘要未报告最大残差。
- **借鉴**　用相同厚度的空气间隔和隔热板分别标定，再改变厚度，区分几何距离变化和隔热材料介电常数的影响。

<a id="al041"></a>

### AL041　共用螺旋电感的双点力传感存在串扰

**A Wireless Inductive-Capacitive Resonant Circuit Sensor Array for Force Monitoring**  
Andrew J. DeRouin 等 · 2013 · Journal of Sensor Technology · [DOI](https://doi.org/10.4236/jst.2013.33011) · [公开题录](https://openalex.org/W2025772631)

- **方法**　用一个平面螺旋电感接两个平板电容形成双峰，分别对两处施力，并将电路仿真与解耦算法用于分析。
- **摘要结果**　实测单点加载除显著移动对应谐振峰外，也使另一峰小幅偏移，作者将串扰归因于两个电容共用电感。
- **借鉴**　对两处逐一加载得到双峰位移的响应矩阵，再用双点同时受力的数据检查反演误差是否随载荷上升。

<a id="al042"></a>

### AL042　扫频源最小步进与谐振分辨率不同

**Design of linear sweep source based on DDS used in readout system for wireless passive pressure sensor**  
Yingping Hong 等 · 2014 · Photonic Sensors · [DOI](https://doi.org/10.1007/s13320-014-0212-1) · [公开题录](https://openalex.org/W1974383644)

- **方法**　用直接数字频率合成器及配套时序控制实现互感式压力传感扫频读出，改变步进和扫频范围进行试验。
- **摘要结果**　在 1–100 MHz 的扫频实验中，作者报告最小频率步进 1 kHz，能够分辨的谐振频率变化为 6 kHz。
- **借鉴**　以已知频差的标准回路检验寻峰算法，分别缩小频率步进和延长驻留时间，识别分辨率受限环节。

<a id="al043"></a>

### AL043　多栅互补开口环温压传感需分段标定

**Design of Wireless Passive Multi-Grid CSRR-SIW Sensor for Temperature and Pressure Monitoring**  
Jian Ming Jiang 等 · 2026 · Applied Sciences · [DOI](https://doi.org/10.3390/app16020803) · [公开题录](https://openalex.org/W7123897513)

- **方法**　在高温共烧陶瓷上组合多栅互补开口环与基片集成波导，经电磁仿真设计后制样测量反射响应。
- **摘要结果**　25–475 °C 与 475–1200 °C 两段实测温度灵敏度分别为 199.33 和 379.75 kHz/°C，800 °C 时压力灵敏度为 235.5 kHz/kPa。
- **借鉴**　在 475 °C 附近加密温度点并检查分段曲线连续性，在各温段内另做压力扫描，避免跨温区沿用单一压敏斜率。

<a id="al044"></a>

### AL044　高温旋转信号的无线包络解调

**Wireless Passive High‐Temperature Sensor Readout System for Rotational‐Speed Measurement**  
Yingping Hong 等 · 2021 · Journal of Sensors · [DOI](https://doi.org/10.1155/2021/6656527) · [公开题录](https://openalex.org/W3209828298)

- **方法**　将变频源、读出天线及射频解调电路组合，利用单边带解调中的包络检测提取无源转速传感信号。
- **摘要结果**　在最高温度达 700 °C 的实验平台上，作者报告传感器输出信号的解调误差低于 0.12%，摘要未列完整转速范围。
- **借鉴**　由最高转速和每圈经过读头的次数估算包络频率，用调制信号源逐档检查检波带宽与过零计时偏差。

<a id="al045"></a>

### AL045　感应供能继电器切换两路 LC 电容

**An LC Passive Wireless Multifunctional Sensor Using a Relay Switch**  
Lei Dong 等 · 2016 · IEEE Sensors Journal · [DOI](https://doi.org/10.1109/jsen.2016.2550537) · [公开题录](https://openalex.org/W2328419049)

- **方法**　由读出线圈耦合产生的电压触发继电器，使湿敏电容和压敏电容先后接入同一 PCB 电感。
- **摘要结果**　从实测谐振频率反推的湿敏电容灵敏度为 277.1 fF/%RH，压敏电容灵敏度为 38.3 fF/kPa。
- **借鉴**　在最远读距处记录继电器吸合与释放阈值，按触点稳定时间安排两次读频，检查切换瞬态造成的偏差。

<a id="al046"></a>

### AL046　陶瓷贴片远距离测温灵敏度随读距改变

**Wireless Passive Ceramic Sensor for Far-Field Temperature Measurement at High Temperatures**  
Kevin M. Tennant 等 · 2024 · Sensors · [DOI](https://doi.org/10.3390/s24051407) · [公开题录](https://openalex.org/W4392045307)

- **方法**　经电磁仿真后分别丝印银和掺锡氧化铟贴片，以宽带缝隙天线在多个距离测量散射参数。
- **摘要结果**　银样件测试至 600 °C，氧化物样件测试至 1000 °C，50–1000 °C 范围内报告的平均灵敏度为 22–62 kHz/°C，读距增至 0.75 m 时降低。
- **借鉴**　每个读距都在相同温度序列下采集空背景和带传感器的频谱，核查远距离斜率下降是否与峰位拟合偏差有关。

<a id="al047"></a>

### AL047　相位差扫频读出陶瓷 LC 压力传感器

**A Phase Readout Method for Wireless Passive Sensor Used in Pressure Measurement System**  
Yingping Hong 等 · 2015 · Chinese Journal of Electronics · [DOI](https://doi.org/10.1049/cje.2015.10.007) · [公开题录](https://openalex.org/W2317224748)

- **方法**　建立互感耦合相位差读出模型，在压力台上用模块化硬件读取 96% 氧化铝衬底的 LC 器件。
- **摘要结果**　读出系统实测扫频范围 1–100 MHz，频率分辨率 0.006 MHz，传感器在 1–2 bar 的灵敏度约 0.225 MHz/bar。
- **借鉴**　以频率分辨率除以局部压力斜率，可估算约 0.027 bar 的读频等效压力增量，再用重复加载评估实际分辨率。

<a id="al048"></a>

### AL048　可编程激励配合包络谷值读出 LC 峰位

**A Miniaturised Device with Programmable Excitation Signal for the Inductive Coupling with LC Circuits and Sensors**  
Christoph Lehmann 等 · 2026 · Chips · [DOI](https://doi.org/10.3390/chips5020016) · [公开题录](https://openalex.org/W7165569489)

- **方法**　用微控制器调节读出线圈的激励频率和幅度，对整流包络寻找电压最小值以跟踪传感电容变化。
- **摘要结果**　与实验室阻抗分析仪对照，样机能跟踪电容改变产生的频移，线圈轴向间距测试至 25 mm 时仍有可辨认的电压谷。
- **借鉴**　固定标签电容，按读距扫描激励幅度，检查整流门限和饱和区是否使包络谷值偏离参考谐振点。

<a id="al049"></a>

### AL049　多孔介质与铁氧体协同调节电感电容

**High-sensitivity LC wireless passive flexible pressure sensor based on anisotropically distributed nmFe with dual-sensitivity mechanism**  
Hangliang Ren 等 · 2025 · Measurement Science and Technology · [DOI](https://doi.org/10.1088/1361-6501/ae2e2b) · [公开题录](https://openalex.org/W4417442413)

- **方法**　以含定向纳米铁颗粒的多孔 PDMS 改变介电常数，同时让压力改变铁氧体膜与 LC 回路的间距。
- **摘要结果**　摘要给出 0–10 kPa 范围内灵敏度 434.64 kHz/kPa、信号品质因数 30，未逐项区分仿真与实测。
- **借鉴**　分别固定磁膜间距和介质厚度，测出电感与电容的相对变化，验证两项频移贡献是否同号叠加。

<a id="al050"></a>

### AL050　氧化锌与 MXene 复合层呈双区湿敏响应

**Inkjet-printed wireless passive humidity sensor with ultrahigh sensitivity using ZnO/Ti₃C₂T x MXene nanocomposite**  
Sun Li 等 · 2026 · Measurement Science and Technology · [DOI](https://doi.org/10.1088/1361-6501/ae309d) · [公开题录](https://openalex.org/W7118847426)

- **方法**　将水热制备的 ZnO/MXene 复合材料与 PET 上的喷墨印刷 LC 电路结合，以湿敏介电变化调制谐振频率。
- **摘要结果**　作者报告样件在 10%–60% RH 与 60%–95% RH 两段的灵敏度分别为 138 和 2734 kHz/%RH，并观察了 15 天稳定性。
- **借鉴**　在 60% RH 附近加密升湿与降湿点，比较两段拟合交点和回差，检查高湿时峰宽增大是否影响寻峰。

<a id="al055"></a>

### AL055　激光辅助干法印刷银线圈与叉指电容

**Fine-Feature Additively Dry Printed Passive Wireless Sensor Tag**  
Zabihollah Ahmadi 等 · 2023 · IMAPSource Proceedings · [DOI](https://doi.org/10.4071/001c.90770) · [公开题录](https://openalex.org/W4392254882)

- **方法**　在聚酰亚胺衬底上用激光辅助增材干法印刷形成银迹线，将平面电感和叉指电容组成无源回路。
- **摘要结果**　样件采用约 2 μm 厚银层，印出 34 匝线圈和 69 齿叉指电容，标称线宽和线距均为 152.4 μm，摘要未给出读距。
- **借鉴**　在细线圈内外圈分别测线宽与片电阻，用截面实测值估算串联损耗，再核对读出振荡器的起振裕量。

<a id="al057"></a>

### AL057　单个铂质 LC 回路以幅值和频率区分温压

**A Novel Temperature and Pressure Measuring Scheme Based on LC Sensor for Ultra-High Temperature Environment**  
Guangjin Zhang 等 · 2019 · IEEE Access · [DOI](https://doi.org/10.1109/access.2019.2938834) · [公开题录](https://openalex.org/W2971697670)

- **方法**　在高温共烧陶瓷上印刷铂线圈和四个平板电容，从 S₁₁ 谐振处幅值估温，再结合频率反算压力。
- **摘要结果**　25–1200 °C 实测幅值温度灵敏度为 0.009 dB/°C，1200 °C、50–300 kPa 下最大压力灵敏度为 23.735 kHz/kPa。
- **借鉴**　在各温度点单独改变线圈间距，测出耦合造成的幅值误差，再用温度斜率换算其对压力补偿的影响。

<a id="al058"></a>

### AL058　弯曲与吸湿会使柔性 LC 峰位反向变化

**Experimental Study of the Bending Effect on LC Wireless HumiditySensors Fabricated on Flexible PET Substrates**  
Wen-Jun Deng 等 · 2018 · Journal of Microelectromechanical Systems · [DOI](https://doi.org/10.1109/jmems.2018.2856912) · [公开题录](https://openalex.org/W2883264255)

- **方法**　将氧化石墨烯湿敏层与丝印叉指集成在 PET 上，用弯曲后的投影面积与初始面积之比表征形变。
- **摘要结果**　实测湿度灵敏度为 −136.1 kHz/%RH，投影面积比从 1 降至 0.6 时谐振频率反而上升，作者归因于电容和电感同时减小。
- **借鉴**　用不同曲率下的干态频率作基线，在恒湿条件测出弯曲频移，再除以湿度斜率估计等效湿度误差。

<a id="al059"></a>

### AL059　激励停止后的自由衰减可用于无线读频

**Optimal Excitation and Readout of Resonators Used as Wireless Passive Sensors**  
Leonhard Michael Reindl 等 · 2024 · Sensors · [DOI](https://doi.org/10.3390/s24041323) · [公开题录](https://openalex.org/W4391928088)

- **方法**　对连接天线的无源谐振器建立解析与数值模型，比较不同激励波形下的建立过程和关断后的衰减。
- **摘要结果**　模型解释了外部激励结束后为何仍能观测到固有频率的指数衰减振荡，并用于选择激励时长与带宽，摘要未述样机测试。
- **借鉴**　按实测包络衰减常数设置发射关断到接收开窗的延时，比较不同开窗位置下的残余直通信号与拟频方差。

<a id="al061"></a>

### AL061　定向磁场固化形成两段压缩灵敏度

**High-sensitivity flexible wireless passive LC pressure sensor enabled by a magnetic field-induced ciliary microstructure**  
Hongda Ren 等 · 2026 · Smart Materials and Structures · [DOI](https://doi.org/10.1088/1361-665x/ae7784) · [公开题录](https://openalex.org/W7163335023)

- **方法**　在掺铁粉 PDMS 固化时施加定向磁场，使颗粒呈链状排列并形成可逐级压缩的纤毛状介质微结构。
- **摘要结果**　作者报告 0–20 kPa 与 20–200 kPa 两段灵敏度分别为 2824 和 76.6 kHz/kPa，无线测试所得 Q 可达 55。
- **借鉴**　在 20 kPa 两侧同步记录压力、位移与电容，观察纤毛压实点是否与斜率转折重合，并核查卸载恢复。

<a id="al063"></a>

### AL063　双极化天线以光控开关区分回波

**Wireless interrogation of passive antenna sensors**  
Srikar Deshmukh 等 · 2010 · Measurement Science and Technology · [DOI](https://doi.org/10.1088/0957-0233/21/3/035201) · [公开题录](https://openalex.org/W2003471585)

- **方法**　用喇叭天线发射线性调频微波，在传感节点配置光控开关，处理反向散射信号以辨认两个极化方向的谐振。
- **摘要结果**　作者实验验证了双频天线传感器的远程读取，最大询问距离由功率预算模型估算，摘要未给出实测极限。
- **借鉴**　在金属背景前分别采集光控开关开、关时的回波，检查两种极化的频率估计是否都能抑制静态杂波。

<a id="al064"></a>

### AL064　仅拉伸压阻接地层即可调制反射幅值

**Chipless Wireless Strain Sensor Based on Stretchable Piezoresistive Materials**  
Sandra Rodini 等 · 2023 · IEEE Sensors Journal · [DOI](https://doi.org/10.1109/jsen.2023.3327420) · [公开题录](https://openalex.org/W4388268114)

- **方法**　以可拉伸压阻片作为地平面，固定上方超表面的几何形状，用传输线模型分析表面电阻对谐振反射的影响。
- **摘要结果**　在 7.39 GHz 工作的样件经多次拉伸实验，作者估计灵敏度为 0.5 dB/% 应变。
- **借鉴**　加入同材质的四探针电阻测量，边拉伸边记录片阻与反射幅度，核实读数是否受接地层到超表面间隙变化影响。

<a id="al065"></a>

### AL065　毫米波无芯片标签仅测幅值即可读压力

**Wireless mm-Wave Chipless Pressure Sensor**  
Sandra Rodini 等 · 2024 · IEEE Transactions on Microwave Theory and Techniques · [DOI](https://doi.org/10.1109/tmtt.2023.3347473) · [公开题录](https://openalex.org/W4390576815)

- **方法**　在带地平面的超薄频率选择表面上封装介质覆盖层，以集总模型和全波仿真分析压力引起的等效介电变化。
- **摘要结果**　Ka 波段样件用双喇叭天线和网络分析仪测试，天线距标签最远 64 cm，支持同极化或交叉极化幅值读出，无需背景相减。
- **借鉴**　保持压力不变，分别改变目标倾角和反射背景，比较两种极化下的峰位误差及最小可辨频移。

<a id="al066"></a>

### AL066　非厄米双频无反射条件用于远程测阻测容

**Ultrarobust Wireless Interrogation for Sensors and Transducers: A Non-Hermitian Telemetry Technique**  
Minye Yang 等 · 2021 · IEEE Transactions on Instrumentation and Measurement · [DOI](https://doi.org/10.1109/tim.2021.3107057) · [公开题录](https://openalex.org/W3193384027)

- **方法**　由有源读出器与无源敏感端构成 PT 对称射频系统，分别调节负阻抗变换器和变容器件以识别双频无反射状态。
- **摘要结果**　理论与实验表明可由读端调节量查询传感端等效电阻或电容，线圈距离及对准变化下读数仍较稳定。
- **借鉴**　在保持传感电阻不变时独立扫描轴向间距与横向偏移，记录双频反射谷和负阻调节量，另测接近自激时的噪声。

<a id="al067"></a>

### AL067　双层矩形线圈的提离距离影响测力灵敏度

**Wheel-Rail Force Measurement Based on Wireless LC Resonance Sensing**  
Changrong Yang 等 · 2023 · IEEE Sensors Journal · [DOI](https://doi.org/10.1109/jsen.2023.3288399) · [公开题录](https://openalex.org/W4382203154)

- **方法**　用双层矩形线圈与并联电容构成非接触测力传感器，在万能试验机上对标准哑铃形试样加载。
- **摘要结果**　样件实测频率随载荷单调升高，减小提离距离或线圈长宽比有利于提高灵敏度，验证对象为标准试样。
- **借鉴**　在恒定载荷下扫描提离距离，建立距离误差的等效力系数，再用受控间隙的轮轨模拟件检验迁移误差。

<a id="al068"></a>

### AL068　双模 LC 振荡读出依赖强耦合条件

**Robust Wireless Interrogation of Fully-Passive RLC Sensors**  
Siavash Kananian 等 · 2022 · IEEE Transactions on Circuits and Systems I: Regular Papers · [DOI](https://doi.org/10.1109/tcsi.2022.3140452) · [公开题录](https://openalex.org/W4210424341)

- **方法**　把读出器谐振回路和全无源传感器耦合成双模振荡器，分析线圈有限 Q 与两路频率失配带来的误差。
- **摘要结果**　作者分析指出，强耦合下可以稳健读取电阻与电容变化，摘要未给出弱耦合区的测试结果。
- **借鉴**　分别降低耦合和增加失谐，记录双模可辨范围与反演偏差，用实测线圈 Q 确定允许读距。

<a id="al069"></a>

### AL069　低温共烧陶瓷叉指电容压力传感器

**Passive wireless pressure sensor fabricated in low-temperature co-fired ceramic technology**  
Mingliang Yang 等 · 2014 · Proceedings of the Institution of Mechanical Engineers, Part N: Journal of Nanoengineering and Nanosystems · [DOI](https://doi.org/10.1177/1740349914530697) · [公开题录](https://openalex.org/W2322031057)

- **方法**　在低温共烧陶瓷上丝印螺旋电感和叉指电容，用两只线圈之间的电磁耦合无线检测压力引起的频移。
- **摘要结果**　作者报告谐振频率随压力升高而下降，灵敏度幅值约 412.32 kHz/bar，摘要未列压力范围及仿真和实测分项。
- **借鉴**　用标准压力阶梯查找响应斜率开始变化的区间，同时用不受压力加载的同型结构测温漂。

<a id="al072"></a>

### AL072　双参数 LC 读出强度与串扰的影响因素

**Systematic Theoretical Analysis of Dual-Parameters RF Readout by a Novel LC -Type Passive Sensor**  
Qiulin Tan 等 · 2017 · Modelling and Simulation in Engineering · [DOI](https://doi.org/10.1155/2017/4938732) · [公开题录](https://openalex.org/W2964007066)

- **方法**　建立双参数无源 LC 读出集总模型，用数值扫描分别分析响应强度与串扰来源，并推导算法解耦关系。
- **摘要结果**　理论分析和数值仿真表明，信号强度主要受 Q、耦合和双峰间隔影响，串扰主要取决于两敏感线圈的互耦及峰间隔。
- **借鉴**　先改变传感线圈之间的互感，再调整读出线圈距离，两步独立测出串扰和信号强度，判断应改布局还是读端。

<a id="al073"></a>

### AL073　高介电层增强三维打印 LC 的无线响应

**Enhanced RF response of 3D-printed wireless LC sensors using dielectrics with high permittivity**  
Amirhossein Hassanpoor Kalhori 等 · 2023 · Flexible and Printed Electronics · [DOI](https://doi.org/10.1088/2058-8585/acb722) · [公开题录](https://openalex.org/W4318573557)

- **方法**　通过多层三维打印把位置传感回路集成到紧凑结构中，加入高介电常数材料以改变谐振品质因数。
- **摘要结果**　制成的无线系统最远读距达 10 cm，作者报告加入高介电材料后品质因数提升约 2.5 倍。
- **借鉴**　保持外形与读出线圈相同，分别调整电感使不同介质样件同频，再比较峰宽和可读距离，排除频率差异。

<a id="al074"></a>

### AL074　微浇铸导电陶瓷形成高温平面 LC

**Micromachined ceramic-based chipless LC resonator for high-temperature wireless sensing applications in harsh environments**  
Kavin Sivaneri Varadharajan Idhaiam 等 · 2021 · Engineering Research Express · [DOI](https://doi.org/10.1088/2631-8695/ac23af) · [公开题录](https://openalex.org/W3198174947)

- **方法**　将镍酸镧与氧化铝复合墨料微浇铸在氧化铝基片上，经 1200 °C 处理 2 h 后表征结构及高温射频响应。
- **摘要结果**　样件在空气中按 10–80 MHz 扫频，测试温区为 500–1000 °C，摘要同时报告约 350 kHz/°C 的温度灵敏度。
- **借鉴**　若把该灵敏度当作全温区平均值，推得频移约 175 MHz，超过所列扫频跨度，引用前需核实分段和单位。

<a id="al079"></a>

### AL079　无源互调标签把裂纹回波移出激励频点

**A Compact, Batteryless, and Chipless Intermodulation Sensor for Wireless Crack Detection**  
Xuecong Nie 等 · 2024 · IEEE Sensors Journal · [DOI](https://doi.org/10.1109/jsen.2024.3368332) · [公开题录](https://openalex.org/W4392207809)

- **方法**　将裂纹敏感微带贴片接到整流混频器和本地振荡器，用跳频单音询问，并从互调谱强度判断贴片频移。
- **摘要结果**　摘要描述 2.4 GHz 输入与 1.0–1.2 MHz 本振混频实现杂波分离及节点标识，未列样机的裂纹检出限或读距。
- **借鉴**　先在无裂纹试件上测询问器本身的互调背景，再比较不同裂纹深度下的互调峰位与贴片谐振点。

<a id="al081"></a>

### AL081　液态金属柱作可移动同轴电容电极

**Pressure sensing and its wireless readout enabled by controlled liquid metal manipulation**  
Christoph Lehmann 等 · 2026 · Sensors and Actuators A: Physical · [DOI](https://doi.org/10.1016/j.sna.2026.117982) · [公开题录](https://openalex.org/W7161120440)

- **方法**　以聚乙烯管内液态金属柱的位置改变同轴电容，将压力位移与等温解析模型比较，再接入无源 LC 回路。
- **摘要结果**　最高 600 hPa 范围内实测位移与模型的平均绝对相对误差小于 3%，无线部分演示了可测频移，未给出同等测压误差。
- **借鉴**　依次标定位移对压力、电容对位移、频率对电容的关系，加入单向阀后另测压力峰值记忆的步进重复性。

<a id="al082"></a>

### AL082　四个异频柔性 LC 节点共用一条微带线

**Flexible LC resonant sensors with controllable resonant frequency and multi-point wireless detection**  
Huiyang Yu 等 · 2026 · Smart Materials and Structures · [DOI](https://doi.org/10.1088/1361-665x/aea948) · [公开题录](https://openalex.org/W7213519742)

- **方法**　改变铜箔长度与宽度设定谐振频率，将含压敏 PDMS 膜的四个节点分布在一条微带线上并从两端检测。
- **摘要结果**　作者制得 700–1300 MHz 的不同谐振器，并开展 0–400 kPa 测压，实测采用微带线两端读出，接天线无线检测属于后续设想。
- **借鉴**　分别对四个节点施加满量程压力，比较各峰移动后的最小间隔与带宽，再用天线替代端口检查失读位置。

<a id="al083"></a>

### AL083　洛伦兹力补偿与 LC 读出共用线圈

**Magnetic Force-Balanced LC Pressure Sensor**  
Sima Darbasi 等 · 2026 · IEEE Magnetics Letters · [DOI](https://doi.org/10.1109/lmag.2026.3741453) · [公开题录](https://openalex.org/W7220845379)

- **方法**　在柔性聚酰亚胺膜片上共用一只线圈提供电磁补偿力并参与 LC 谐振，以机电模型和样件评估位移抑制。
- **摘要结果**　5、10、20 g 载荷下样件的开环力补偿为 81%–88%，无线询问在全驱动范围内相对 135 MHz 基线出现约 2 MHz 频移。
- **借鉴**　固定膜片位置单扫驱动电流，先测发热和磁场带来的寄生偏频，再释放膜片核对实际力补偿量。
