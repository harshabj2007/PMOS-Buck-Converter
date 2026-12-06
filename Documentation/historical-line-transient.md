# Historical line-transient investigation

Source: private original project, `Simulations/power stage integration with feedback/test.{cir,log,raw}`. Numbers below were independently extracted by the Phase 1 audit; the raw archive was not included in the uploaded candidate and this extraction was not rerun.

12 Ω; 3→5 V at 30 ms and 5→3 V at 45 ms; 10 µs input ramps; 20 ms behavioral reference ramp; 0.65 V command clip; 330 µH and 220 µF; 50 ns maximum timestep; compression disabled. Final 4.2 Ω DCR and 0.24 Ω ESR are absent. K is the archived fixture sweep parameter; its circuit definition was not supplied with this upload.

| K | Maximum (V) | Minimum (V) | Rise deviation (mV) | Fall deviation (mV) | Rise settle (ms) | Fall settle (ms) |
|---:|---:|---:|---:|---:|---:|---:|
| 2.0 | 1.31049 | 1.09441 | +110.49 | −105.59 | 2.060 | 2.115 |
| 2.4 | 1.29209 | 1.11068 | +92.09 | −89.32 | 1.927 | 1.935 |
| 2.8 | 1.27906 | 1.12301 | +79.06 | −76.99 | 1.818 | 1.796 |

Extrema: 30–43 and 45–58 ms. Deviations relative to 1.200 V. Settling: first stored sample after last excursion outside ±12 mV of target within the corresponding window, relative to edge start. This is a development fixture, not experimental or final-model transient verification.
