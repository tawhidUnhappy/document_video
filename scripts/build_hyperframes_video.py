from __future__ import annotations

import html
import json
from pathlib import Path


PROJECT_DIR = Path("my-video")
TRANSCRIPT_DIR = Path("transcript")
AUDIO_FILE = "RTX 3060 Wins At Local OCR.mp3"
AUDIO_DURATION = 363.32


SCENES = [
    {
        "id": "scene-1",
        "start": 0.0,
        "title": "RTX 3060 wins local OCR",
        "subtitle": "The older 12 GB card becomes the practical local AI workhorse when document vision models need room.",
        "kicker": "LOCAL OCR FIELD TEST",
        "tag": "HOOK",
        "metric_a": "12 GB VRAM",
        "metric_b": "OCR 2.0",
        "metric_c": "Local AI",
        "visual": "chip",
    },
    {
        "id": "scene-2",
        "start": 53.02,
        "title": "The bottleneck is physical",
        "subtitle": "Modern multimodal OCR is not just text extraction. It moves page images, patches, context, and tables through memory.",
        "kicker": "HARDWARE CONSTRAINTS",
        "tag": "VRAM",
        "metric_a": "Vision patches",
        "metric_b": "KV cache",
        "metric_c": "Consumer GPU",
        "visual": "memory",
    },
    {
        "id": "scene-3",
        "start": 99.06,
        "title": "3060 lanes beat 4060 limits",
        "subtitle": "A wider bus and more VRAM matter more than the newer badge when heavy visual data starts moving.",
        "kicker": "3060 VS 4060",
        "tag": "BUS",
        "metric_a": "3060: 12 GB",
        "metric_b": "192-bit bus",
        "metric_c": "360 GB/s",
        "visual": "lanes",
    },
    {
        "id": "scene-4",
        "start": 142.58,
        "title": "The KV cache eats the room",
        "subtitle": "A multi-page document keeps context alive. When 8 GB fills up, the system spills into slower RAM.",
        "kicker": "MEMORY WALL",
        "tag": "CACHE",
        "metric_a": "8 GB wall",
        "metric_b": "PCI spill",
        "metric_c": "Up to 300% drop",
        "visual": "wall",
    },
    {
        "id": "scene-5",
        "start": 186.56,
        "title": "Speed and structure trade off",
        "subtitle": "PP-OCR v5, GOT-OCR 2.0, and Docling each spend VRAM differently depending on the document job.",
        "kicker": "LOCAL TOOLCHAIN",
        "tag": "TOOLS",
        "metric_a": "95 pages/min",
        "metric_b": "LaTeX",
        "metric_c": "Tables",
        "visual": "tools",
    },
    {
        "id": "scene-6",
        "start": 232.84,
        "title": "Worst-case scans need bigger brains",
        "subtitle": "Noisy historical pages and complex math push top-tier OCR models beyond a plain 12 GB envelope.",
        "kicker": "HEAVY OCR MODELS",
        "tag": "15 GB",
        "metric_a": "olmOCR-7B",
        "metric_b": "15 GB default",
        "metric_c": "12 GB lockout",
        "visual": "scan",
    },
    {
        "id": "scene-7",
        "start": 280.24,
        "title": "Quantization bends the math",
        "subtitle": "Q4_K_M GGUF compression and llama.cpp clamp the model down so the core reasoning can fit locally.",
        "kicker": "4-BIT QUANTIZATION",
        "tag": "Q4",
        "metric_a": "15 GB",
        "metric_b": "Q4_K_M",
        "metric_c": "Fits 12 GB",
        "visual": "quant",
    },
    {
        "id": "scene-8",
        "start": 325.22,
        "title": "The cloud question gets smaller",
        "subtitle": "If a desktop GPU can privately parse complex documents today, local extraction moves closer to every device tomorrow.",
        "kicker": "LOCAL FIRST FUTURE",
        "tag": "OFFLINE",
        "metric_a": "Private pipeline",
        "metric_b": "No cloud rental",
        "metric_c": "Pocket threshold",
        "visual": "future",
    },
]


def scene_visual(kind: str) -> str:
    if kind == "chip":
        return """
          <div class="chip-board visual-core">
            <div class="chip-die"><span>RTX 3060</span><small>12 GB</small></div>
            <div class="pin-grid"></div>
            <div class="scan-sweep"></div>
            <div class="doc-stack">
              <div class="page page-a"></div>
              <div class="page page-b"></div>
              <div class="page page-c"></div>
            </div>
          </div>
        """
    if kind == "memory":
        return """
          <div class="memory-map visual-core">
            <div class="memory-cell active">PATCHES</div>
            <div class="memory-cell active">TABLES</div>
            <div class="memory-cell active">LATEX</div>
            <div class="memory-cell warning">KV CACHE</div>
            <div class="memory-cell">OCR TOKENS</div>
            <div class="memory-cell">CONTEXT</div>
          </div>
        """
    if kind == "lanes":
        return """
          <div class="lane-compare visual-core">
            <div class="gpu-row strong"><span>RTX 3060</span><b>12 GB / 192-bit</b><i></i><i></i><i></i><i></i></div>
            <div class="gpu-row weak"><span>RTX 4060</span><b>8 GB / 128-bit</b><i></i><i></i></div>
            <div class="bandwidth-label">360 GB/s lane advantage</div>
          </div>
        """
    if kind == "wall":
        return """
          <div class="vram-wall visual-core">
            <div class="meter"><span class="meter-fill fill-8"></span><b>8 GB VRAM</b></div>
            <div class="spill-arrow"></div>
            <div class="meter roomy"><span class="meter-fill fill-12"></span><b>12 GB VRAM</b></div>
            <div class="ram-label">system RAM spill avoided</div>
          </div>
        """
    if kind == "tools":
        return """
          <div class="tool-grid visual-core">
            <div class="tool-card"><strong>PP-OCR v5</strong><span>speed</span><b>1.2 GB</b></div>
            <div class="tool-card"><strong>GOT-OCR 2.0</strong><span>structure</span><b>2.1 GB</b></div>
            <div class="tool-card"><strong>Docling</strong><span>tables</span><b>2-4 GB</b></div>
          </div>
        """
    if kind == "scan":
        return """
          <div class="noisy-scan visual-core">
            <div class="scan-page">
              <span></span><span></span><span></span><span></span><span></span>
            </div>
            <div class="model-demand">15 GB</div>
            <div class="limit-line">12 GB ceiling</div>
          </div>
        """
    if kind == "quant":
        return """
          <div class="quant-flow visual-core">
            <div class="quant-box big">15 GB</div>
            <div class="quant-arrow">Q4_K_M</div>
            <div class="quant-box fit">12 GB</div>
            <div class="llama-label">llama.cpp local runner</div>
          </div>
        """
    return """
      <div class="future-orbit visual-core">
        <div class="device-frame"><span>PRIVATE OCR</span><b>OFFLINE</b></div>
        <div class="data-routes"><i></i><i></i><i></i><i></i></div>
        <div class="pocket-note">architect in your pocket</div>
      </div>
    """


def render_scene(scene: dict, index: int) -> str:
    opacity = "1" if index == 0 else "0"
    metrics = "\n".join(
        f'<div class="metric data-line"><span>{html.escape(label)}</span></div>'
        for label in (scene["metric_a"], scene["metric_b"], scene["metric_c"])
    )
    return f"""
      <section id="{scene['id']}" class="scene scene-{index + 1}" style="opacity: {opacity};">
        <div class="bg-grid" data-layout-ignore></div>
        <div class="decor-rails" data-layout-ignore></div>
        <div class="scene-content">
          <div class="topline">
            <div class="eyebrow">{html.escape(scene['kicker'])}</div>
            <div class="timecode">{scene['start']:06.2f}s / 363.32s</div>
          </div>
          <div class="scene-body">
            <div class="copy-block">
              <h1 class="title">{html.escape(scene['title'])}</h1>
              <p class="subtitle">{html.escape(scene['subtitle'])}</p>
              <div class="metric-row">
                {metrics}
              </div>
            </div>
            <div class="visual-shell">
              {scene_visual(scene['visual'])}
            </div>
          </div>
        </div>
      </section>
    """


def main() -> None:
    segments = json.loads((TRANSCRIPT_DIR / "segments.json").read_text(encoding="utf-8"))
    groups = [
        {"start": item["start"], "end": item["end"], "text": item["text"]}
        for item in segments
        if item.get("text")
    ]

    scenes_html = "\n".join(render_scene(scene, idx) for idx, scene in enumerate(SCENES))
    scenes_js = json.dumps(SCENES, ensure_ascii=False, separators=(",", ":"))
    groups_js = json.dumps(groups, ensure_ascii=False, separators=(",", ":"))

    index_html = f"""<!doctype html>
<html lang="en" data-resolution="landscape">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>
      * {{
        box-sizing: border-box;
      }}
      html,
      body {{
        margin: 0;
        width: 1920px;
        height: 1080px;
        overflow: hidden;
        background: #080B0A;
      }}
      body {{
        font-family: "JetBrains Mono", monospace;
        color: #F2F5EA;
      }}
      #root {{
        position: relative;
        width: 1920px;
        height: 1080px;
        overflow: hidden;
        background: #080B0A;
      }}
      audio {{
        display: none;
      }}
      .scene {{
        position: absolute;
        inset: 0;
        width: 1920px;
        height: 1080px;
        overflow: hidden;
        background: #080B0A;
      }}
      .bg-grid {{
        position: absolute;
        inset: 0;
        background-image:
          linear-gradient(rgba(118, 185, 0, 0.13) 1px, rgba(8, 11, 10, 0) 1px),
          linear-gradient(90deg, rgba(45, 156, 219, 0.10) 1px, rgba(8, 11, 10, 0) 1px);
        background-size: 80px 80px, 80px 80px;
        opacity: 0.42;
      }}
      .bg-grid::after {{
        content: "";
        position: absolute;
        inset: 0;
        background:
          repeating-linear-gradient(0deg, rgba(242, 245, 234, 0.025) 0, rgba(242, 245, 234, 0.025) 1px, rgba(8, 11, 10, 0) 1px, rgba(8, 11, 10, 0) 6px);
      }}
      .decor-rails {{
        position: absolute;
        right: -34px;
        top: 74px;
        width: 420px;
        height: 720px;
        border-left: 1px solid rgba(118, 185, 0, 0.16);
        border-top: 1px solid rgba(45, 156, 219, 0.14);
        border-bottom: 1px solid rgba(245, 165, 36, 0.12);
      }}
      .decor-rails::before,
      .decor-rails::after {{
        content: "";
        position: absolute;
        left: 72px;
        right: 52px;
        height: 2px;
        background: rgba(118, 185, 0, 0.22);
      }}
      .decor-rails::before {{ top: 178px; }}
      .decor-rails::after {{ bottom: 214px; background: rgba(45, 156, 219, 0.20); }}
      .scene-content {{
        position: relative;
        z-index: 2;
        display: flex;
        flex-direction: column;
        justify-content: flex-start;
        width: 100%;
        height: 100%;
        padding: 72px 96px 176px;
        gap: 66px;
      }}
      .topline {{
        display: flex;
        align-items: center;
        justify-content: space-between;
        width: 100%;
        min-height: 42px;
        font-family: "JetBrains Mono", monospace;
        font-size: 22px;
        color: #A8B5A0;
        font-variant-numeric: tabular-nums;
      }}
      .eyebrow {{
        color: #76B900;
        font-weight: 800;
      }}
      .timecode {{
        color: #A8B5A0;
      }}
      .scene-body {{
        display: grid;
        grid-template-columns: minmax(0, 0.98fr) minmax(0, 1.02fr);
        gap: 72px;
        align-items: center;
        flex: 1;
        min-height: 0;
      }}
      .copy-block {{
        display: flex;
        flex-direction: column;
        gap: 32px;
        min-width: 0;
      }}
      .title {{
        margin: 0;
        max-width: 860px;
        font-size: 92px;
        line-height: 0.95;
        font-weight: 900;
        color: #F2F5EA;
      }}
      .subtitle {{
        margin: 0;
        max-width: 790px;
        font-size: 32px;
        line-height: 1.28;
        font-weight: 350;
        color: #D8E0D1;
      }}
      .metric-row {{
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 16px;
        max-width: 820px;
      }}
      .metric {{
        min-height: 96px;
        border: 1px solid rgba(168, 181, 160, 0.28);
        border-radius: 8px;
        background: rgba(13, 22, 18, 0.86);
        display: flex;
        align-items: center;
        padding: 18px;
        box-shadow: inset 0 0 0 1px rgba(118, 185, 0, 0.08);
      }}
      .metric span {{
        font-family: "JetBrains Mono", monospace;
        font-size: 22px;
        line-height: 1.15;
        color: #F2F5EA;
        font-weight: 700;
        font-variant-numeric: tabular-nums;
      }}
      .visual-shell {{
        min-width: 0;
        width: 100%;
        min-height: 620px;
        display: flex;
        align-items: center;
        justify-content: center;
        position: relative;
      }}
      .visual-core {{
        width: 100%;
        max-width: 820px;
        height: 600px;
        position: relative;
      }}
      .chip-board {{
        border: 1px solid rgba(118, 185, 0, 0.34);
        background: rgba(9, 18, 13, 0.92);
        border-radius: 8px;
        box-shadow: inset 0 0 0 2px rgba(118, 185, 0, 0.08);
      }}
      .chip-die {{
        position: absolute;
        left: 190px;
        top: 148px;
        width: 340px;
        height: 260px;
        border: 2px solid #76B900;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        background: #0F1B15;
        z-index: 2;
      }}
      .chip-die span {{
        font-size: 58px;
        font-weight: 900;
      }}
      .chip-die small {{
        margin-top: 14px;
        font-family: "JetBrains Mono", monospace;
        font-size: 30px;
        color: #76B900;
      }}
      .pin-grid {{
        position: absolute;
        inset: 40px;
        background-image: radial-gradient(circle, rgba(168, 181, 160, 0.48) 0 3px, rgba(8, 11, 10, 0) 4px);
        background-size: 42px 42px;
        z-index: 0;
      }}
      .scan-sweep {{
        position: absolute;
        top: 0;
        left: 22px;
        width: 4px;
        height: 100%;
        background: #76B900;
        box-shadow: 0 0 28px rgba(118, 185, 0, 0.7);
        z-index: 3;
      }}
      .doc-stack {{
        position: absolute;
        right: 74px;
        bottom: 64px;
        width: 180px;
        height: 220px;
        z-index: 4;
      }}
      .page {{
        position: absolute;
        width: 132px;
        height: 172px;
        border: 1px solid rgba(242, 245, 234, 0.7);
        background: rgba(242, 245, 234, 0.08);
      }}
      .page-a {{ left: 0; top: 24px; }}
      .page-b {{ left: 24px; top: 10px; }}
      .page-c {{ left: 48px; top: 0; border-color: #76B900; }}
      .memory-map {{
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 18px;
      }}
      .memory-cell {{
        border: 1px solid rgba(168, 181, 160, 0.32);
        background: rgba(10, 18, 16, 0.92);
        border-radius: 8px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-family: "JetBrains Mono", monospace;
        font-size: 30px;
        font-weight: 800;
        color: #A8B5A0;
      }}
      .memory-cell.active {{
        color: #F2F5EA;
        border-color: rgba(118, 185, 0, 0.72);
      }}
      .memory-cell.warning {{
        color: #F5A524;
        border-color: rgba(245, 165, 36, 0.8);
      }}
      .lane-compare {{
        display: flex;
        flex-direction: column;
        justify-content: center;
        gap: 34px;
      }}
      .gpu-row {{
        position: relative;
        min-height: 150px;
        border: 1px solid rgba(168, 181, 160, 0.32);
        border-radius: 8px;
        padding: 24px 28px;
        overflow: hidden;
        background: rgba(9, 16, 15, 0.95);
      }}
      .gpu-row span {{
        display: block;
        font-size: 34px;
        font-weight: 900;
      }}
      .gpu-row b {{
        display: block;
        margin-top: 8px;
        font-family: "JetBrains Mono", monospace;
        font-size: 24px;
        color: #A8B5A0;
        font-variant-numeric: tabular-nums;
      }}
      .gpu-row i {{
        display: block;
        height: 8px;
        margin-top: 14px;
        background: #76B900;
      }}
      .gpu-row.weak i {{
        background: #F5A524;
        width: 72%;
      }}
      .bandwidth-label {{
        font-family: "JetBrains Mono", monospace;
        font-size: 34px;
        color: #2D9CDB;
      }}
      .vram-wall {{
        display: grid;
        grid-template-columns: 1fr 90px 1fr;
        gap: 28px;
        align-items: center;
      }}
      .meter {{
        position: relative;
        height: 430px;
        border: 1px solid rgba(255, 92, 92, 0.72);
        border-radius: 8px;
        background: rgba(23, 12, 12, 0.75);
        overflow: hidden;
      }}
      .meter.roomy {{
        border-color: rgba(118, 185, 0, 0.72);
        background: rgba(9, 20, 13, 0.75);
      }}
      .meter-fill {{
        position: absolute;
        left: 0;
        right: 0;
        bottom: 0;
        background: #FF5C5C;
      }}
      .fill-8 {{ height: 96%; }}
      .fill-12 {{ height: 70%; background: #76B900; }}
      .meter b {{
        position: absolute;
        left: 24px;
        bottom: 24px;
        font-family: "JetBrains Mono", monospace;
        font-size: 28px;
        z-index: 2;
      }}
      .spill-arrow {{
        height: 8px;
        background: #F5A524;
      }}
      .ram-label {{
        position: absolute;
        bottom: 62px;
        left: 0;
        right: 0;
        text-align: center;
        font-family: "JetBrains Mono", monospace;
        color: #A8B5A0;
        font-size: 24px;
      }}
      .tool-grid {{
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 18px;
        align-items: stretch;
      }}
      .tool-card {{
        border: 1px solid rgba(118, 185, 0, 0.34);
        border-radius: 8px;
        background: rgba(9, 17, 14, 0.94);
        padding: 36px 26px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        min-height: 360px;
      }}
      .tool-card strong {{
        font-size: 38px;
        line-height: 1.02;
      }}
      .tool-card span {{
        font-family: "JetBrains Mono", monospace;
        font-size: 24px;
        color: #A8B5A0;
      }}
      .tool-card b {{
        font-family: "JetBrains Mono", monospace;
        font-size: 34px;
        color: #76B900;
      }}
      .noisy-scan {{
        display: grid;
        grid-template-columns: 1fr 0.7fr;
        gap: 30px;
        align-items: center;
      }}
      .scan-page {{
        height: 520px;
        border: 1px solid rgba(242, 245, 234, 0.42);
        border-radius: 8px;
        padding: 44px;
        background:
          repeating-linear-gradient(8deg, rgba(245, 165, 36, 0.10) 0 6px, rgba(8, 11, 10, 0) 6px 19px),
          rgba(242, 245, 234, 0.06);
      }}
      .scan-page span {{
        display: block;
        height: 18px;
        margin-bottom: 28px;
        background: rgba(242, 245, 234, 0.5);
      }}
      .model-demand {{
        font-size: 118px;
        font-weight: 900;
        color: #FF5C5C;
      }}
      .limit-line {{
        position: absolute;
        right: 0;
        bottom: 110px;
        font-family: "JetBrains Mono", monospace;
        font-size: 28px;
        color: #F5A524;
      }}
      .quant-flow {{
        display: grid;
        grid-template-columns: 1fr 0.8fr 1fr;
        gap: 24px;
        align-items: center;
      }}
      .quant-box {{
        height: 300px;
        border: 1px solid rgba(168, 181, 160, 0.34);
        border-radius: 8px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-family: "JetBrains Mono", monospace;
        font-size: 74px;
        font-weight: 900;
      }}
      .quant-box.big {{ color: #FF5C5C; }}
      .quant-box.fit {{ color: #76B900; }}
      .quant-arrow {{
        height: 112px;
        border-top: 2px solid #2D9CDB;
        border-bottom: 2px solid #2D9CDB;
        display: flex;
        align-items: center;
        justify-content: center;
        font-family: "JetBrains Mono", monospace;
        font-size: 28px;
        color: #2D9CDB;
      }}
      .llama-label {{
        position: absolute;
        bottom: 112px;
        left: 0;
        right: 0;
        text-align: center;
        font-family: "JetBrains Mono", monospace;
        font-size: 26px;
        color: #A8B5A0;
      }}
      .future-orbit {{
        display: flex;
        align-items: center;
        justify-content: center;
      }}
      .device-frame {{
        width: 380px;
        height: 520px;
        border: 2px solid #76B900;
        border-radius: 34px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        background: rgba(9, 18, 13, 0.9);
        position: relative;
        z-index: 2;
      }}
      .device-frame span {{
        font-family: "JetBrains Mono", monospace;
        font-size: 26px;
        color: #A8B5A0;
      }}
      .device-frame b {{
        margin-top: 20px;
        font-size: 68px;
        color: #F2F5EA;
      }}
      .data-routes {{
        position: absolute;
        inset: 70px;
        border: 1px solid rgba(45, 156, 219, 0.34);
        border-radius: 8px;
        z-index: 1;
      }}
      .data-routes i {{
        position: absolute;
        height: 2px;
        width: 270px;
        background: #2D9CDB;
      }}
      .data-routes i:nth-child(1) {{ left: 40px; top: 92px; }}
      .data-routes i:nth-child(2) {{ right: 40px; top: 188px; }}
      .data-routes i:nth-child(3) {{ left: 84px; bottom: 154px; }}
      .data-routes i:nth-child(4) {{ right: 82px; bottom: 92px; }}
      .pocket-note {{
        position: absolute;
        bottom: 68px;
        left: 0;
        right: 0;
        text-align: center;
        font-family: "JetBrains Mono", monospace;
        font-size: 28px;
        color: #76B900;
        z-index: 3;
      }}
      #caption-layer {{
        position: absolute;
        z-index: 40;
        left: 0;
        right: 0;
        bottom: 52px;
        height: 126px;
        display: flex;
        align-items: center;
        justify-content: center;
        pointer-events: none;
      }}
      .caption-group {{
        position: absolute;
        inset: 0;
        display: flex;
        align-items: center;
        justify-content: center;
        opacity: 0;
        visibility: hidden;
      }}
      .caption-text {{
        max-width: 1540px;
        min-height: 72px;
        border: 1px solid rgba(118, 185, 0, 0.42);
        border-radius: 8px;
        padding: 16px 28px;
        background: rgba(8, 11, 10, 0.88);
        box-shadow: 0 0 0 1px rgba(45, 156, 219, 0.12), 0 16px 44px rgba(0, 0, 0, 0.34);
        color: #F2F5EA;
        font-size: 44px;
        line-height: 1.14;
        font-weight: 800;
        text-align: center;
        overflow: visible;
      }}
      .wipe {{
        position: absolute;
        inset: 0;
        z-index: 80;
        width: 1920px;
        height: 1080px;
        pointer-events: none;
        transform: translateX(-1920px);
      }}
      #wipe-a {{ background: #76B900; }}
      #wipe-b {{ background: #0D1612; }}
      #wipe-c {{ background: #F5A524; }}
    </style>
  </head>
  <body>
    <div
      id="root"
      data-composition-id="main"
      data-start="0"
      data-duration="{AUDIO_DURATION:.2f}"
      data-width="1920"
      data-height="1080"
    >
      <audio
        id="narration"
        data-start="0"
        data-duration="{AUDIO_DURATION:.2f}"
        data-track-index="0"
        data-volume="1"
        src="{html.escape(AUDIO_FILE)}"
      ></audio>
      {scenes_html}
      <div id="caption-layer" aria-hidden="true"></div>
      <div id="wipe-a" class="wipe" data-layout-ignore></div>
      <div id="wipe-b" class="wipe" data-layout-ignore></div>
      <div id="wipe-c" class="wipe" data-layout-ignore></div>
    </div>

    <script>
      window.__timelines = window.__timelines || {{}};
      var DURATION = {AUDIO_DURATION:.2f};
      var SCENES = {scenes_js};
      var GROUPS = {groups_js};
      var captionLayer = document.getElementById("caption-layer");

      GROUPS.forEach(function (group, index) {{
        var wrap = document.createElement("div");
        wrap.className = "caption-group";
        wrap.id = "caption-" + index;

        var text = document.createElement("div");
        text.className = "caption-text";
        text.textContent = group.text;
        wrap.appendChild(text);
        captionLayer.appendChild(wrap);

        var baseSize = group.text.length > 120 ? 30 : group.text.length > 92 ? 34 : group.text.length > 66 ? 38 : 44;
        text.style.fontSize = baseSize + "px";
        if (window.__hyperframes && window.__hyperframes.fitTextFontSize) {{
          var fit = window.__hyperframes.fitTextFontSize(group.text, {{
            maxWidth: 1500,
            baseFontSize: baseSize,
            minFontSize: 30,
            fontFamily: "JetBrains Mono",
            fontWeight: 800,
            step: 2
          }});
          text.style.fontSize = fit.fontSize + "px";
        }}
      }});

      var tl = gsap.timeline({{ paused: true }});
      gsap.defaults({{ overwrite: "auto" }});

      function blockTransition(oldSelector, newSelector, time) {{
        tl.set("#wipe-a", {{ x: -1920 }}, time - 0.01);
        tl.set("#wipe-b", {{ x: -1920 }}, time - 0.01);
        tl.set("#wipe-c", {{ x: -1920 }}, time - 0.01);
        tl.to("#wipe-a", {{ x: 0, duration: 0.25, ease: "power3.inOut" }}, time);
        tl.to("#wipe-b", {{ x: 0, duration: 0.25, ease: "power3.inOut" }}, time + 0.05);
        tl.to("#wipe-c", {{ x: 0, duration: 0.25, ease: "power3.inOut" }}, time + 0.10);
        tl.set(oldSelector, {{ opacity: 0 }}, time + 0.23);
        tl.set(newSelector, {{ opacity: 1 }}, time + 0.23);
        tl.to("#wipe-a", {{ x: 1920, duration: 0.25, ease: "power3.inOut" }}, time + 0.30);
        tl.to("#wipe-b", {{ x: 1920, duration: 0.25, ease: "power3.inOut" }}, time + 0.35);
        tl.to("#wipe-c", {{ x: 1920, duration: 0.25, ease: "power3.inOut" }}, time + 0.40);
      }}

      function enterScene(selector, start, variant) {{
        var titleVars = [
          {{ y: 78, opacity: 0 }},
          {{ x: -82, opacity: 0 }},
          {{ scale: 0.94, opacity: 0 }},
          {{ y: -64, opacity: 0 }},
          {{ x: 76, opacity: 0 }},
          {{ rotationX: -12, opacity: 0 }},
          {{ scale: 1.06, opacity: 0 }},
          {{ y: 58, opacity: 0 }}
        ];
        var visualVars = [
          {{ scale: 0.9, opacity: 0 }},
          {{ x: 70, opacity: 0 }},
          {{ y: 50, opacity: 0 }},
          {{ scale: 1.08, opacity: 0 }},
          {{ x: -70, opacity: 0 }},
          {{ rotation: -3, opacity: 0 }},
          {{ y: -42, opacity: 0 }},
          {{ scale: 0.92, opacity: 0 }}
        ];
        tl.from(selector + " .eyebrow", {{ x: -48, opacity: 0, duration: 0.38, ease: "expo.out" }}, start + 0.18);
        tl.from(selector + " .timecode", {{ x: 42, opacity: 0, duration: 0.34, ease: "sine.out" }}, start + 0.22);
        tl.from(selector + " .title", Object.assign({{ duration: 0.62, ease: "power4.out" }}, titleVars[variant]), start + 0.30);
        tl.from(selector + " .subtitle", {{ y: 30, opacity: 0, duration: 0.48, ease: "circ.out" }}, start + 0.56);
        tl.from(selector + " .visual-core", Object.assign({{ duration: 0.70, ease: "back.out(1.15)" }}, visualVars[variant]), start + 0.42);
        tl.from(selector + " .metric", {{ y: 28, opacity: 0, rotationX: -8, duration: 0.42, ease: "power3.out", stagger: 0.08 }}, start + 0.74);
        tl.from(selector + " .data-line", {{ scaleX: 0.72, duration: 0.38, ease: "expo.out", stagger: 0.06, transformOrigin: "left center" }}, start + 0.82);
      }}

      SCENES.forEach(function (scene, index) {{
        enterScene("#" + scene.id, scene.start, index);
        if (index > 0) {{
          blockTransition("#" + SCENES[index - 1].id, "#" + scene.id, Math.max(0.2, scene.start - 0.34));
        }}
      }});

      var sweepRepeats = Math.max(0, Math.floor(DURATION / 7) - 1);
      var pulseRepeats = Math.max(0, Math.floor(DURATION / 1.8) - 1);
      tl.to(".scan-sweep", {{ x: 720, duration: 7, repeat: sweepRepeats, yoyo: true, ease: "sine.inOut" }}, 0.2);
      tl.to(".memory-cell.active, .gpu-row i, .data-routes i", {{ opacity: 0.42, duration: 1.8, repeat: pulseRepeats, yoyo: true, ease: "sine.inOut", stagger: {{ each: 0.08, from: "center" }} }}, 0.4);
      tl.to(".page-c, .scan-page", {{ y: -12, duration: 3.4, repeat: Math.max(0, Math.floor(DURATION / 3.4) - 1), yoyo: true, ease: "sine.inOut" }}, 0.6);
      tl.to(".meter-fill", {{ opacity: 0.72, duration: 2.4, repeat: Math.max(0, Math.floor(DURATION / 2.4) - 1), yoyo: true, ease: "sine.inOut" }}, 0.3);

      GROUPS.forEach(function (group, index) {{
        var el = "#caption-" + index;
        var span = Math.max(0.2, group.end - group.start);
        var enterDur = Math.min(0.18, Math.max(0.08, span * 0.35));
        var exitStart = Math.max(group.start + enterDur + 0.02, group.end - 0.12);
        tl.set(el, {{ visibility: "visible", opacity: 0 }}, group.start);
        tl.fromTo(el, {{ y: 18, scale: 0.985, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: enterDur, ease: "power3.out" }}, group.start);
        tl.to(el, {{ opacity: 0, scale: 0.985, duration: 0.10, ease: "power2.in" }}, exitStart);
        tl.set(el, {{ opacity: 0, visibility: "hidden" }}, group.end);
      }});

      GROUPS.forEach(function (group, index) {{
        var el = document.getElementById("caption-" + index);
        if (!el) return;
        tl.seek(group.end + 0.01);
        var computed = window.getComputedStyle(el);
        if (computed.opacity !== "0" && computed.visibility !== "hidden") {{
          console.warn("[caption-lint] group " + index + " still visible at t=" + (group.end + 0.01).toFixed(2) + "s");
        }}
      }});
      tl.seek(0);

      tl.to("#scene-8 .scene-content, #caption-layer", {{ opacity: 0, duration: 0.8, ease: "power2.in" }}, DURATION - 0.9);
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
    (PROJECT_DIR / "index.html").write_text(index_html, encoding="utf-8")


if __name__ == "__main__":
    main()
