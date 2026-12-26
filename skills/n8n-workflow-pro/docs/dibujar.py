#!/usr/bin/env python3
"""Dibuja un flujo de n8n como SVG.  Uso: python docs/dibujar.py flujo.json salida.svg"""
import html
import json
import sys
import textwrap

NOTA = {1: "#6b5212", 2: "#7a4b1e", 3: "#6b2323", 4: "#1f5a38", 5: "#23468f", 6: "#50307a", 7: "#3b3f46"}
ICONO = {"webhook": "⚡", "scheduleTrigger": "⏱", "errorTrigger": "⚠", "executeWorkflowTrigger": "▶", "if": "⑂",
         "filter": "⑂", "httpRequest": "↗", "respondToWebhook": "↩", "set": "✎", "code": "{ }", "agent": "★",
         "splitInBatches": "↻", "splitOut": "☰", "executeWorkflow": "⇉", "stopAndError": "✕"}


def texto(x, y, s, size=13, fill="#fff", anchor="middle", weight="400"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'font-weight="{weight}">{html.escape(s)}</text>')


def main(origen, destino):
    with open(origen, encoding="utf-8") as f:
        flujo = json.load(f)
    notas = [n for n in flujo["nodes"] if n["type"].endswith("stickyNote")]
    nodos = {n["name"]: n for n in flujo["nodes"] if not n["type"].endswith("stickyNote")}
    ia = {s for s, k in flujo["connections"].items() if any(t != "main" for t in k)}
    o, xs, ys = [], [], []
    for n in notas:
        x, y = n["position"]
        p = n["parameters"]
        w, h = p["width"], p["height"]
        xs += [x, x + w]
        ys += [y, y + h]
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{NOTA.get(p.get("color"), "#6b5212")}"/>')
        ty = y + 34
        for linea in p["content"].split("\n"):
            titulo = linea.startswith("#")
            limpia = linea.lstrip("# ").replace("**", "").replace("`", "")
            for parte in textwrap.wrap(limpia, max(20, int((w - 32) / (11 if titulo else 7.6)))) or [""]:
                o.append(texto(x + 16, ty, parte, 20 if titulo else 14, anchor="start", weight="700" if titulo else "400"))
                ty += 28 if titulo else 20
    for origen_n, tipos in flujo["connections"].items():
        ax, ay = nodos[origen_n]["position"]
        for tipo, salidas in tipos.items():
            for i, destinos in enumerate(salidas):
                for d in destinos or []:
                    bx, by = nodos[d["node"]]["position"]
                    if tipo != "main":
                        c = f"M{ax+48} {ay} C{ax+48} {ay-50} {bx+48} {by+146} {bx+48} {by+96}"
                        o.append(f'<path d="{c}" fill="none" stroke="#b7bcc6" stroke-width="2" stroke-dasharray="6 5"/>')
                        continue
                    sy = ay + 96 * (i + 1) / (len(salidas) + 1)
                    if bx > ax:
                        c = f"M{ax+96} {sy} C{ax+150} {sy} {bx-54} {by+48} {bx-6} {by+48}"
                    else:                                    # regreso de un bucle: por debajo
                        b = max(ay, by) + 175
                        c = f"M{ax+96} {sy} C{ax+170} {sy} {ax+170} {b} {ax+48} {b} L{bx+48} {b} C{bx-60} {b} {bx-60} {by+48} {bx-6} {by+48}"
                        ys.append(b)
                    o.append(f'<path d="{c}" fill="none" stroke="#b7bcc6" stroke-width="2" marker-end="url(#f)"/>')
    for nombre, n in nodos.items():
        x, y = n["position"]
        xs += [x - 60, x + 156]
        ys += [y, y + 160]
        r = 48 if nombre in ia else 12
        o.append(f'<rect x="{x}" y="{y}" width="96" height="96" rx="{r}" fill="#23262d" stroke="#d5d8de" stroke-width="2"/>')
        o.append(texto(x + 48, y + 61, "◆" if nombre in ia else ICONO.get(n["type"].split(".")[-1], "●"), 34, "#ff9b7a"))
        ty = y + 116
        for parte in textwrap.wrap(nombre, 20):
            o.append(texto(x + 48, ty, parte, 14, weight="700"))
            ty += 17
        if n.get("notesInFlow"):
            o.append(texto(x + 48, ty, n["notes"], 12, "#d5d8de"))
    x0, y0 = min(xs) - 30, min(ys) - 30
    w, h = max(xs) - x0 + 30, max(ys) - y0 + 30
    with open(destino, "w", encoding="utf-8", newline="\n") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} {y0} {w} {h}" width="{w}" height="{h}" role="img" '
                f'font-family="Segoe UI, Helvetica, Arial, sans-serif"><title>{html.escape(flujo["name"])}</title>'
                '<defs><marker id="f" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto">'
                '<path d="M0 0L8 4L0 8z" fill="#b7bcc6"/></marker></defs>'
                f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="14" fill="#15171c"/>' + "\n".join(o) + "</svg>\n")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
