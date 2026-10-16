#!/usr/bin/env python3
"""Expand shorthand diagram JSON into canonical .excalidraw files.

The MCP create_view format allows a `label` shorthand on shapes and minimal
text elements. excalidraw.com's importer needs fully-formed elements: text
needs containerId/fontFamily/lineHeight, containers need boundElements, etc.
This script does that expansion so the files open with text intact.
"""
import json, os, sys

DIR = os.path.dirname(os.path.abspath(__file__))
_seed = [1000]
def seed():
    _seed[0] += 7
    return _seed[0]

FONT = 1  # 1=hand-drawn (Virgil), 2=normal, 3=code
LH = 1.25

def char_w(fs):       # rough glyph width
    return fs * 0.55

def text_dims(text, fs):
    lines = text.split("\n")
    w = max((len(l) for l in lines), default=1) * char_w(fs)
    h = len(lines) * fs * LH
    return w, h

def base(el_id, x, y, w, h, stroke="#1e1e1e", bg="transparent",
         fill="solid", sw=2, opacity=100, roundness=None):
    return {
        "id": el_id, "x": x, "y": y, "width": w, "height": h, "angle": 0,
        "strokeColor": stroke, "backgroundColor": bg, "fillStyle": fill,
        "strokeWidth": sw, "strokeStyle": "solid", "roughness": 1,
        "opacity": opacity, "groupIds": [], "frameId": None,
        "roundness": roundness, "seed": seed(), "version": 1,
        "versionNonce": seed(), "isDeleted": False, "boundElements": None,
        "updated": 1, "link": None, "locked": False,
    }

def make_text(el_id, x, y, w, h, text, fs, color, container=None,
              align="left", valign="top"):
    t = base(el_id, x, y, w, h, stroke=color)
    t.update({
        "type": "text", "text": text, "originalText": text,
        "fontSize": fs, "fontFamily": FONT, "textAlign": align,
        "verticalAlign": valign, "containerId": container,
        "lineHeight": LH, "baseline": int(fs * 0.8),
    })
    return t

def expand(src):
    out = []
    for e in src["elements"]:
        et = e["type"]
        if et in ("rectangle", "ellipse", "diamond"):
            rnd = e.get("roundness")
            shp = base(e["id"], e["x"], e["y"], e["width"], e["height"],
                       stroke=e.get("strokeColor", "#1e1e1e"),
                       bg=e.get("backgroundColor", "transparent"),
                       fill=e.get("fillStyle", "solid"),
                       sw=e.get("strokeWidth", 2),
                       opacity=e.get("opacity", 100), roundness=rnd)
            shp["type"] = et
            lbl = e.get("label")
            if lbl:
                tid = e["id"] + "_t"
                fs = lbl.get("fontSize", 16)
                tw, th = text_dims(lbl["text"], fs)
                tx = e["x"] + (e["width"] - tw) / 2
                ty = e["y"] + (e["height"] - th) / 2
                txt = make_text(tid, tx, ty, tw, th, lbl["text"], fs,
                                lbl.get("strokeColor", "#1e1e1e"),
                                container=e["id"], align="center",
                                valign="middle")
                shp["boundElements"] = [{"type": "text", "id": tid}]
                out.append(shp)
                out.append(txt)
            else:
                out.append(shp)
        elif et == "text":
            fs = e.get("fontSize", 16)
            tw, th = text_dims(e["text"], fs)
            out.append(make_text(e["id"], e["x"], e["y"], tw, th, e["text"],
                                  fs, e.get("strokeColor", "#1e1e1e")))
        elif et == "arrow":
            pts = e["points"]
            xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
            w = max(xs) - min(xs); h = max(ys) - min(ys)
            a = base(e["id"], e["x"], e["y"], w, h,
                     stroke=e.get("strokeColor", "#1e1e1e"),
                     sw=e.get("strokeWidth", 2))
            a["type"] = "arrow"
            a["strokeStyle"] = e.get("strokeStyle", "solid")
            a["points"] = pts
            a["lastCommittedPoint"] = None
            a["startBinding"] = None
            a["endBinding"] = None
            a["startArrowhead"] = None
            a["endArrowhead"] = e.get("endArrowhead", "arrow")
            a["roundness"] = {"type": 2}
            out.append(a)
            lbl = e.get("label")
            if lbl:
                tid = e["id"] + "_t"
                fs = lbl.get("fontSize", 14)
                tw, th = text_dims(lbl["text"], fs)
                mx = e["x"] + (pts[0][0] + pts[-1][0]) / 2 - tw / 2
                my = e["y"] + (pts[0][1] + pts[-1][1]) / 2 - th / 2
                # small white-ish backing not added; place text above line
                out.append(make_text(tid, mx, my - th/2, tw, th, lbl["text"],
                                      fs, "#1e1e1e"))
    return out

def build(name):
    with open(os.path.join(DIR, name + ".src.json")) as f:
        src = json.load(f)
    doc = {
        "type": "excalidraw", "version": 2,
        "source": "https://excalidraw.com", "elements": expand(src),
        "appState": {"viewBackgroundColor": "#ffffff", "gridSize": None},
        "files": {},
    }
    outpath = os.path.join(DIR, name + ".excalidraw")
    with open(outpath, "w") as f:
        json.dump(doc, f, indent=2)
    print(f"wrote {outpath}  ({len(doc['elements'])} elements)")

import glob
names = sorted(os.path.basename(p)[:-len(".src.json")]
               for p in glob.glob(os.path.join(DIR, "*.src.json")))
for n in names:
    build(n)
