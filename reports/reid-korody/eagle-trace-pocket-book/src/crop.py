import json, math
from PIL import Image, ImageDraw
W, E, S, N = -80.2950, -80.2805, 26.2435, 26.2585
MOS = Image.open('mosaic.png').convert('RGB'); MW, MH = MOS.size
def px(lat, lon): return ((lon - W) / (E - W) * MW, (N - lat) / (N - S) * MH)
YDPX = 0.9144 / ((E - W) * 111320 * math.cos(math.radians(26.25)) / MW)   # mosaic px per yard
G = json.load(open('et2.json'))['holes']
BK = json.load(open('naip-bunkers.json'))['elements']
def crop(n, half_w=70, pad=25, draw_bunkers=False):
    h = G[str(n)]
    t, g = px(*h['tee']), px(*h['green'])
    ang = math.degrees(math.atan2(g[1] - t[1], g[0] - t[0]))   # direction tee→green in image coords
    img = MOS.copy()
    if draw_bunkers:
        d = ImageDraw.Draw(img)
        for b in BK: d.line([px(p['lat'], p['lon']) for p in b['geometry']], fill=(255, 0, 255), width=3)
    cx, cy = (t[0] + g[0]) / 2, (t[1] + g[1]) / 2
    L = math.hypot(g[0] - t[0], g[1] - t[1])
    R = int(math.hypot(half_w * YDPX, L / 2 + pad * YDPX)) + 4
    win = Image.new('RGB', (2 * R, 2 * R), (40, 40, 40)); win.paste(img.crop((int(cx) - R, int(cy) - R, int(cx) + R, int(cy) + R)), (0, 0))
    ox, oy = cx - (int(cx) - R), cy - (int(cy) - R)
    rot = win.rotate(ang + 90, center=(ox, oy), resample=Image.BICUBIC)   # tee→green points up
    box0 = (ox - half_w * YDPX, oy - L / 2 - pad * YDPX, ox + half_w * YDPX, oy + L / 2 + pad * YDPX)
    c = rot.crop(tuple(int(v) for v in box0))
    box = (cx - half_w * YDPX, cy - L / 2 - pad * YDPX)
    # transform function: lat/lon -> crop pixel
    a = math.radians(ang + 90)
    def T(lat, lon):
        x, y = px(lat, lon); dx, dy = x - cx, y - cy
        # PIL rotates counter-clockwise by angle: inverse map of points
        rx = dx * math.cos(a) + dy * math.sin(a); ry = -dx * math.sin(a) + dy * math.cos(a)
        return (rx + cx - box[0], ry + cy - box[1])
    return c, T, YDPX
if __name__ == '__main__':
    tiles = []
    for n in range(1, 19):
        c, T, s = crop(n, draw_bunkers=True)
        d = ImageDraw.Draw(c); tt = T(*G[str(n)]['tee']); gg = T(*G[str(n)]['green'])
        d.line([T(*p) for p in G[str(n)]['line']], fill=(255, 255, 0), width=2); d.text((5, 5), str(n), fill=(255, 255, 0))
        c = c.resize((200, int(200 * c.size[1] / c.size[0]))); tiles.append(c)
    H = max(t.size[1] for t in tiles)
    for part in range(2):
        sheet = Image.new('RGB', (200 * 9, H), 'white')
        for i, t in enumerate(tiles[part * 9:(part + 1) * 9]): sheet.paste(t, (i * 200, 0))
        sheet.save('verify%d.jpg' % part, quality=85)
