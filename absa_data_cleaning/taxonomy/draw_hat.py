"""Vẽ cây HAT taxonomy -> taxonomy/HAT_tree_<nganh>.png/.svg (cần Graphviz `dot` trong PATH).

Chạy:  python taxonomy/draw_hat.py
"""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from hat_nodes import TREES, VERSION  # noqa: E402

TITLE = {"do_dien_tu": "Điện tử", "thoi_trang": "Thời trang"}
FILL = {"universal": "#DCE8F8", "domain": "#FDE3C4"}  # nút gán nhãn; nút nhóm để trắng


def dot(g, nodes):
    L = [f'digraph "{g}" {{', "rankdir=LR; nodesep=0.12; ranksep=0.5; labelloc=t; fontsize=20; fontname=Arial;",
         f'label="HAT taxonomy v{VERSION} - {TITLE[g]}   (xanh = nút chung, cam = nút theo ngành, ô đậm = nút gán nhãn)";',
         "node [fontname=Arial fontsize=12 shape=box style=rounded]; edge [color=gray50 arrowsize=0.6];"]
    for n in nodes:
        k = "universal" if n["scope"] == "universal" else "domain"
        if n["is_assignable"]:
            a = f'style="rounded,filled" fillcolor="{FILL[k]}" penwidth=1.6'
        else:
            a = "style=rounded penwidth=0.8"
        lab = f'{n["aspect_name"]}\\n[{n["aspect_id"]}]'
        L.append(f'"{n["aspect_id"]}" [label="{lab}" {a}];')
        if n["parent_id"]:
            L.append(f'"{n["parent_id"]}" -> "{n["aspect_id"]}";')
    return "\n".join(L + ["}"])


if __name__ == "__main__":
    for g, nodes in TREES.items():
        out = Path(__file__).parent / f"HAT_tree_{g}"
        for fmt in ("png", "svg"):
            subprocess.run(["dot", f"-T{fmt}", "-Gdpi=130", "-o", f"{out}.{fmt}"], input=dot(g, nodes).encode("utf-8"), check=True)
        print("ok", out)
