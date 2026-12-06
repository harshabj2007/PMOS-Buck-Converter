# Measurement data provenance

The six CSV files are transcriptions of the final academic project report
the private original laboratory report. They are historical results, not new instrument acquisitions
or new LTspice runs. Report table values and displayed precision are retained,
including rounding differences. Added columns identify units, fixed test
conditions, and capture filenames; they do not represent additional measurements.

| File | Report source (printed page) | Rows |
|---|---|---:|
| PWM characterization/pwm_measurements.csv | Table 10, p. 36 | 6 |
| Open loop characterization/open_loop_measurements.csv | Table 11, p. 38 | 3 |
| Line regulation/line_regulation_measurements.csv | Table 12, p. 39 | 5 |
| Load regulation/load_regulation_measurements.csv | Table 13, p. 42 | 8 |
| Efficiency/experimental_efficiency.csv | Table 15, p. 50 | 5 |
| Efficiency/simulated_efficiency.csv | Table 9, p. 34 | 5 |

## Interpretation

- PWM comparator duty is the negative-pulse duty; power-stage duty is the
  positive switching-node duty. The two measurements must not be conflated.
- Line regulation: no output variation was resolved at the recorded 1 mV
  resolution; the data do not demonstrate exactly zero line regulation.
- Load regulation: CCM/DCM classifications are inferred from switching-node
  observations, not direct physical inductor-current measurements.
- Practical efficiency uses approximately 65.45 mW output power at 22 ohms,
  and approximately 96 mW auxiliary power (12 V, 8 mA), as stated in the report.
  These repeated values are reported estimates, not separate point-by-point
  acquisitions. The overall DC-supply efficiency includes both DC supplies,
  but excludes the external function generator's own consumption.
- Simulated efficiency is main-input referenced only; the reported averages
  are taken from 15–20 ms of a 20 ms transient simulation. It must not be
  compared directly with the practical overall DC-supply efficiency.
- The power difference is not a separately measured breakdown of losses.
- Capture filenames match the supplied archive. The PNG contents have not
  been independently validated against the numerical tables.
- No output-ripple data were transferred or generated in this package.
- The source archive contains no separate efficiency captures or prototype
  photographs. No such evidence has been fabricated.
