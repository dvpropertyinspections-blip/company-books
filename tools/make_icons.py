#!/usr/bin/env python3
"""Draws the app icons: build/icon.png (Windows), build/icon-android.png and electron/icon.png."""
import pathlib, cairocffi as cairo
ROOT = pathlib.Path(__file__).resolve().parent.parent
def draw(path, size=512, rounded=True):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, size, size); c = cairo.Context(s); c.scale(size/512, size/512)
    r = 112 if rounded else 0
    c.new_sub_path(); c.arc(512-r,r,r,-1.5708,0) if r else c.move_to(512,0); c.arc(512-r,512-r,r,0,1.5708) if r else c.line_to(512,512)
    c.arc(r,512-r,r,1.5708,3.1416) if r else c.line_to(0,512); c.arc(r,r,r,3.1416,4.7124) if r else c.line_to(0,0); c.close_path()
    g = cairo.LinearGradient(0,0,0,512); g.add_color_stop_rgb(0,0,.74,.44); g.add_color_stop_rgb(1,0,.56,.33); c.set_source(g); c.fill()
    # ledger page
    c.set_source_rgb(1,1,1); c.rectangle(136,104,240,304); c.fill()
    c.set_source_rgb(0,.66,.38); c.rectangle(136,104,240,56); c.fill()
    c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i,(w) in enumerate([150,110,150,90]):
        y=200+i*48; c.set_source_rgb(.82,.88,.85); c.move_to(170,y); c.line_to(170+w,y); c.stroke()
    # check mark
    c.set_source_rgb(0,.66,.38); c.set_line_width(26); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(262,356); c.line_to(300,392); c.line_to(372,312); c.stroke()
    s.write_to_png(str(path))
for p in ['build/icon.png','build/icon-android.png','electron/icon.png']:
    (ROOT/p).parent.mkdir(exist_ok=True); draw(ROOT/p); print('icon:', p)
