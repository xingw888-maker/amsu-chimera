# Requirements — Chimera Stitch

## 介绍
把互不相容的技术（地震波形、气候再分析、防篡改账本）缝成一个嵌合体 web 应用，
在守住科研诚实红线的前提下，做成 Kiroween Frankenstein 赛道的可演示作品。

## 需求

### 需求 1：只读加载真实科研产物
**用户故事：** 作为评委，我想看到真实数据驱动，而不是写死的假数据。
#### 验收标准
1. WHEN 服务启动 THEN 系统 SHALL 从只读路径加载 R05 波形与 QA 结论。
2. WHEN 波形文件存在 THEN 系统 SHALL 实时计算其 SHA256 并与冻结 QA 的 sha256 比对。
3. IF 任一原件路径缺失 THEN 系统 SHALL 降级为快照且在 UI 标注，而非崩溃或编造。
4. 系统 SHALL NEVER 写回或修改任何原件。

### 需求 2：嵌合体缝合线
**用户故事：** 作为参赛者，我想把异构数据源当独立 agent 调度并缝成一个响应。
#### 验收标准
1. 每条肢体 SHALL 返回含 `evidence`(source/sha/status) 的结构。
2. orchestrator SHALL 在单个 `/api/chimera` 响应里缝合全部肢体。
3. 叙事器 SHALL 只复述已验证事实，禁止升级任何判定。

### 需求 3：诚实作为功能
**用户故事：** 作为评委，我想一眼看到系统的不确定与红线。
#### 验收标准
1. UI SHALL 为每条肢体提供「证据抽屉」展示 SHA / 区间 / 状态。
2. UI SHALL 展示「诚实登记簿」，含 `重现/未能判定/NO_GO/封存/进行中` 等原文状态。
3. 任何结论 SHALL NOT 以超出原文口径的措辞呈现。

### 需求 4：可运行与合规
#### 验收标准
1. 系统 SHALL 以 `python -E app.py` 本地启动，仅绑定 127.0.0.1。
2. 仓库根 SHALL 含 `/.kiro` 目录且不得被 `.gitignore` 排除。
3. 仓库 SHALL 含 LICENSE 与运行说明。
