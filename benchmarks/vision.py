"""Color models operating on float64 sRGB arrays with channels on the last axis."""

import numpy as np

# Machado, Oliveira & Fernandes (2009), settings 50 and 100.
MACHADO = {
    "protan50": [
        [.458064, .679578, -.137642],
        [.092785, .846313, .060902],
        [-.007494, -.016807, 1.024301],
    ],
    "protan100": [
        [.152286, 1.052583, -.204868],
        [.114503, .786281, .099216],
        [-.003882, -.048116, 1.051998],
    ],
    "deutan50": [
        [.547494, .607765, -.155259],
        [.181692, .781742, .036566],
        [-.010410, .027275, .983136],
    ],
    "deutan100": [
        [.367322, .860646, -.227968],
        [.280085, .672501, .047413],
        [-.011820, .042940, .968881],
    ],
}

# Brettel, Viénot & Mollon (1997). Coefficients from libDaltonLens.c.
# Each entry has a separating plane normal and the two projection matrices.
BRETTEL = {
    "tritan": (
        [.03901, -.02788, -.01113],
        [[1.01277, .13548, -.14826], [-.01243, .86812, .14431], [.07589, .805, .11911]],
        [[.93678, .18979, -.12657], [.06154, .81526, .12320], [-.37562, 1.12767, .24796]],
    ),
    "protan": (
        [.00048, .00393, -.00441],
        [[.14980, 1.19548, -.34528], [.10764, .84864, .04372], [.00384, -.00540, 1.00156]],
        [[.14570, 1.16172, -.30742], [.10816, .85291, .03892], [.00386, -.00524, 1.00139]],
    ),
    "deutan": (
        [-.00281, -.00611, .00892],
        [[.36477, .86381, -.22858], [.26294, .64245, .09462], [-.02006, .02728, .99278]],
        [[.37298, .88166, -.25464], [.25954, .63506, .10540], [-.01980, .02784, .99196]],
    ),
}


def linear(rgb):
    return np.where(rgb <= .04045, rgb / 12.92, ((rgb + .055) / 1.055) ** 2.4)


def encode(x):
    return np.where(x <= .0031308, 12.92 * x, 1.055 * x ** (1 / 2.4) - .055)


def simulate(rgb, view):
    """Apply a linear-light projection, then clip and encode its result."""
    if view == "original":
        return rgb
    x = linear(rgb)
    if view in MACHADO:
        projected = x @ np.array(MACHADO[view]).T
    else:
        normal, a, b = map(np.array, BRETTEL[view])
        projected = np.where((x @ normal >= 0)[..., None], x @ a.T, x @ b.T)
    return encode(np.clip(projected, 0, 1))


def lightness(rgb):
    """CIELAB L* relative to an sRGB white point."""
    y = linear(rgb) @ np.array([.2126, .7152, .0722])
    return np.where(y > (6 / 29) ** 3, 116 * np.cbrt(y) - 16, (29 / 3) ** 3 * y)


def oklab(rgb):
    """Scale all three OKLab coordinates by 100."""
    lms = np.array([
        [.4122214708, .5363325363, .0514459929],
        [.2119034982, .6806995451, .1073969566],
        [.0883024619, .2817188376, .6299787005],
    ])
    axes = np.array([
        [.2104542553, .793617785, -.0040720468],
        [1.9779984951, -2.428592205, .4505937099],
        [.0259040371, .7827717662, -.8086757660],
    ])
    return 100 * np.cbrt(linear(rgb) @ lms.T) @ axes.T


def cam(rgb):
    """CAM02-UCS with D65, Yb = 20, LA = 64/(5π) and average surround."""
    # Combined linear RGB to adapted cone responses for these fixed conditions.
    cone = np.array([
        [.3180163815992813, .6345020194577627, .04302365216045149],
        [.16125172023468462, .7587982572338728, .08251576817792958],
        [.017576727903273033, .11043474205802853, .88708096015416],
    ])
    fl, nbb, aw = .27313053667320736, 1.0003040045593807, 25.515986669780446
    w = linear(rgb) @ cone.T
    p = (fl * np.abs(w)) ** .42
    r, g, b = np.moveaxis(.1 + np.sign(w) * 400 * p / (p + 27.13), -1, 0)
    u = r - 12 * g / 11 + b / 11
    v = (r + g - 2 * b) / 9
    h = np.arctan2(v, u)
    e = .25 * (np.cos(h + 2) + 3.8)
    t = (50000 / 13) * nbb * e * np.hypot(u, v) / (r + g + 21 * b / 20)
    a = (2 * r + g + .05 * b - .305) * nbb
    j = 100 * (np.maximum(0, a) / aw) ** (.69 * (1.48 + .2 ** .5))
    m = t ** .9 * np.sqrt(j / 100) * (1.64 - .29 ** .2) ** .73 * fl ** .25
    radius = np.log1p(.0228 * m) / .0228
    return np.stack((1.7 * j / (1 + .007 * j), radius * np.cos(h), radius * np.sin(h)), axis=-1)
