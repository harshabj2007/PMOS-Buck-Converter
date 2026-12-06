# Power-Stage Efficiency Comparison

This directory compares the original simulated and practical **power-stage efficiency** results at a fixed load of 22 Ω, nominal output voltage of 1.2 V and nominal switching frequency of 100 kHz. The main input is swept from 3 V to 5 V in steps of 0.5 V.

![Simulated and practical power-stage efficiency](efficiency_comparison.png)

## Data sources

- `simulated_efficiency.csv`: transcription of Table 9 of the original project report. The simulation runs for 20 ms and measures average powers over 15–20 ms.
- `experimental_efficiency.csv`: transcription of Table 15 of the original project report, with the accompanying nominal output-power and auxiliary-supply estimates. These are historical measurements, not new measurements.
- `plot_efficiency.py`: reads both CSV files and plots the reported `power_stage_efficiency_pct` column, without hardcoding the data or including the overall efficiency series.

Power-stage efficiency is 100 × Pout / Pin, where Pin refers to the main input supply. In the practical investigation, resistive-load output power was approximated by Vout² / RL. The simulation uses average instantaneous powers. Neither plotted series includes the auxiliary 12 V control supply or external function generator power. The practical CSV retains the original overall DC-supply efficiency column for completeness, but it is not plotted.

## Regenerate the plot

Install Matplotlib in your Python environment:

```sh
python -m pip install matplotlib
```

Run the script from this directory:

```sh
python plot_efficiency.py
```

The script saves `efficiency_comparison.png` alongside the source CSV files, regardless of the current working directory. To also open an interactive plot, use `python plot_efficiency.py --show`. The `--output` option can specify an alternative filename.

## Interpretation

Both datasets exhibit decreasing stage efficiency as the input voltage increases. At 3 V, the simulated and measured values are 71.22% and 68.18%; at 5 V, they are 58.55% and 56.92%. The two series are comparable in their supply-power accounting but remain subject to model approximations, instrument resolution, component tolerances and other experimental limitations. The connecting lines are guides to the eye, not fitted models or evidence of performance between tested conditions.
