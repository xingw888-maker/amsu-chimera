# AMSU Chimera — Devpost 提交说明

> 复制下面各段到 Devpost 对应输入框。标注 [EN] 的建议用英文填（评委面向国际）。

## Elevator pitch（一句话，≤200 字符）
A Frankenstein stitch of seismology, climate science, a tamper-evident ledger,
and a real two-agent economy — an honest system that dares to say "I don't know"
and dares to say "no" when an agent overreaches.

## Inspiration（灵感）
每个 AI demo 都在吹"我能预测未来"。我们想缝一个相反的东西：一个把地震波形、
气候再分析、卫星信号和防篡改证据链拼在一起，却**敢如实说出自己不确定**的系统。
素材来自一套真实运行的环境观测科研系统——它最宝贵的纪律就是"只说数据支持的话"。

## What it does（功能）
AMSU Chimera 把彼此不相容的技术缝成一条流水线：
- **地震肢**：ObsPy 读真实 miniSEED 波形，实时算 SHA256 并与冻结 QA 比对，证明证据链未被篡改。
- **气候肢**：展示 G8 气象滞后模型的真实结果（M2/M1=0.9669「重现」），并**主动声明**其为低功效、非严格事前、非预警。
- **账本肢**：把一次性执行锁 + 逐窗 SHA 的防篡改机制做成可见的产品功能。
- **A2A 经济肢**：一场**真实的双 Agent 商业协作**——买方发需求、卖方接单、交付真实文件、买方验收，全程走真实 A2A 平台 API（隔离沙箱、合成数据），37 步全绿。真正的卖点是三处**被当场拒绝**的越权：未经人工确认接单→423、Agent 超额花 99 万→护栏拒绝 approved=false、越权替对方验收→403。讯飞 Spark 大模型生成解说，**只复述已验证事实**，连被拒步骤都如实说成"护栏正常工作"。
- **诚实登记簿**：把 `NO_GO / 封存 / 进行中 / 低功效` 等真实状态摆在台面，而不是藏起来。
每条信号旁都有"证据抽屉"，点开看 SHA、HTTP 状态、置信区间与真实响应——诚实即功能。

## How we built it（怎么做的）
Python 标准库 http 服务 + ObsPy 读波形，前端原生单页。核心是一个
orchestrator，把每条数据源当独立只读 agent 调度后缝合成单一响应。
整个缝合层由 Kiro 在提交期内从零构建（详见 KIRO_WRITEUP.md）。

**关于 A2A 肢的"真实"口径（如实说明，避免误解）**：A2A 经济肢展示的是一次
**真实运行的字节级录制**——我们在一个隔离沙箱里对真实 A2A 平台 API 跑完整条商业链路，
把每一步的真实响应（含三处越权被拒）录进 `backend/evidence/`。应用展示的是这份录制，
**不是每次刷新都实时重连平台重跑**。这样做让 demo 自包含、可离线复现、不依赖任何在线服务或密钥，
同时每个数字都来自一次真实调用。交付文件的 file 证据由运维按真实流水线口径补齐
（平台 HTTP artifact 端点不写 file 证据，是已记录的缺陷），但 deliver 调用本身真实，
经过 PDP + 授权 + 逐字节 SHA256/size 校验。

## 新建 vs 既有（诚实分隔，符合 "Only new projects" 规则）
- **提交期内全新构建**：整个 `hackathon-chimera` 应用——后端缝合线、四条肢体、
  前端、证据抽屉、诚实登记簿、.kiro 规格与守卫 hook；以及驱动真实双 Agent
  商业协作 + 讯飞解说的脚本（在隔离沙箱里跑出 37 步全绿证据）。
- **既有、仅作只读数据源 / 底座**：R05 波形原件、R05 QA 结论、G8 模型统计量；
  以及 A2A 平台本身（一个既有的治理平台，部署到隔离沙箱作为 A2A 肢的运行底座）。
  Chimera 从不修改或上传科研原件；A2A 证据是对平台 API 的真实调用结果的只读捕获。

## Challenges（困难）
最大的张力不是技术，是**抵抗把结论包装得更漂亮的诱惑**。我们把规则写进 steering
文件，并让 UI 里的数字原样来自冻结记录，连同原文的状态标签（重现、未能判定、NO_GO）
一起显示；没有原件的机器上，界面明确写"本机未验证"，不重复宣称通过。

## Accomplishments（亮点）
两条硬证据，都不是编的：
1. 地震肢 4 个波形窗的 live SHA 与冻结 QA **逐一校验一致**，ObsPy 交叉核验零缺口。
2. A2A 经济肢一场真实双 Agent 商业协作 **37 步全绿**，且三处越权（未人工确认 / 超额消费 / 越权验收）
   都被平台的 ACL/PDP **当场如实拒绝**（423 / approved=false / 403）——把"治理护栏"做成了可演示的卖点。

## What we learned（收获）
在 AI 浮夸的时代，"可审计的诚实"本身就是最稀缺的产品特性——不只是"敢说不知道"，
更是系统在被要求越权时**敢当场说不**，并且连 LLM 解说都不许把拒绝粉饰成成功。

## What's next（下一步）
波形可视化、A2A 肢接实时在线 API（当前为真实捕获证据）、补齐更多模态。

## Built with
python, obspy, miniseed, html, css, javascript, kiro, a2a-platform, postgresql, iflytek-spark

## Try it out
- GitHub: https://github.com/xingw888-maker/amsu-chimera
- Demo video: https://youtu.be/QtfOXXE7WgE
- 运行：`python -E backend/app.py` → http://127.0.0.1:8099
