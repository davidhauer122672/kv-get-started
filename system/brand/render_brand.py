import math, os, io
import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont

F = '/home/claude/brand/fonts/'
OUT = '/home/claude/brand/out/'
os.makedirs(OUT, exist_ok=True)

def font(name, size, var=None):
    f = ImageFont.truetype(F + name, size)
    if var:
        try: f.set_variation_by_axes(var)
        except Exception: pass
    return f
DISPLAY = 'Italiana-Regular.ttf'
SERIF = 'CormorantGaramond%5Bwght%5D.ttf'
SERIF_I = 'CormorantGaramond-Italic%5Bwght%5D.ttf'
SANS = 'Montserrat%5Bwght%5D.ttf'

def hx(h):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4))

BRANDS = {
 'MSL': dict(name='MIND & SLEEP LAB', short='M·S', tag='Better evenings. Deeper sleep. Research first.',
            bg='#0B1626', bg2='#162A45', gold='#CFB07A', ink='#F3EDE2'),
 'GBL': dict(name='GLOW & BROW LAB', short='G·B', tag='Effortless beauty that works with your age.',
            bg='#151012', bg2='#2E1F22', gold='#D8A48F', ink='#F6E9E3'),
 'CEC': dict(name='CALM EVENING CLUB', short='C·E', tag='Slow evenings. Soft light. Good company.',
            bg='#13241E', bg2='#22392F', gold='#E0AA63', ink='#F4EEDF'),
 'CK':  dict(name='COASTALKEY', short='CK', tag='DIGITAL STUDIO',
            bg='#0A0A0B', bg2='#1B1A17', gold='#C9A96E', ink='#F2ECE0'),
}

def bg_grad(ctx, w, h, b):
    g = cairo.RadialGradient(w*0.5, h*0.42, 0, w*0.5, h*0.5, max(w, h)*0.75)
    g.add_color_stop_rgb(0, *hx(b['bg2'])); g.add_color_stop_rgb(1, *hx(b['bg']))
    ctx.set_source(g); ctx.paint()

def gold_src(ctx, cx, cy, r, b):
    g = cairo.LinearGradient(cx - r, cy - r, cx + r, cy + r)
    c = hx(b['gold']); light = tuple(min(1, v*1.25 + 0.08) for v in c); dark = tuple(v*0.72 for v in c)
    g.add_color_stop_rgb(0, *dark); g.add_color_stop_rgb(0.45, *light); g.add_color_stop_rgb(1, *dark)
    return g

def mark(ctx, key, cx, cy, R, b, ring=True):
    """Draw the page symbol centred at cx,cy inside radius R."""
    ctx.save(); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    src = gold_src(ctx, cx, cy, R, b)
    if ring:
        ctx.set_source(src); ctx.set_line_width(R*0.022); ctx.arc(cx, cy, R, 0, 2*math.pi); ctx.stroke()
        ctx.set_line_width(R*0.008); ctx.arc(cx, cy, R*0.94, 0, 2*math.pi); ctx.stroke()
    ctx.set_source(src)
    if key == 'MSL':  # crescent moon + star
        r = R*0.46; ox = cx - R*0.08; oy = cy - R*0.04
        ctx.push_group()
        ctx.set_source(src); ctx.arc(ox, oy, r, 0, 2*math.pi); ctx.fill()
        ctx.set_operator(cairo.OPERATOR_CLEAR); ctx.arc(ox + r*0.45, oy - r*0.28, r*0.84, 0, 2*math.pi); ctx.fill()
        ctx.pop_group_to_source(); ctx.paint(); ctx.set_source(src)
        sx, sy, s = cx + R*0.26, cy - R*0.02, R*0.10
        ctx.move_to(sx, sy - s)
        for i in range(1, 8):
            a = -math.pi/2 + i*math.pi/4; rr = s if i % 2 == 0 else s*0.28
            ctx.line_to(sx + rr*math.cos(a), sy + rr*math.sin(a))
        ctx.close_path(); ctx.fill()
    elif key == 'GBL':  # tapered brow arch + sparkle
        w = R*0.70; y0 = cy + R*0.04
        ctx.move_to(cx - w, y0 + R*0.10)
        ctx.curve_to(cx - w*0.45, y0 - R*0.30, cx + w*0.25, y0 - R*0.36, cx + w, y0 - R*0.02)
        ctx.curve_to(cx + w*0.30, y0 - R*0.12, cx - w*0.40, y0 - R*0.08, cx - w, y0 + R*0.10)
        ctx.close_path(); ctx.fill()
        sx, sy, s = cx + R*0.0, cy + R*0.36, R*0.15
        ctx.move_to(sx, sy - s); ctx.curve_to(sx + s*0.12, sy - s*0.12, sx + s*0.12, sy - s*0.12, sx + s, sy)
        ctx.curve_to(sx + s*0.12, sy + s*0.12, sx + s*0.12, sy + s*0.12, sx, sy + s)
        ctx.curve_to(sx - s*0.12, sy + s*0.12, sx - s*0.12, sy + s*0.12, sx - s, sy)
        ctx.curve_to(sx - s*0.12, sy - s*0.12, sx - s*0.12, sy - s*0.12, sx, sy - s); ctx.fill()
    elif key == 'CEC':  # half sun over horizon lines
        r = R*0.40; hy = cy + R*0.10
        ctx.move_to(cx - r, hy); ctx.arc(cx, hy, r, math.pi, 2*math.pi); ctx.close_path(); ctx.fill()
        ctx.set_line_width(R*0.035)
        for i, wfrac in enumerate((0.62, 0.44, 0.26)):
            y = hy + R*0.11 + i*R*0.11; ww = R*wfrac
            ctx.move_to(cx - ww, y); ctx.line_to(cx + ww, y); ctx.stroke()
    elif key == 'CK':  # key with wave bow
        ctx.set_line_width(R*0.055)
        bx, by, br = cx - R*0.28, cy, R*0.24
        ctx.arc(bx, by, br, 0, 2*math.pi); ctx.stroke()
        ctx.set_line_width(R*0.03)
        ctx.move_to(bx - br*0.62, by + br*0.05)
        ctx.curve_to(bx - br*0.25, by - br*0.40, bx + br*0.05, by + br*0.45, bx + br*0.62, by - br*0.05); ctx.stroke()
        ctx.set_line_width(R*0.055)
        ctx.move_to(bx + br, by); ctx.line_to(cx + R*0.56, by); ctx.stroke()
        for x, d in ((cx + R*0.40, 0.17), (cx + R*0.52, 0.11)):
            ctx.move_to(x, by); ctx.line_to(x, by + R*d); ctx.stroke()
    ctx.restore()

def to_pil(surf):
    buf = io.BytesIO(); surf.write_to_png(buf); buf.seek(0); return Image.open(buf).convert('RGB')

def text_c(d, xy, s, f, fill, tracking=0):
    if tracking:
        widths = [d.textlength(ch, font=f) for ch in s]
        total = sum(widths) + tracking*(len(s) - 1)
        x = xy[0] - total/2
        for ch, w in zip(s, widths):
            d.text((x, xy[1]), ch, font=f, fill=fill, anchor='lm'); x += w + tracking
    else:
        d.text(xy, s, font=f, fill=fill, anchor='mm')

def rgb(h): return tuple(int(v*255) for v in hx(h))

def avatar(key, size=1080):
    b = BRANDS[key]
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, size, size); c = cairo.Context(s)
    bg_grad(c, size, size, b)
    mark(c, key, size/2, size*0.44, size*0.30, b, ring=False)
    # outer hairline ring sits inside circle crop
    c.set_source(gold_src(c, size/2, size/2, size*0.44, b)); c.set_line_width(size*0.006)
    c.arc(size/2, size/2, size*0.445, 0, 2*math.pi); c.stroke()
    im = to_pil(s); d = ImageDraw.Draw(im)
    lbl = b['short'] if key != 'CK' else 'COASTALKEY'
    text_c(d, (size/2, size*0.735), lbl, font(DISPLAY, int(size*(0.075 if key != 'CK' else 0.062))), rgb(b['ink']),
           tracking=int(size*0.012))
    return im

def banner(key, w, h, safe_h, profile_gap=False):
    b = BRANDS[key]
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s)
    bg_grad(c, w, h, b)
    # fine gold rules
    src = gold_src(c, w/2, h/2, w/2, b); c.set_source(src)
    c.set_line_width(max(2, h*0.004))
    cy = h/2
    mk = safe_h*0.20
    mark(c, key, w/2, cy - safe_h*0.20, mk, b, ring=True)
    for sign in (-1, 1):
        c.move_to(w/2 + sign*safe_h*0.30, cy - safe_h*0.20); c.line_to(w/2 + sign*safe_h*1.10, cy - safe_h*0.20); c.stroke()
    im = to_pil(s); d = ImageDraw.Draw(im)
    text_c(d, (w/2, cy + safe_h*0.12), b['name'], font(DISPLAY, int(safe_h*0.17)), rgb(b['ink']), tracking=int(safe_h*0.03))
    sub = b['tag'] if key != 'CK' else 'DIGITAL STUDIO'
    f = font(SERIF_I, int(safe_h*0.085), [500]) if key != 'CK' else font(SANS, int(safe_h*0.06), [300])
    text_c(d, (w/2, cy + safe_h*0.32), sub, f, rgb(b['gold']), tracking=0 if key != 'CK' else int(safe_h*0.03))
    return im

if __name__ == '__main__':
    for k in BRANDS:
        avatar(k).save(OUT + f'{k}_avatar.png')
        banner(k, 1640, 624, 460).save(OUT + f'{k}_fb_cover.png')
        banner(k, 2560, 1440, 423).save(OUT + f'{k}_yt_banner.png')
    print('done')
