"""Plot Tektronix ripple captures for both loads; raw files are never modified."""
from pathlib import Path
import argparse
import csv
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
# Light-load assignments remain inferred; see source_manifest.csv.
CASES = ((12, 3), (12, 5), (120, 3), (120, 5))
OUTPUT_FILENAME = 'actual_probe_output.csv'
BACKGROUND_FILENAME = 'short_probe_background.csv'


def read_tek_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.reader(f))
    header = next((i for i, row in enumerate(rows)
                   if [s.strip().upper() for s in row] == ['TIME', 'CH1']), None)
    if header is None:
        raise ValueError(f'No TIME,CH1 header: {path}')
    metadata = {r[0].strip(): r[1].strip() for r in rows[:header] if len(r) >= 2}
    if metadata.get('Horizontal Units', '').upper() != 'S' or metadata.get('Vertical Units', '').upper() != 'V':
        raise ValueError(f'Expected seconds and volts: {path}')
    data = np.asarray([[float(r[0]), float(r[1])] for r in rows[header+1:] if r and any(s.strip() for s in r)])
    if data.ndim != 2 or data.shape[1] != 2 or len(data) < 2 or not np.isfinite(data).all():
        raise ValueError(f'Invalid waveform: {path}')
    if metadata.get('Record Length') and len(data) != int(metadata['Record Length']):
        raise ValueError(f'Record length mismatch: {path}')
    if not np.all(np.diff(data[:, 0]) > 0):
        raise ValueError(f'Time must be strictly increasing: {path}')
    # CSV values are already in volts, including the instrument probe scaling.
    return data[:, 0], data[:, 1] * 1000


def pp(v):
    return float(np.ptp(v))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--show', action='store_true', help='Show figures interactively')
    parser.add_argument('--load', type=int, choices=[12, 120], help='Plot only one load; default both')
    args = parser.parse_args()
    plots = ROOT / 'plots'
    processed = ROOT / 'processed data'
    plots.mkdir(exist_ok=True)
    processed.mkdir(exist_ok=True)
    results = []
    for rl, vin in CASES:
        if args.load is not None and args.load != rl:
            continue
        folder = ROOT / 'raw data' / f'RL{rl}' / f'Vin{vin}'
        t, output = read_tek_csv(folder / OUTPUT_FILENAME)
        tb, bg = read_tek_csv(folder / BACKGROUND_FILENAME)
        if not np.array_equal(t, tb):
            raise ValueError(f'Time grids differ for {vin} V, {rl} ohm; do not subtract without reviewing alignment')
        residual = output - bg
        values = [pp(output), pp(bg), pp(residual)]
        result = dict(vin_v=vin, load_ohm=rl, samples=len(t),
                      output_mVpp=values[0], background_mVpp=values[1],
                      approximate_residual_mVpp=values[2],
                      approximate_residual_percent=100*values[2]/1200,
                      role_assignment='original-label' if rl == 12 else 'inferred')
        results.append(result)
        fig, ax = plt.subplots(figsize=(9.2, 4.8))
        for waveform, label, value in zip((output, bg, residual), ('Output probe', 'Shorted-probe background', 'Approximate residual'), values):
            ax.plot(t*1e6, waveform-waveform.mean(), label=f'{label} ({value:.3f} mVpp)', linewidth=1.1)
        ax.set(xlim=(0,20), xlabel='Time relative to trigger (µs)', ylabel='Voltage (mV; mean removed)', title=f'Output ripple — {vin} V, {rl} Ω')
        ax.grid(alpha=.25); ax.legend(fontsize=9)
        fig.text(.5,.01,'Display: 0–20 µs; legend: full-record peak-to-peak. Residual is provisional.' + (' Role assignment inferred.' if rl==120 else ''),ha='center',fontsize=8)
        fig.tight_layout(rect=(0,.04,1,1)); fig.savefig(plots / f'ripple_{vin}V_{rl}ohm.png',dpi=300)
        if not args.show: plt.close(fig)
    # Each selected condition gets a separate category; no implied interpolation.
    x=np.arange(len(results)); width=.23
    fig, ax=plt.subplots(figsize=(9.4,5.0))
    for i,(key,label) in enumerate([('output_mVpp','Output probe'),('background_mVpp','Shorted-probe background'),('approximate_residual_mVpp','Approximate residual')]):
        bars=ax.bar(x+(i-1)*width,[r[key] for r in results],width,label=label)
        ax.bar_label(bars,fmt='%.2f',padding=3,fontsize=8)
    ax.axhline(1.2,linestyle='--',linewidth=1.1,label='Original 1.2 mVpp target')
    ax.set_xticks(x,[f"{r['vin_v']} V\n{r['load_ohm']} Ω" for r in results]);ax.set_ylabel('Full-record peak-to-peak voltage (mV)'); ax.set_title('Output-ripple comparison')
    ax.set_ylim(0,max(r['output_mVpp'] for r in results)*1.27);ax.grid(axis='y',alpha=.25);ax.set_axisbelow(True);ax.legend(fontsize=9)
    if any(r['load_ohm'] == 120 for r in results):
        fig.text(.5,.015,'120 Ω waveform assignments inferred; residuals are approximate.',ha='center',fontsize=9)
    fig.tight_layout(rect=(0,.045,1,1));suffix='' if args.load is None else f'_{args.load}ohm'
    fig.savefig(plots / f'ripple_comparison{suffix}.png',dpi=300)
    if not args.show: plt.close(fig)
    summary=processed / f'ripple_results_summary{suffix}.csv'
    with summary.open('w',newline='',encoding='utf-8') as f:
        writer=csv.DictWriter(f,fieldnames=list(results[0]));writer.writeheader()
        for row in results: writer.writerow({k:round(v,3) if isinstance(v,float) else v for k,v in row.items()})
    for r in results: print(f"{r['vin_v']} V, {r['load_ohm']} ohm: output {r['output_mVpp']:.3f}, background {r['background_mVpp']:.3f}, residual {r['approximate_residual_mVpp']:.3f} mVpp")
    print('Residual is approximate; matching time grids do not prove identical noise phase.')
    if args.show: plt.show()


if __name__ == '__main__':
    main()
