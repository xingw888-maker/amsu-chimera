# Structure Steering — AMSU Chimera

```
hackathon-chimera/
├── .kiro/                  # Kiro steering + spec + hooks (提交必需，不得 gitignore)
│   ├── steering/           # product / tech / structure 指引
│   ├── specs/              # chimera-stitch 规格 (requirements/design/tasks)
│   └── hooks/              # 只读守卫 hook
├── LICENSE                 # MIT
├── README.md               # 运行说明 + 安全边界
├── requirements.txt        # obspy
├── backend/
│   ├── app.py              # http 服务 + orchestrator(缝合线)
│   ├── config.py           # 只读数据路径
│   └── limbs.py            # 地震 / 气候 / 账本 肢体 + 诚实登记簿
└── frontend/
    ├── index.html          # 信号卡片 + 诚实登记簿 + 证据抽屉
    ├── style.css
    └── app.js
```

## 命名与放置
- 新肢体放 `backend/limbs.py`，函数名 `<name>_limb()`。
- 前端渲染逻辑集中在 `frontend/app.js`。
- 既有科研数据源路径只写在 `backend/config.py`，不散落到各处。
