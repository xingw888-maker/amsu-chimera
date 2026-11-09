# 如何使用 Kiro 构建 AMSU Chimera

> Kiroween 规则要求提交一份"如何使用 Kiro"的说明，且 Kiro 使用不充分可被取消资格。
> 本文如实记录 Kiro 在本项目中的实际参与——整个缝合层由 Kiro 从零构建。

## 一句话
AMSU Chimera 的全部代码、规格、steering 与守卫 hook 都是在 Kiro 里、由 Kiro 驱动、
在提交期内从零写成的。Kiro 不只是补全代码，而是承担了架构、实现、验证与合规。

## Kiro 实际做的事

### 1. Spec 驱动开发（.kiro/specs/chimera-stitch/）
用 Kiro 的 Spec 工作流产出 requirements → design → tasks 三件套，再按 tasks
逐条实现。每条任务回链到具体验收标准（EARS 格式）。这不是事后补写，而是
开发过程本身。

### 2. Steering 固化红线（.kiro/steering/）
- `product.md`：写死"结论口径只能原样照搬、诚实状态必须展示"的最高优先级红线。
- `tech.md` / `structure.md`：约定栈、架构契约（每条肢体必带 evidence 块）、目录结构。
Kiro 在后续每次写代码时都遵循这些 steering。

### 3. Agent Hook 做机制性防护（.kiro/hooks/readonly-guard.json）
一个 PreToolUse hook，匹配所有写操作，在写入前拦截并确认目标不在只读科研原件路径内。
**这个 hook 在开发期间真实触发过**：当一次写操作发起时它拦下、核对路径、确认安全后才放行。
诚实红线从"口头约定"变成了"机制保证"。

### 4. 工具化实现与验证
Kiro 用文件工具写出后端(app.py/limbs.py/config.py)与前端(单页)，
用终端工具启动本地服务、调用 `/api/chimera`、确认 4 个波形窗的 live SHA 与
冻结 QA **全部校验一致**、静态资源全部 200。验证是实跑出来的，不是声称的。

### 5. 第 4 条肢体：真实双 Agent 商业协作（Kiro 最密集的一段）
A2A 经济肢不是 mock。Kiro 做了这些真实工作：
- **读既有 A2A 平台源码**（auth/agent/market/collab/wallet/missions 路由 + PDP 接线表），
  从源码还原出真实的商业协作契约，而不是猜 API；
- **写驱动脚本**（`s6_commerce.py`）在一个**隔离沙箱**里对真实平台 API 跑完整条
  商业链路：买方发需求 → 卖方接单 → 交付真实文件 → 买方验收，并刻意触发三处越权；
- **实跑取证**：37 步全绿，三处越权被平台 ACL/PDP 当场拒绝（423 / approved=false / 403），
  结果字节级写进 `backend/evidence/step6_evidence.json`；
- **接讯飞 Spark** 生成解说（`s6_narrate.py`），并锁死提示词"只复述已验证事实"，
  实测它把被拒步骤如实说成"护栏正常工作"，不夸大；
- **把以上证据接进前端**：`limbs.py` 的 `a2a_limb()` 读证据、渲染 12 个场景 +
  证据抽屉 + 讯飞解说。
这段把一个真实治理平台的"安全拒绝"变成了可演示的产品卖点。

### 6. 工具化验证（全栈）
Kiro 实跑确认：4 条肢体齐全、地震 4/4 SHA ✓、A2A 37/37 全绿、三处拒绝全部 verified、
讯飞 called=True。验证是跑出来的，不是声称的。

### 7. 合规守门
Kiro 主动识别出 Kiroween 的硬门槛（根目录 `/.kiro`、不得 gitignore、LICENSE、
Only new projects），并逐条补齐——包括在 `.gitignore` 里写注释显式提醒不要排除 `.kiro`。

## 新建 vs 既有（资格合规声明 — 符合 "Only new projects created after 2026-10-30"）

**本仓库（`hackathon-chimera`）是在比赛期间全新创建的集成应用**，首次提交 2026-11-08
（晚于 10-30 门槛）。全新构建的包括：后端缝合器、四条肢体、前端单页、证据抽屉、
诚实登记簿、`.kiro` 规格/steering/hook，以及驱动真实双 Agent 商业协作 + 讯飞解说的脚本。

**作为只读数据源 / 运行底座被引用的既有成果（未被本项目修改、未纳入本仓库源码）**：
- R05 地震波形原件、R05 冻结 QA、G8 气象滞后模型统计量 —— 只读引用，实时校验，从不改写或上传；
- A2A 治理平台 —— 一个既有平台，部署到**隔离沙箱**作为 A2A 肢的运行底座。
  本仓库**不含该平台的生产源码、密钥或内部数据**；`backend/evidence/` 里的两个 JSON
  是对该平台 API 的真实调用结果的**只读捕获**（合成数据、临时会话 token 已脱敏）。

换言之：集成应用本身是新的；被集成的科学结论与治理平台是既有的、只读的、如实披露的。

## 为什么这体现了 Kiro 的价值
Kiro 把一个"容易为了比赛而夸大"的项目，用 spec + steering + hook 三层机制
约束成一个"诚实可审计"的作品。工具没有替我们做科学，但它让我们更难作弊。
