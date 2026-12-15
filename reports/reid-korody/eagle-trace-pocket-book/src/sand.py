import json, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
W, E, S, N = -80.2950, -80.2805, 26.2435, 26.2585
img = np.asarray(Image.open('mosaic.png')).astype(int); H, Wd = img.shape[:2]
px = lambda lat, lon: ((lon - W) / (E - W) * Wd, (N - lat) / (N - S) * H)
ll = lambda x, y: (N - y / H * (N - S), W + x / Wd * (E - W))
ex = json.load(open('osm-extra.json'))['elements']
course = [x for x in ex if x.get('tags', {}).get('leisure') == 'golf_course'][0]
mask = Image.new('L', (Wd, H), 0); ImageDraw.Draw(mask).polygon([px(p['lat'], p['lon']) for p in course['geometry']], fill=1)
cm = np.asarray(mask).astype(bool)
# keep out buildings (a little buffer)
bm = Image.new('L', (Wd, H), 0); d = ImageDraw.Draw(bm)
for x in ex:
    if 'building' in x.get('tags', {}): d.polygon([px(p['lat'], p['lon']) for p in x['geometry']], fill=1)
bmask = nd.binary_dilation(np.asarray(bm).astype(bool), iterations=4)
R, G, B = img[..., 0], img[..., 1], img[..., 2]
br = (R + G + B) / 3
sand = (br > 180) & (R - B > 9) & (R - B < 40) & (np.abs(R - G) < 14) & cm & ~bmask
sand = nd.binary_opening(sand, iterations=1); sand = nd.binary_closing(sand, iterations=2)
lab, n = nd.label(sand)
m_per_px = (E - W) * 111320 * np.cos(np.radians(26.25)) / Wd
polys = []
for i, sl in enumerate(nd.find_objects(lab), 1):
    comp = lab[sl] == i; a = comp.sum() * m_per_px ** 2
    if a < 40 or a > 3000: continue
    thick = nd.distance_transform_edt(np.pad(comp, 1)).max() * m_per_px
    if thick < 2.2: continue
    ys, xs = np.nonzero(comp); ys = ys + sl[0].start; xs = xs + sl[1].start
    pts = np.c_[xs, ys]
    # convex hull (monotone chain)
    P = sorted(set(map(tuple, pts)))
    def cross(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lo, up = [], []
    for p in P:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(P):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    hull = lo[:-1] + up[:-1]
    fill = comp.sum() / max(1, 0.5 * abs(sum(hull[k-1][0]*hull[k][1] - hull[k][0]*hull[k-1][1] for k in range(len(hull)))))
    polys.append({'area_m2': round(a), 'fill': round(fill, 2), 'geometry': [dict(zip(('lat', 'lon'), ll(x, y))) for x, y in hull + hull[:1]]})
print(n, 'components,', len(polys), 'kept')
json.dump({'elements': [{'type': 'way', 'id': -k - 1, 'tags': {'golf': 'bunker', 'source': 'traced from USDA NAIP 2023-02-13 (public domain)', 'area_m2': str(p['area_m2'])}, 'geometry': p['geometry']} for k, p in enumerate(polys)]}, open('naip-bunkers.json', 'w'))
# overlay for checking
ov = Image.open('mosaic.png').convert('RGB'); dd = ImageDraw.Draw(ov)
for p in polys: dd.line([px(q['lat'], q['lon']) for q in p['geometry']], fill=(255, 0, 255), width=4)
dd.line([px(p['lat'], p['lon']) for p in course['geometry']], fill=(255, 255, 0), width=3)
ov.save('sand_overlay.png'); ov.crop((300, 400, 2000, 2200)).resize((850, 900)).save('sand_check.jpg', quality=85)
