"""Eagle Trace pocket book (3.5 x 7 in): cover + 18 hole pages + what to fix. Aerial = USDA NAIP 2023; lines/water/edge = OSM; bunkers traced from NAIP."""
import json, math, io, base64, html, os
from PIL import Image, ImageDraw, ImageFont
os.chdir('/tmp/claude-0/s/393309832847/scratchpad/pb')
import crop as C
exec(open('geo2.py').read().split("res = {'holes'")[0])
E = html.escape
H = json.load(open('book/holes.json'))
BKS = [[xy(p) for p in b['geometry']] for b in json.load(open('naip-bunkers.json'))['elements']]
FB = '/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-ExtraBold.ttf'
if not os.path.exists(FB): FB = '/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf'
K = 3                       # image px per css px
WMAX, HMAX = 148, 560
def font(px): return ImageFont.truetype(FB, int(px))
def label(d, xyp, txt, px, fill=(255, 255, 255), anchor='mm'):
    d.text(xyp, txt, font=font(px), fill=fill, anchor=anchor, stroke_width=max(2, int(px / 6)), stroke_fill=(14, 32, 24))
def hole_img(n):
    h = H[str(n)]; g = C.G[str(n)]; L = holes[int(n)]['line']; Lm = line_len(L); yds = h['yards']; t0 = Lm - yds
    XY = lambda t: xy({'lat': t[0], 'lon': t[1]})
    tee, grn = XY(g['tee']), XY(g['green'])
    ux, uy = grn[0] - tee[0], grn[1] - tee[1]; m = math.hypot(ux, uy); ux, uy = ux / m, uy / m
    off = max(abs((p[0] - tee[0]) * uy - (p[1] - tee[1]) * ux) for p in L)
    hw = max(55, min(95, off + 42)); pad = 16
    img, T, ydpx = C.crop(int(n), half_w=hw, pad=pad)
    cw, ch = img.size
    dh = min(HMAX, WMAX * ch / cw); dw = dh * cw / ch
    s = dw * K / cw
    img = img.resize((int(dw * K), int(dh * K)), Image.LANCZOS)
    d = ImageDraw.Draw(img, 'RGBA')
    P = lambda q: (lambda a: (a[0] * s, a[1] * s))(T(*ll(q)))
    fs = 8.2 * K
    # bunkers (traced) — outline
    near = []
    for r in BKS:
        pr = [project(L, q) for q in r]
        a = [x - t0 for x, _ in pr]; o = [y for _, y in pr]
        if max(a) < 0 or min(a) > yds + 20 or min(abs(v) for v in o) > hw: continue
        d.line([P(q) for q in r] + [P(r[0])], fill=(255, 236, 160, 255), width=int(1.3 * K))
        near.append((min(a), max(a), sum(o) / len(o), r))
    # the line of play
    pts = [P(point_at(L, t0 + dd)) for dd in range(0, yds + 1, 4)]
    d.line(pts, fill=(255, 255, 255, 200), width=int(1.1 * K))
    # to-green marks 100/150/200/250
    for gy in (100, 150, 200, 250):
        if gy >= yds - 20: continue
        q = point_at(L, Lm - gy); q2 = point_at(L, Lm - gy + 2); vx, vy = q2[0] - q[0], q2[1] - q[1]; mm = math.hypot(vx, vy); vx, vy = vx / mm, vy / mm
        a, b = P((q[0] + vy * 9, q[1] - vx * 9)), P((q[0] - vy * 9, q[1] + vx * 9))
        d.line([a, b], fill=(255, 255, 255, 230), width=int(0.9 * K))
        label(d, P((q[0] - vy * 17, q[1] + vx * 17)), str(gy), fs * 0.85, fill=(205, 243, 106))
    # bunker yardages: front edge from the tee (and back) beside each traced bunker in play
    used = []
    for a0, a1, o, r in sorted(near):
        if a1 < 25: continue
        if abs(o) > 40 and a0 < yds - 40: continue
        side = 1 if o >= 0 else -1
        q = point_at(L, t0 + (a0 + a1) / 2); q2 = point_at(L, t0 + (a0 + a1) / 2 + 2); vx, vy = q2[0] - q[0], q2[1] - q[1]; mm = math.hypot(vx, vy); vx, vy = vx / mm, vy / mm
        hz = [z for z in h['hazards'] if z['kind'] == 'bunker' and z['side'] in (('R' if side > 0 else 'L'), 'C') and z['reach'] <= a1 + 3 and z['carry'] >= a0 - 3]
        if not hz or a0 > yds - 45: continue        # out of play (20 yd) or greenside: drawn, not numbered
        lo = o + side * 22
        lo = max(-hw + 14, min(hw - 14, lo))
        pos = P((q[0] + vy * lo, q[1] - vx * lo))
        txt = '%d-%d' % (min(z['reach'] for z in hz), max(z['carry'] for z in hz))
        tw = font(fs).getlength(txt) / 2 + 4
        pos = (max(tw, min(img.size[0] - tw, pos[0])), pos[1])
        if any(abs(pos[1] - u[1]) < fs * 1.1 and abs(pos[0] - u[0]) < fs * 3 for u in used): pos = (pos[0], pos[1] + fs * 1.2)
        label(d, pos, txt, fs, fill=(255, 236, 160)); used.append(pos)
    # water / course edge in play: reach (L/R) or carry (across)
    for z in h['hazards']:
        if z['kind'] == 'bunker': continue
        if z['side'] == 'C':
            if z['carry'] < 40: continue
            q = point_at(L, t0 + z['carry']); pos = P(q); pos = (pos[0] + fs * 2.2, pos[1])
            txt = 'carry %d' % z['carry']
        else:
            if z['carry'] < 150 or z['reach'] > yds - 10: continue
            side = 1 if z['side'] == 'R' else -1
            at = max(z['reach'], 0)
            q = point_at(L, t0 + at); q2 = point_at(L, t0 + at + 2); vx, vy = q2[0] - q[0], q2[1] - q[1]; mm = math.hypot(vx, vy); vx, vy = vx / mm, vy / mm
            lo = side * min(hw - 16, 30); pos = P((q[0] + vy * lo, q[1] - vx * lo))
            txt = ('OB %d' if z['kind'] == 'course edge' else 'W %d') % at
        tw = font(fs).getlength(txt) / 2 + 4; pos = (max(tw, min(img.size[0] - tw, pos[0])), pos[1])
        if any(abs(pos[1] - u[1]) < fs * 1.1 and abs(pos[0] - u[0]) < fs * 3.5 for u in used): pos = (pos[0], pos[1] - fs * 1.2)
        label(d, pos, txt, fs, fill=(170, 220, 255) if z['kind'] == 'water' else (255, 170, 160)); used.append(pos)
    # landing points: H = his plan, S = we sent, C = course-first
    marks = []
    for k, col, tc in (('his', (255, 255, 255), 'H'), ('sent', (214, 178, 120), 'S'), ('cf', (180, 234, 50), 'C')):
        T_ = h[k].get('land')
        if not T_ or T_ >= yds: continue
        marks.append((T_, k, col, tc))
    for i, (T_, k, col, tc) in enumerate(sorted(marks)):
        q = point_at(L, t0 + T_); x, y = P(q); rr = 4.2 * K
        dup = [mm for mm in marks if abs(mm[0] - T_) < 6 and mm[1] != k]
        dx = {'his': -1, 'sent': 0, 'cf': 1}[k] * rr * 2.1 if dup else 0
        d.ellipse([x + dx - rr, y - rr, x + dx + rr, y + rr], fill=col + (255,), outline=(14, 32, 24, 255), width=int(0.6 * K))
        d.text((x + dx, y + 0.3 * K), tc, font=font(6.2 * K), fill=(14, 32, 24), anchor='mm')
    # tee + green
    tx, ty = P(point_at(L, t0)); d.rectangle([tx - 2.5 * K, ty - 2.5 * K, tx + 2.5 * K, ty + 2.5 * K], fill=(255, 255, 255, 255), outline=(14, 32, 24, 255))
    b = io.BytesIO(); img.save(b, 'JPEG', quality=86)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode(), dw, dh
if __name__ == '__main__':
    for n in ('4', '12', '14'):
        u, w, hh = hole_img(n); open('book/t%s.jpg' % n, 'wb').write(base64.b64decode(u.split(',')[1])); print(n, round(w), round(hh))
