import sys, os, numpy as np
from PIL import Image
from scipy import ndimage as nd
def run(src, dst, tol=34, gmax=22, band=2, lmin=170, cmax=32):
    a = np.asarray(Image.open(src).convert('RGB')).astype(np.float32)
    g = a.mean(2)
    gs = nd.gaussian_filter(g, 0.8)
    grad = np.hypot(nd.sobel(gs, 0), nd.sobel(gs, 1)) / 4
    border = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]])
    ref = np.median(border, 0)
    ch = a.max(2) - a.min(2)
    dist = np.abs(a - ref).max(2)
    light = (a.min(2) > lmin) & (ch < cmax)
    near = (dist < tol) & light & (grad < gmax)
    lab, n = nd.label(near)
    edge = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    bg = np.isin(lab, edge[edge > 0])
    grow = nd.binary_dilation(bg, iterations=1) & light & (dist < tol * 1.4)
    bg = nd.binary_fill_holes(~(bg | grow)) == False
    tight = (dist < 20) & (grad < gmax * 0.8) & ~bg
    hl, hn = nd.label(tight)
    if hn:
        sz = nd.sum(tight, hl, range(1, hn + 1))
        keep = np.where(sz > a.shape[0] * a.shape[1] * 0.0015)[0] + 1
        hole = nd.binary_dilation(np.isin(hl, keep), iterations=1) & light & (dist < tol)
        bg = bg | hole
    ring = nd.binary_dilation(bg, iterations=band) & ~bg
    w = np.clip((a.min(2) - 140) / (ref.min() - 140 + 1e-3), 0, 1)
    out = a.copy()
    out[bg] = 0
    out[ring] = np.clip(out[ring] - (w[ring] * ref.min())[:, None], 0, 255)
    Image.fromarray(out.astype(np.uint8)).save(dst, quality=90)
    return bg.mean()
if __name__ == '__main__':
    for s in sys.argv[2:]:
        print(os.path.basename(s), round(run(s, os.path.join(sys.argv[1], os.path.basename(s))), 2))
