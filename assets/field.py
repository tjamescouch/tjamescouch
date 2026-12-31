"""Banner and avatar art. Thousands of points start at random and roll downhill on an
energy landscape; each one ends in the minimum it picks. Every step runs through ocompute.
Usage: python field.py banner|avatar"""
import sys, numpy as np, ocompute as oc
from PIL import Image
from scipy.ndimage import gaussian_filter
f4 = np.float32
E = lambda k, x: oc.unary(k, x)

@oc.omnijit
def step(x, y, cx, cy, d, s, h, spin):
    dx, dy = x - cx, y - cy
    w = d * s / (1.0 + (dx*dx + dy*dy) * s)            # slope of log-shaped wells
    gx, gy = (w * dx).sum(1), (w * dy).sum(1)
    k = h / (E("sqrt", gx*gx + gy*gy) + 0.004)         # steady pace, easing off at the bottom
    return oc.stack([k * (gx - spin*gy), k * (gy + spin*gx)], 0)

def descend(W, H, wells, n, steps, seed, h, spin, pad=.1):
    r = np.random.default_rng(seed); c = np.array(wells, f4)
    x = r.uniform(-pad*W, (1+pad)*W, n).astype(f4); y = r.uniform(-pad*H*2, H*(1+2*pad), n).astype(f4)
    a = (c[None,:,0], c[None,:,1], c[None,:,2], 1/c[None,:,3]**2, f4(h), f4(spin)); a = [np.ascontiguousarray(v) for v in a]
    P = [np.stack([x, y])]
    for i in range(steps):
        out = step.on("cpu")(x[:,None], y[:,None], *a)
        if i == 0: print(out.verify())
        v = np.asarray(out.value); x, y = (x - v[0]).astype(f4), (y - v[1]).astype(f4); P.append(np.stack([x, y]))
    P = np.stack(P); d = np.sqrt((P[:,0,:,None]-c[:,0])**2 + (P[:,1,:,None]-c[:,1])**2).min(2)
    return P, d

def ramp(t, cols):
    c = np.array([[int(h[i:i+2],16)/255 for i in (1,3,5)] for h in cols]); u = np.clip(t,0,1)*(len(c)-1); i = np.minimum(u.astype(int), len(c)-2)
    return c[i] + (u-i)[...,None]*(c[i+1]-c[i])

def splat(P, d, W, H, reach):
    X, Y = P[:,0].ravel(), P[:,1].ravel(); T = np.clip(d.ravel()/reach, 0, 1)**.8
    D = np.zeros(W*H); Q = np.zeros(W*H); x0, y0 = np.floor(X).astype(int), np.floor(Y).astype(int)
    for i in (0,1):
        for j in (0,1):
            w = np.abs(1-i-(X-x0))*np.abs(1-j-(Y-y0)); xi, yi = x0+i, y0+j; ok = (xi>=0)&(xi<W)&(yi>=0)&(yi<H)
            k = yi[ok]*W+xi[ok]; D += np.bincount(k, w[ok], W*H); Q += np.bincount(k, w[ok]*T[ok], W*H)
    return D.reshape(H,W), (Q/np.maximum(D,1e-9)).reshape(H,W)

DARK = ["#fff3c4","#ffb259","#f0605f","#b03a8c","#5b3fb0","#2d4a9e","#1f3a6e"]
LIGHT = ["#e8560a","#e8443f","#c22d6e","#8a2f9a","#5141b4","#3f66c4","#7fa3dc"]

def paint(D, T, name, gain, core):
    A = np.log1p(D*gain); A /= np.quantile(A[A>0], .985); A = np.clip(A, 0, 1)**1.05
    glow = gaussian_filter(np.minimum(D, np.quantile(D,.999)), core); glow /= glow.max()
    bg = np.array([13,17,23])/255; I = bg + (ramp(T, DARK)-bg)*A[...,None] + glow[...,None]*np.array([1,.55,.25])*.35
    save(I, name+"-dark.jpg")
    I = 1 - (1-ramp(T, LIGHT))*A[...,None]; save(I, name+"-light.jpg")

def save(I, n):
    im = Image.fromarray((np.clip(I,0,1)*255+.5).astype('u1')); im.resize((im.width//SS, im.height//SS), Image.LANCZOS).save(n, quality=90, optimize=True)

SS = 2
if sys.argv[1] == "banner":
    W, H = 1920*SS, 560*SS
    wells = [(.09,.60,.7,.05),(.27,.27,1.1,.06),(.45,.70,1.8,.08),(.63,.30,.9,.05),(.79,.68,1.3,.07),(.95,.28,.7,.05)]
    wells = [(x*W, y*H, m, r*H*2) for x,y,m,r in wells]
    P, d = descend(W, H, wells, 5200, 1500, 7, 1.0, .55); D, T = splat(P, d, W, H, .27*W/2); paint(D, T, "banner", 1.2, 14)
else:
    W = H = 1000*SS
    P, d = descend(W, H, [(.5*W,.5*H,2,.06*W),(.13*W,.24*H,.35,.03*W),(.88*W,.74*H,.35,.03*W)], 1100, 1900, 3, 1.0, .8, .15)
    D, T = splat(P, d, W, H, .5*W); B = gaussian_filter(D, 2.2); T = gaussian_filter(D*T, 2.2)/np.maximum(B, 1e-9); paint(B, T, "avatar", 9, 34)
