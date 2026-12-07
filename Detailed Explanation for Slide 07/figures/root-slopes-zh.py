#!/usr/bin/env python3
"""Reproduce root-slopes.svg (English) and root-slopes-zh.svg (Chinese).

Run with Python 3 after installing numpy and matplotlib:
    python root-slopes.py

The original-parameter example is r=k=17/3, alpha=e=d=1,
beta=8/3, m=73/6. No rescaling of state or time is used.
The printed values also reproduce the numerical example in both READMEs.
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager

OUT = Path(__file__).resolve().parent
R = K = 17 / 3
ALPHA = E = D = 1.0
BETA = 8 / 3
M = 73 / 6
S = D * BETA / (E * M)
POLY = np.array([1.0, -14 / 3, 13 / 2, -8 / 3])
_computed_roots = np.roots(POLY)
if np.max(np.abs(_computed_roots.imag)) > 1e-10:
    raise ArithmeticError('The selected polynomial must have three real roots.')
ROOTS = np.sort(_computed_roots.real)
if not np.all((ROOTS > S) & (ROOTS < K)):
    raise ArithmeticError('Each root must lie in the feasible interval (s, k).')
DP = np.polyder(POLY)


def values():
    rows = []
    for x in ROOTS:
        y = E * M * x / D - BETA
        fp = R * (ALPHA - 1 / K - 2 * ALPHA * x / K)
        j = np.array([[x * fp, -D * S / (E * x)],
                      [E * M * (1 - S / x), -D * (1 - S / x)]])
        trace = np.trace(j)
        det = np.linalg.det(j)
        slope = np.polyval(DP, x)
        if not np.isclose(det, D * (1 - S / x) * slope, rtol=1e-12):
            raise ArithmeticError('The determinant identity did not agree.')
        rows.append((x, y, slope, trace, det, np.linalg.eigvals(j)))
    return rows


def draw(language='en'):
    zh = language == 'zh'
    if zh:
        available = {f.name for f in font_manager.fontManager.ttflist}
        candidates = ['Noto Sans CJK SC', 'Noto Sans CJK JP', 'Microsoft YaHei', 'SimHei']
        selected = next((name for name in candidates if name in available), None)
        if selected is None:
            raise RuntimeError('Chinese figure needs a CJK font, e.g. Noto Sans CJK.')
        plt.rcParams['font.family'] = [selected, 'DejaVu Sans']
    else:
        plt.rcParams['font.family'] = ['DejaVu Sans']
    plt.rcParams.update({'svg.fonttype': 'path', 'font.size': 13,
                         'axes.unicode_minus': False, 'savefig.facecolor': '#ffffff'})
    fig, ax = plt.subplots(figsize=(10.8, 5.3))
    fig.subplots_adjust(left=.085, right=.97, bottom=.18, top=.84)
    x = np.linspace(.28, 2.91, 700)
    ax.plot(x, np.polyval(POLY, x), color='#244b6e', lw=2.6, zorder=3)
    ax.axhline(0, color='#7c8792', lw=1.0)
    colours = ['#167469', '#b34434', '#167469']
    for i, (root, colour) in enumerate(zip(ROOTS, colours)):
        slope = np.polyval(DP, root)
        tx = np.linspace(root-.16, root+.16, 20)
        ax.plot(tx, slope*(tx-root), color=colour, lw=2.4, zorder=4)
        ax.plot(root, 0, 'o', ms=7, color=colour, mec='white', mew=1.1, zorder=5)
        ax.plot([root, root], [.13, .66], color=colour, lw=.9, ls=(0,(3,3)), alpha=.65)
        sign = '+' if i != 1 else '−'
        caption = (f'斜率 {sign}\n行列式 {sign}' if zh else
                   f'Slope {sign}\nDeterminant {sign}')
        ax.text(root, .96, caption, ha='center', va='center', fontsize=14,
                color=colour, linespacing=1.65,
                bbox=dict(boxstyle='round,pad=.45', facecolor='#f7fafc',
                          edgecolor=colour, linewidth=.8))
        ax.text(root, -.65, rf'$X_{{{i+1}}}={root:.3f}$', ha='center',
                va='center', fontsize=13, color='#273444')
    ax.set_xlim(.28,2.91)
    ax.set_ylim(-1.03,1.40)
    ax.set_xticks([.5,1,1.5,2,2.5])
    ax.set_yticks([-1,-.5,0,.5,1])
    ax.set_xlabel('平衡猎物密度 X' if zh else 'Equilibrium prey density X', labelpad=12)
    ax.set_ylabel('P(X)', labelpad=9)
    for side in ['top','right']:
        ax.spines[side].set_visible(False)
    for side in ['left','bottom']:
        ax.spines[side].set_color('#c0c9d1')
    ax.tick_params(colors='#556473',length=3,pad=5)
    ax.grid(axis='y',color='#e7edf2',lw=.7,zorder=0)
    title = '从根处斜率，读出行列式的符号' if zh else 'Root slopes determine the signs of the determinants'
    fig.suptitle(title,fontsize=18,fontweight='bold',y=.96,color='#19354b')
    foot = ('中间点必为鞍点；两个外侧点仍需检查迹。' if zh else
            'The middle point is a saddle. The outer points still need a trace check.')
    fig.text(.5,.025,foot,ha='center',va='center',fontsize=12,color='#405366')
    name = 'root-slopes-zh.svg' if zh else 'root-slopes.svg'
    fig.savefig(OUT / name)
    plt.close(fig)


if __name__ == '__main__':
    print('Original-parameter example: r=k=17/3, alpha=e=d=1, beta=8/3, m=73/6')
    for i, row in enumerate(values(),1):
        x,y,slope,trace,det,eigenvalues=row
        print(f'E{i}: X={x:.10f}, Y={y:.10f}, Pprime={slope:.10f}, '
              f'T={trace:.10f}, D={det:.10f}, eigenvalues={eigenvalues}')
    draw('en')
    draw('zh')
