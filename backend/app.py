"""AMSU Chimera — local demo server (stdlib only, no web framework).

Serves the single-page UI and a /api/chimera endpoint that stitches
all limbs into one response. Read-only; binds to 127.0.0.1 only.
"""
from __future__ import annotations

import json
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).parent))
import config  # noqa: E402
import limbs  # noqa: E402

FRONTEND = Path(__file__).parent.parent / "frontend"


def build_chimera() -> dict:
    """The orchestrator: call each limb (as an independent agent) and stitch."""
    seismic = limbs.seismic_limb()
    climate = limbs.climate_limb()
    ledger = limbs.ledger_limb()
    a2a = limbs.a2a_limb()
    registry = limbs.honest_registry()

    # A tiny deterministic "narrator". It only restates verified facts --
    # never invents or upgrades a verdict.
    avail = [w for w in seismic["windows"] if w.get("available")]
    total = len(avail)
    verified = sum(1 for w in avail if w.get("sha_verified") is True)
    zero_gap = total > 0 and all(w.get("obspy_gaps") == 0 for w in avail)
    if total == 0:
        # No waveform originals on this machine: say so, claim nothing.
        seismic_line = "地震肢：本机没有波形原件，SHA 校验和缺口核验未运行（如实标注，不编造）。"
    elif verified < total:
        seismic_line = (
            f"地震肢：{verified}/{total} 个波形窗 SHA 校验一致"
            "（缺冻结 QA 记录或有不一致，见证据抽屉，不宣称通过）。"
        )
    else:
        seismic_line = (
            f"地震肢：{verified}/{total} 个波形窗 SHA 校验一致"
            + ("，ObsPy 交叉核验零缺口。" if zero_gap else "；ObsPy 缺口数见证据抽屉。")
        )
    a2a_ev = a2a.get("evidence", {})
    a2a_line = ""
    if a2a_ev.get("available"):
        a2a_line = (
            f"经济肢：真实双 Agent 商业全链 {a2a_ev.get('steps_met')}/"
            f"{a2a_ev.get('steps_total')} 步达标，越权消费与越权验收被护栏/权限"
            f"当场拒绝（423/403/approved=false），讯飞只复述已验证事实。"
        )
    narrative = (
        f"嵌合体已缝合 {4} 条异构肢体。{seismic_line}气候肢：G8 的 M2/M1={climate['headline']['value']} "
        f"判定『{climate['headline']['verdict']}』，但系统主动声明这是低功效、非严格事前、"
        f"非预警。账本肢：全程防篡改、失败也计数。{a2a_line}"
        f"——这是一个敢说『我还不知道』、也敢当场说『不』的系统。"
    )

    return {
        "app": "AMSU Chimera",
        "tagline": "可信的多信号地球观测嵌合体",
        "narrative": narrative,
        "limbs": {"seismic": seismic, "climate": climate,
                  "ledger": ledger, "a2a": a2a},
        "honest_registry": registry,
    }


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):  # quiet
        pass

    def _send(self, code: int, body: bytes, ctype: str):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        # strip query string / fragment before any routing or path handling
        raw_path = self.path.split("?", 1)[0].split("#", 1)[0]

        if raw_path == "/api/chimera":
            try:
                payload = json.dumps(build_chimera(), ensure_ascii=False).encode("utf-8")
                self._send(200, payload, "application/json; charset=utf-8")
            except Exception as e:  # noqa: BLE001
                err = json.dumps({"error": str(e)}, ensure_ascii=False).encode("utf-8")
                self._send(500, err, "application/json; charset=utf-8")
            return

        # static files -- true path containment (not string startswith, which
        # would let a sibling like `frontend-evil/` pass). unquote + reject any
        # traversal, then verify the resolved path is genuinely inside FRONTEND.
        rel = unquote(raw_path).lstrip("/") or "index.html"
        root = FRONTEND.resolve()
        fpath = (root / rel).resolve()
        if not fpath.is_relative_to(root) or not fpath.is_file():
            self._send(404, b"not found", "text/plain")
            return
        ctype = {
            ".html": "text/html; charset=utf-8",
            ".css": "text/css; charset=utf-8",
            ".js": "application/javascript; charset=utf-8",
        }.get(fpath.suffix, "application/octet-stream")
        self._send(200, fpath.read_bytes(), ctype)


def main():
    srv = ThreadingHTTPServer((config.HOST, config.PORT), Handler)
    print(f"AMSU Chimera running at http://{config.HOST}:{config.PORT}")
    print("Ctrl+C to stop.")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        srv.shutdown()


if __name__ == "__main__":
    main()
