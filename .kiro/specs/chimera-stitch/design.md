# Design — Chimera Stitch

## 概览
单进程本地应用。Python stdlib http 服务同时提供静态前端与 `/api/chimera`。
后端把若干「肢体」(独立只读数据源) 经 orchestrator 缝合为一个响应，
前端渲染为信号卡片 + 证据抽屉 + 诚实登记簿。

## 组件
### limbs.py（肢体层）
- `seismic_limb()`：ObsPy 读 R05 波形，实时 SHA 比对冻结 QA，取覆盖率/零缺口。
- `climate_limb()`：G8 气象滞后结果，数字原样照搬 + 诚实注记。
- `ledger_limb()`：防篡改证据链原则。
- `honest_registry()`：全线真实状态登记。
- 契约：每个返回 dict 必含 `evidence`。

### app.py（缝合线 + 服务）
- `build_chimera()`：调度各肢体 → 叙事器(只复述) → 缝合。
- `Handler`：`/api/chimera` 返回 JSON；其余路径安全地提供 frontend 静态文件
  （路径穿越防护：解析后必须在 frontend 目录内）。

### frontend（呈现层）
- `index.html/style.css/app.js`：fetch `/api/chimera` → 渲染卡片/抽屉/登记簿。

## 数据流
原件(只读) → limbs(加 evidence) → orchestrator(缝合) → JSON → 前端渲染。

## 安全/合规设计
- 仅绑 127.0.0.1。
- 静态文件路径穿越防护。
- 原件零写入；缺失降级快照并标注。
- `.kiro` 不进 gitignore。

## 错误处理
- API 异常 → 500 + JSON error，前端显示错误而非静默。
- 波形缺失 → 该窗 `available:false`，其余照常。
