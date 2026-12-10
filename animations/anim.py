"""Explainer inserts drawn with cairo. Each insert: (duration_s, draw(ctx, t))."""
import cairocffi as cairo, math, numpy as np

W, H = 1920, 1080
BLUE = (0x45/255, 0x89/255, 1); LBLUE = (0x78/255, 0xa9/255, 1)
BG = (0x0b/255, 0x12/255, 0x26/255)
GOLD = (0.98, 0.78, 0.25); GOLD_D = (0.78, 0.55, 0.10)
GREEN = (0.20, 0.75, 0.45); RED = (0.95, 0.33, 0.33)
WHITE = (1, 1, 1); SOFT = (0.78, 0.84, 0.95)
B = cairo.FONT_WEIGHT_BOLD; N = cairo.FONT_WEIGHT_NORMAL


def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return x*x*(3-2*x)
def eout(x): x = clamp(x); return 1-(1-x)**3
def win(t, a, b, fi=0.35, fo=0.35):
    """opacity of an element visible in [a,b] with fades"""
    if t < a or t > b: return 0.0
    return min(ease((t-a)/fi) if fi else 1, ease((b-t)/fo) if fo else 1)


def bg(c):
    g = cairo.LinearGradient(0, 0, W, H)
    g.add_color_stop_rgb(0, *BG); g.add_color_stop_rgb(1, 0.03, 0.16, 0.40)
    c.set_source(g); c.paint()
    c.set_source_rgba(1, 1, 1, 0.035); c.set_line_width(1)
    for x in range(0, W, 80): c.move_to(x, 0); c.line_to(x, H)
    for y in range(0, H, 80): c.move_to(0, y); c.line_to(W, y)
    c.stroke()


def text(c, t, x, y, size, weight=N, color=WHITE, a=1.0, align='left'):
    if a <= 0: return 0
    c.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, weight); c.set_font_size(size)
    e = c.text_extents(t)
    if align == 'center': x -= e[2]/2 + e[0]
    elif align == 'right': x -= e[2] + e[0]
    c.set_source_rgba(*color, a); c.move_to(x, y); c.show_text(t)
    return e[2]


def rrect(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x+w-r, y+r, r, -math.pi/2, 0); c.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    c.arc(x+r, y+h-r, r, math.pi/2, math.pi); c.arc(x+r, y+r, r, math.pi, 1.5*math.pi); c.close_path()


def kicker(c, t, label, a):
    text(c, label, 160, 170, 30, B, LBLUE, a)


def coin(c, cx, cy, r, phase, face=None, a=1.0, glow=0.0):
    """phase: spin angle (rad). face: '0'/'1' or None (derive from phase)."""
    sx = abs(math.cos(phase)); sx = max(sx, 0.06)
    if glow > 0:
        rg = cairo.RadialGradient(cx, cy, r*0.6, cx, cy, r*1.7)
        rg.add_color_stop_rgba(0, *LBLUE, 0.35*glow*a); rg.add_color_stop_rgba(1, *LBLUE, 0)
        c.set_source(rg); c.arc(cx, cy, r*1.7, 0, 2*math.pi); c.fill()
    c.save(); c.translate(cx, cy); c.scale(sx, 1)
    # edge (thickness)
    c.set_source_rgba(*GOLD_D, a); c.arc(0, 0, r, 0, 2*math.pi); c.fill()
    g = cairo.LinearGradient(-r, -r, r, r)
    g.add_color_stop_rgba(0, 1, 0.9, 0.5, a); g.add_color_stop_rgba(1, *GOLD, a)
    c.set_source(g); c.arc(0, 0, r*0.9, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*GOLD_D, a*0.8); c.set_line_width(4); c.arc(0, 0, r*0.75, 0, 2*math.pi); c.stroke()
    if face is None: face = '0' if math.cos(phase) >= 0 else '1'
    if sx > 0.35:
        c.select_font_face('Inter', 0, B); c.set_font_size(r*1.0)
        e = c.text_extents(face)
        c.set_source_rgba(0.35, 0.22, 0.02, a*clamp((sx-0.35)/0.3))
        c.move_to(-e[2]/2-e[0], e[3]/2); c.show_text(face)
    c.restore()


# ---------------- Insert A: qubits and entanglement (10.4 s) ----------------
def insert_a(c, t):
    bg(c)
    # Scene 1: bit vs qubit (0 - 3.6)
    a1 = win(t, 0.0, 3.6, 0.3, 0.35)
    if a1 > 0:
        kicker(c, t, 'QUANTUM IN 10 SECONDS', a1)
        text(c, 'A qubit is like a spinning coin', 160, 255, 64, B, WHITE, a1)
        # normal bit
        flip = 1 if (t % 2.0) > 1.0 else 0
        ph = 0 if flip == 0 else math.pi
        tt = (t % 1.0)
        if tt > 0.85: ph += (tt-0.85)/0.15*math.pi  # quick flip
        coin(c, 620, 600, 150, ph, None, a1)
        text(c, 'Normal bit', 620, 830, 40, B, WHITE, a1, 'center')
        text(c, 'Always 0 or 1', 620, 882, 32, N, SOFT, a1, 'center')
        coin(c, 1300, 600, 150, t*9.0, None, a1, glow=1)
        text(c, 'Qubit', 1300, 830, 40, B, LBLUE, a1, 'center')
        text(c, '0 and 1 at once, until you measure it', 1300, 882, 32, N, SOFT, a1, 'center')
    # Scene 2: entanglement (3.6 - 7.9)
    a2 = win(t, 3.6, 7.9, 0.35, 0.35)
    if a2 > 0:
        kicker(c, t, 'ENTANGLEMENT', a2)
        text(c, 'Two qubits linked together', 160, 255, 64, B, WHITE, a2)
        lt = t-3.6
        # spin, land 00 at 1.3s, spin again, land 11 at 3.0s
        def state(lt):
            if lt < 1.1: return None, lt*10
            if lt < 2.0: return '0', 0
            if lt < 2.8: return None, (lt-2.0)*10
            return '1', math.pi
        face, ph = state(lt)
        landed = face is not None
        cx1, cx2, cy = 700, 1220, 590
        # link
        pulse = 0.5+0.5*math.sin(t*8)
        c.set_source_rgba(*LBLUE, a2*(0.35+0.4*pulse)); c.set_line_width(10)
        c.move_to(cx1+150, cy); c.line_to(cx2-150, cy); c.stroke()
        for k in range(6):
            px = cx1+150+((t*260+k*62) % (cx2-cx1-300))
            c.set_source_rgba(1, 1, 1, a2*0.7); c.arc(px, cy, 5, 0, 2*math.pi); c.fill()
        coin(c, cx1, cy, 140, ph if not landed else (0 if face == '0' else 0), face, a2, glow=0 if landed else 1)
        coin(c, cx2, cy, 140, (ph+0.6) if not landed else 0, face, a2, glow=0 if landed else 1)
        if landed:
            la = a2*eout((lt-(1.1 if face == '0' else 2.8))/0.25)
            res = '00' if face == '0' else '11'
            rrect(c, 960-120, 770, 240, 74, 37); c.set_source_rgba(*GREEN, la); c.fill()
            text(c, f'Both {face}  =  {res}', 960, 820, 34, B, WHITE, la, 'center')
        text(c, 'When you measure them, they always match: 00 or 11', 960, 925, 36, N, SOFT, a2, 'center')
    # Scene 3: bell state (7.9 - 10.4)
    a3 = win(t, 7.9, 10.4, 0.35, 0.4)
    if a3 > 0:
        kicker(c, t, 'TODAY', a3)
        text(c, 'This pair is called a Bell state', 160, 255, 64, B, WHITE, a3)
        rows = [('H gate', 'spins the first coin (50/50)', BLUE),
                ('CNOT gate', 'links the second coin to the first', GREEN),
                ('Measure', 'look at both coins: 00 or 11', GOLD_D)]
        for i, (k, v, col) in enumerate(rows):
            ra = a3*eout((t-7.9-0.25*i)/0.4)
            y = 430+i*150
            rrect(c, 160, y, 1600, 118, 18); c.set_source_rgba(1, 1, 1, 0.06*ra/max(a3, 1e-3)*a3); c.fill()
            c.set_source_rgba(*col, ra); c.rectangle(160, y, 10, 118); c.fill()
            text(c, k, 210, y+75, 44, B, WHITE, ra)
            text(c, v, 640, y+75, 38, N, SOFT, ra)


# ---------------- Insert B: simulator vs real hardware (8.0 s) ----------------
def laptop(c, cx, cy, a):
    c.set_source_rgba(*SOFT, a); c.set_line_width(8)
    rrect(c, cx-150, cy-110, 300, 190, 14); c.stroke()
    c.set_source_rgba(*SOFT, a); rrect(c, cx-190, cy+90, 380, 24, 10); c.fill()
    # little perfect bars on screen
    for i, h in enumerate([110, 0, 0, 110]):
        if h: c.set_source_rgba(*GREEN, a); c.rectangle(cx-105+i*55, cy+55-h, 40, h); c.fill()


def chip(c, cx, cy, a, t):
    c.set_source_rgba(*LBLUE, a); c.set_line_width(6)
    for i in range(5):
        o = -100+i*50
        for (x1, y1, x2, y2) in [(cx+o, cy-125, cx+o, cy-150), (cx+o, cy+125, cx+o, cy+150),
                                 (cx-125, cy+o, cx-150, cy+o), (cx+125, cy+o, cx+150, cy+o)]:
            c.move_to(x1, y1); c.line_to(x2, y2)
    c.stroke()
    rrect(c, cx-125, cy-125, 250, 250, 18); c.set_source_rgba(0.08, 0.15, 0.32, a); c.fill_preserve()
    c.set_source_rgba(*LBLUE, a); c.stroke()
    for i in range(3):
        for j in range(3):
            x, y = cx-70+i*70, cy-70+j*70
            jit = 0.5+0.5*math.sin(t*11+i*3.1+j*1.7)
            c.set_source_rgba(*LBLUE, a*(0.45+0.55*jit)); c.arc(x, y, 14, 0, 2*math.pi); c.fill()
    # noise sparks
    rng = np.random.default_rng(int(t*12))
    for _ in range(5):
        x, y = cx+rng.uniform(-170, 170), cy+rng.uniform(-170, 170)
        c.set_source_rgba(*RED, a*0.9); c.arc(x, y, 5, 0, 2*math.pi); c.fill()


def insert_b(c, t):
    bg(c)
    a = win(t, 0, 8.0, 0.3, 0.4)
    kicker(c, t, 'NEXT STEP', a)
    text(c, 'From a simulator to a real quantum computer', 160, 255, 60, B, WHITE, a)
    for side in (0, 1):
        sa = a*eout((t-0.4-0.5*side)/0.5)
        x0 = 160+side*820
        off = (1-sa/max(a, 1e-3))*40 if a > 0 else 0
        rrect(c, x0, 340+off, 780, 600, 24); c.set_source_rgba(1, 1, 1, 0.06*sa); c.fill()
        if side == 0:
            laptop(c, x0+390, 510+off, sa)
            text(c, 'Simulator', x0+390, 720+off, 46, B, GREEN, sa, 'center')
            text(c, 'Runs on a normal computer', x0+390, 790+off, 32, N, SOFT, sa, 'center')
            text(c, 'Perfect maths, no errors', x0+390, 840+off, 32, N, SOFT, sa, 'center')
        else:
            chip(c, x0+390, 500+off, sa, t)
            text(c, 'Real quantum computer', x0+390, 720+off, 46, B, LBLUE, sa, 'center')
            text(c, 'ibm_marrakesh: 156 real qubits', x0+390, 790+off, 32, N, SOFT, sa, 'center')
            text(c, 'Very fragile, tiny errors = noise', x0+390, 840+off, 32, N, SOFT, sa, 'center')


# ---------------- Insert C: what the result means (9.0 s) ----------------
SIM = [2005, 0, 0, 1995]; HW = [1932, 57, 62, 1949]


def bars(c, x0, y0, w, h, data, title, col, t0, t, a, highlight=False):
    text(c, title, x0, y0-75, 38, B, col, a)
    base = y0+h; n = 4; gap = w/n
    c.set_source_rgba(1, 1, 1, 0.25*a); c.set_line_width(2); c.move_to(x0, base); c.line_to(x0+w, base); c.stroke()
    g = eout((t-t0)/1.0)
    for i, v in enumerate(data):
        bh = h*(v/2100)*g
        bx = x0+i*gap+gap*0.2; bw = gap*0.6
        isn = i in (1, 2)
        colr = RED if (isn and highlight) else col
        c.set_source_rgba(*colr, a); c.rectangle(bx, base-bh, bw, max(bh, 0)); c.fill()
        pct = f'{v/40:.1f}%'
        text(c, pct, bx+bw/2, base-bh-14, 28, B, WHITE, a*clamp((t-t0-0.6)/0.4), 'center')
        text(c, ['00', '01', '10', '11'][i], bx+bw/2, base+44, 30, N, SOFT, a, 'center')


def insert_c(c, t):
    bg(c)
    a = win(t, 0, 9.0, 0.3, 0.45)
    kicker(c, t, 'WHAT THE RESULTS MEAN', a)
    text(c, 'Same circuit, 4,000 runs each', 160, 255, 60, B, WHITE, a)
    bars(c, 170, 450, 700, 310, SIM, 'Simulator', GREEN, 0.3, t, a)
    bars(c, 1050, 450, 700, 310, HW, 'Real IBM quantum computer', LBLUE, 0.9, t, a, highlight=t > 2.4)
    s1 = a*eout((t-3.0)/0.4); s2 = a*eout((t-4.4)/0.4)
    c.set_source_rgba(*GREEN, s1); c.arc(190, 893, 12, 0, 2*math.pi); c.fill()
    text(c, '97% of real runs matched (00 or 11): entanglement works', 220, 905, 36, B, WHITE, s1)
    c.set_source_rgba(*RED, s2); c.arc(190, 963, 12, 0, 2*math.pi); c.fill()
    text(c, '3% were wrong (01 or 10): that is noise, the big challenge today', 220, 975, 36, N, SOFT, s2)


INSERTS = {'A': (10.4, insert_a), 'B': (8.0, insert_b), 'C': (9.0, insert_c)}


def render(name, t):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    INSERTS[name][1](c, t)
    s.flush()
    arr = np.frombuffer(s.get_data(), np.uint8).reshape(H, W, 4)
    return arr[:, :, :3].copy()  # BGR


if __name__ == '__main__':
    import cv2, sys
    shots = [('A', 1.5), ('A', 4.95), ('A', 6.9), ('A', 9.4), ('B', 4.0), ('C', 6.5)]
    tiles = [cv2.resize(render(n, t), (960, 540), interpolation=cv2.INTER_AREA) for n, t in shots]
    g = np.vstack([np.hstack(tiles[0:2]), np.hstack(tiles[2:4]), np.hstack(tiles[4:6])])
    cv2.imwrite('/home/claude/v2/anim_preview.jpg', g, [cv2.IMWRITE_JPEG_QUALITY, 88])
