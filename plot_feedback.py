from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

root = Path(__file__).resolve().parent
out = root / 'analysis'
out.mkdir(exist_ok=True)
plt.rcParams.update({'svg.fonttype': 'none', 'svg.hashsalt': 'lab',
                     'font.family': 'DejaVu Sans', 'axes.spines.right': False,
                     'axes.spines.top': False, 'axes.grid': True, 'grid.alpha': .22,
                     'axes.titleweight': 'bold', 'axes.labelcolor': '#23354d',
                     'text.color': '#172b43', 'font.size': 10.5})
blue, orange = '#185992', '#b74922'


def save(fig, name):
    fig.tight_layout(pad=1.5)
    fig.savefig(out / name, metadata={'Date': None})
    plt.close(fig)


def table(name):
    return np.genfromtxt(root / 'verification' / name, delimiter=',', names=True,
                         usecols=(0, 2, 7, 8, 12) if name == 'rf_sweep.csv' else (0, 1, 8))


payload = (root / 'LTspice/FB_OP_RF_SWEEP.raw').read_bytes()
header, data = payload.split('Binary:\n'.encode('utf-16le'), 1)
names = [s.split()[1] for s in header.decode('utf-16le').split('Variables:\n')[1].splitlines()]
x = np.frombuffer(data, dtype='<f8').reshape(-1, len(names))
fig, ax = plt.subplots(figsize=(9.8, 3.5))
for q, color in zip([1, 2], [blue, orange]):
    vce = x[:, names.index(f'V(nc{q})')] - x[:, names.index(f'V(e{q})')]
    ax.semilogx(x[:, 0], vce, 'o-', color=color, label=f'Q{q}   /   {np.mean(vce):.3f} V')
ax.set(title='DC operating point across the feedback sweep', xlabel='Feedback resistance (Ω)',
       ylabel='Collector–emitter voltage (V)', ylim=(5, 7.5))
ax.legend(ncol=2, loc='center', frameon=False)
save(fig, 'bias.svg')

rf = table('rf_sweep.csv')
supply = table('supply.csv')
fig, (a, b) = plt.subplots(1, 2, figsize=(11.8, 4))
a.loglog(rf['RF'], rf['Av'], 'o-', color=blue)
a.set(xlabel='Feedback resistance (Ω)', ylabel='Gain (V/V)', title='Feedback sweep at 12 V')
for name, label, c in [('OL_Av', 'Open loop', blue), ('FB_Av', '10 kΩ feedback', orange)]:
    b.semilogy(supply['VCC'], supply[name], 'o-', label=label, color=c)
b.set(xlabel='Supply (V)', ylabel='Gain (V/V)', title='Supply sensitivity at 10 kHz')
b.legend(loc='lower right', frameon=False)
save(fig, 'feedback-sweeps.svg')
