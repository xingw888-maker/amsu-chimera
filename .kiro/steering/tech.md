# Tech Steering — AMSU Chimera

## 栈
- 后端：Python 3.14 标准库 `http.server`（零 web 框架依赖），唯一外部依赖 ObsPy（读 miniSEED）。
- 前端：原生 HTML/CSS/JS 单页，无构建步骤。
- 运行：`python -E app.py` → http://127.0.0.1:8099

## 架构：嵌合体的缝合线
- `backend/limbs.py`：每条「肢体」是一个独立只读数据源，返回带 `evidence`
  (sha / source / status) 的 dict。
- `backend/app.py` 的 `build_chimera()` 是 orchestrator：像调度独立 agent 一样
  调用各肢体并缝合成一个响应。
- `backend/config.py`：集中所有只读数据路径；缺文件时降级为快照，demo 仍可跑。

## 约定
- 任何新肢体都必须返回 `evidence` 块，否则不得进 UI。
- 禁止任何写盘到原件路径的操作。
- SHA 校验：live SHA 实时计算，与冻结 QA 的 sha256 比对，结果如实显示（✓/✗/—）。
- Windows 环境：命令用 PowerShell 语法；长运行服务用后台进程，不阻塞。
