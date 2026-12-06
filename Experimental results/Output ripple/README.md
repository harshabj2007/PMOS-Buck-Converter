# Output-Voltage Ripple Characterization

This directory documents the practical output-ripple investigation of the closed-loop PMOS buck converter. It contains the original oscilloscope waveform exports and screenshots, a reproducible Python analysis, and the resulting figures and numerical summary. These are historical measurements from the original breadboard prototype, not new experimental runs.

## Operating conditions and measurement setup

- Nominal output voltage: 1.2 V; switching frequency: 100 kHz.
- Main input voltage: 3 V and 5 V.
- Load resistance: 12 Ω (approximately 100 mA) and 120 Ω (approximately 10 mA).
- Original measurement procedure: Tektronix oscilloscope, 10× probe, AC coupling, short ground-spring connection, 64-waveform averaging, and switching-synchronous triggering on a second channel.

The output probe was placed across the output capacitor bank. A separate background acquisition was made with the measurement tip shorted to common ground while the converter was operating under the same conditions. Both traces were exported as CSV files. The heavier load is consistent with continuous conduction and the lighter load with discontinuous conduction, based on the original switching-node observations; ripple alone does not establish conduction mode.

## Directory organization

```text
Output ripple/
├── README.md
├── requirements.txt
├── source_manifest.csv
├── raw data/
│   ├── RL12/
│   │   ├── Vin3/
│   │   └── Vin5/
│   └── RL120/
│       ├── Vin3/
│       └── Vin5/
├── oscilloscope captures/   # same load/input hierarchy
├── plots/
├── processed data/
│   └── ripple_results_summary.csv
└── scripts/
    └── plot_buck_ripple.py
```

Every raw-data operating-point folder contains `actual_probe_output.csv` and `short_probe_background.csv`. Each corresponding oscilloscope-capture folder uses the same two basenames with the `.png` extension. The eight waveform CSVs and eight screenshots are byte-for-byte copies of the original archive; only filenames have changed. The duplicate copies in the old 12 Ω analysis bundle are omitted.

## Data provenance and measurement assignments

The [source manifest](source_manifest.csv) records the original archive paths, standardized repository paths, assigned roles, SHA-256 hashes and assignment basis for all 16 source files.

| Load | Input | Original output CSV | Original background CSV | Assignment basis |
|---|---|---|---|---|
| 12 Ω | 3 V | `actual_probe_output.CSV` | `short_probe_background.CSV` | Original labels |
| 12 Ω | 5 V | `actual_probe_output.CSV` | `short_probe_background.CSV` | Original labels |
| 120 Ω | 3 V | `TEK00001.CSV` | `TEK00000.CSV` | Inferred |
| 120 Ω | 5 V | `TEK00003.CSV` | `TEK00002.CSV` | Inferred |

For the 3 V, 120 Ω case, the original screenshots `actual_probe_output.PNG` and `probe_short_background.PNG` appear to have reversed labels: the former shows the smaller background-like waveform, and the latter shows the larger switching-period waveform. The standardized names follow the inferred roles. For 5 V, the screenshots follow the corresponding TEK00003 and TEK00002 exports.

**The 120 Ω roles remain inferred from waveform shape, amplitude, screenshots and the historical report, not independently confirmed by acquisition records.** Standardized names do not remove this uncertainty. If acquisition records establish a different mapping, update both the CSV and screenshot names and the manifest, then rerun the analysis.

## Reproducing the analysis

Install Python 3 and the dependencies. Run these commands from this directory:

```sh
python -m pip install -r requirements.txt
python scripts/plot_buck_ripple.py
```

Optional commands:

```sh
python scripts/plot_buck_ripple.py --load 12
python scripts/plot_buck_ripple.py --load 120
python scripts/plot_buck_ripple.py --show
```

The script locates its input files relative to its own location. The default run processes all four operating points, writes four individual plots and a comparison plot into `plots/`, and writes the full summary CSV into `processed data/`. A load-restricted run writes a separate comparison and summary. Raw files and screenshots are never modified.

## Processing method

The script checks the CSV header, units, record length, finite samples and strictly increasing time coordinates. Each output/background pair contains 2,000 samples with identical recorded time coordinates; mismatched grids are rejected rather than silently interpolated. CSV values are already in volts with instrument scaling applied. Time and voltage are converted to microseconds and millivolts for display.

The approximate residual is calculated by pointwise subtraction of the separately captured background from the output waveform. Each trace has its mean removed for display; this does not change its peak-to-peak value. Peak-to-peak voltage is the maximum minus the minimum over the entire acquisition record (approximately 64 µs). The waveform figures display only 0–20 µs for readability; their legend values refer to the **full record**, not just the displayed interval.

Identical recorded time coordinates do not prove that switching interference has identical phase in separate acquisitions. Background subtraction can therefore suppress or introduce features, and averaging may suppress disturbances that are not synchronous with the trigger. The residual is an approximate estimate, not a calibrated noise-free ripple measurement. The directly observed output ripple is retained and reported alongside it.

## Full-record results

All peak-to-peak values are in mV. Light-load results are provisional because of the inferred role assignments.

| Input | Load | Direct output | Background | Approximate residual | Residual (% of nominal output) |
|---|---:|---:|---:|---:|---:|
| 3 V | 12 Ω | 6.895 | 3.502 | 5.870 | 0.489 |
| 5 V | 12 Ω | 9.844 | 3.761 | 9.123 | 0.760 |
| 3 V | 120 Ω | 5.347 | 1.381 | 4.956 | 0.413 |
| 5 V | 120 Ω | 6.497 | 2.052 | 5.453 | 0.454 |

![Full-record peak-to-peak comparison](plots/ripple_comparison.png)

Individual waveform plots: [3 V / 12 Ω](plots/ripple_3V_12ohm.png), [5 V / 12 Ω](plots/ripple_5V_12ohm.png), [3 V / 120 Ω](plots/ripple_3V_120ohm.png), and [5 V / 120 Ω](plots/ripple_5V_120ohm.png).

The numerical values are available in the [results CSV](processed%20data/ripple_results_summary.csv).

## Relationship to the original project report

The 12 Ω full-record values agree with Table 14 (Section 8.5) of the original project report. The 120 Ω results differ slightly:

| Input, load | Historical direct / background / residual (mVpp) | Full-record direct / background / residual (mVpp) |
|---|---|---|
| 3 V, 120 Ω | 5.247 / 1.355 / 4.734 | 5.347 / 1.381 / 4.956 |
| 5 V, 120 Ω | 6.414 / 1.945 / 5.263 | 6.497 / 2.052 / 5.453 |

The historical 3 V light-load result is reproducible using the 0–20 µs subset; the exact historical 5 V processing window has not been established. The updated values are a consistently defined full-record reanalysis, not replacements for the historical report or new measurements.

The original 1.2 mVpp ripple target was not met. The estimated capacitor ESR of 0.24 Ω used in the converter simulation was inferred from practical ripple observations, so agreement between that simulation and the experiment is not independent validation of the ESR. Breadboard parasitics, probe pickup, capacitor nonidealities and measurement bandwidth should be considered when interpreting the results.

## Further investigation

Users are encouraged to improve the measurement arrangement, examine switching-synchronous and nonsynchronous noise separately, investigate the sensitivity to the acquisition window and averaging settings, and independently measure capacitor ESR or inductor-current ripple. Preserve the original raw files and document any additional processing or experiments separately.

The report uses the full-record values as its principal dataset, retaining the historical light-load comparison separately. Original report plots are preserved in `historical plots/`.
