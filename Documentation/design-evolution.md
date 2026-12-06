# Design Evolution and Engineering Decisions

This record distinguishes the historical development experiments from the final implemented converter and later repository cleanup. It is not an exhaustive chronological lab notebook. Exact motivations are recorded only where supported by the original report or the project author's recollection; other changes are described without assigning an unverified cause.

## From component tests to the final converter

1. Device-model characterization: PMOS conduction, on-resistance, transfer behaviour, gate charge and switching; comparator sink current, timing and PWM; operational-amplifier DC tracking.
2. Subsystem investigation: complementary BJT driver, comparator/driver interface, voltage reference, and averaged feedback compensation.
3. Intermediate open-loop and closed-loop integration during development.
4. Final closed-loop breadboard implementation and LTspice schematic, followed by practical characterization.
5. Repository review: corrected selected netlists, standardized paths and filenames, and retained validation evidence and measurement limitations.

The intermediate integration netlists remain in the private original archive. The public-facing simulation collection uses the final schematic as the canonical integrated design. Open-loop experimental results remain useful and are documented separately.

## Recorded changes

| Aspect                          | Earlier design / investigation                                     | Final implementation / repository decision            | Reason or evidence                                                                                                                                                      |
| ------------------------------- | ------------------------------------------------------------------ | ----------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Soft-start                      | 47 kΩ / 100 nF RC network with reset prototype                     | Dedicated soft-start/reset omitted                    | Author confirmed reduction of hardware complexity; no claim that final hardware has soft-start                                                                          |
| Gate-driver pull-ups            | 5.1 kΩ in preliminary tests                                        | 5.6 kΩ                                                | Historical and application-value fixtures document the change; exact selection rationale not established                                                                |
| Gate-driver collector resistors | 200 Ω in preliminary tests                                         | 180 Ω                                                 | Final schematic and report; exact selection rationale not established                                                                                                   |
| Reference network               | Preliminary Zener-derived reference and startup circuit            | Two 10 kΩ reference/limiter potentiometers            | Final schematic uses separate references; provisional limiter threshold is not a verified hard clamp                                                                    |
| Compensation                    | Parameterized historical averaged-plant tests with K = 2, 2.4, 2.8 | Practical R9/R10/R11 and C3/C4/C5 network             | Available resistor/capacitor denominations required series and parallel combinations; historical phase margins do not certify the final hardware                        |
| Inductance                      | Nominal 330 µH in idealized calculations                           | 330 µH with measured 4.2 Ω winding DCR in final model | Account for measured conduction loss and duty requirement                                                                                                               |
| Capacitance                     | Nominal 220 µF                                                     | Ten 22 µF capacitors in parallel                      | Component availability and intended ESR reduction; target ripple not achieved                                                                                           |
| Capacitor ESR                   | Idealized output filter                                            | 0.24 Ω lumped ESR in final simulation                 | Estimated from practical full-load ripple, not a separate ESR measurement                                                                                               |
| Comparator model                | Earlier `TLC372CP_custom.lib` / `TLC372CP.lib`                     | `TLC372CP_mod.lib` with 1 GΩ `RDEL` path              | Explicit DC path for internal dynamic-response node; corrected component runs lack earlier floating-node diagnostics                                                    |
| TS272 interface                 | Single-channel ST TS27X model                                      | Dual DIP-8 wrapper around two instances               | Maps the single-channel model to the physical package; the two local core copies differ only in formatting and the optional `.ENDS` name under the comparison performed |

## Preliminary soft-start and reference tests

The retained `zener_soft_start_reset.cir` and `.asc` describe a prototype explored during development. The final circuit has the Zener-based reference and control limiter, without the dedicated RC soft-start or reset mechanism. Do not connect or interpret the prototype as a required part of the final implementation. The `dual_reference_dc.cir` experiment is closer to the final reference network, but does not include the complete limiter dynamics.

## Feedback and practical limitations

The idealized historical compensation experiments gave nominal loop-gain estimates for a simplified averaged plant. The added nonideal averaged test includes a winding resistance, estimated ESR and assumed diode drop. Its results should be interpreted only near a feasible CCM operating point with an inactive limiter. It is not a switching-loop or hardware stability measurement.

At 3 V and 100 mA the approximate CCM duty requirement including 4.2 Ω DCR and a 0.3 V diode drop is 58.18%, substantially greater than the 40% lossless prediction. The limiter setting must allow the actual duty needed, without being confused with current protection. The archived 22 Ω efficiency sweep confirms a 0.750 V simulated reference (55% ideal command ceiling); the author-confirmed physical reference is 1 V (80%). The archived 22 Ω waveform does not establish the cause of the 12 Ω droop, and the physical clamp characteristic remains unmeasured.

## Repository-stage corrections (December 2026)

These are later documentation and simulation-review changes, not additional experiments performed on the original physical prototype.

- The comparator propagation-delay experiment was split into rising and falling fixtures, each intended to provide a 100 mV step and 10 mV final overdrive. The corrected component archive contains recorded LTspice runs. The behavioural model remains approximate.
- Component characterization now uses consistent model references, explicit measurement conventions and the final comparator model. The PMOS datasheet comparison covers three paired test conditions; gate charge is also calculated from model-terminal current integration.
- Shared `.inc` definitions avoid duplication across the subsystem tests. Newly added subsystem experiments are distinguished from historical experiments. The revised subsystem archive contained historical result transcriptions, not fresh execution evidence; rerun the relocated files before claiming new validated results.
- The final schematic was reorganized to reference centralized model files. The author reports checking its dependencies. This is distinct from executing every relocated experiment.
- The ripple script now covers all four operating conditions with a common full-record peak-to-peak method. The two 120 Ω measurement-role assignments are inferred, and their recalculated residuals differ from the historical report (3 V: 4.734 → 4.956 mVpp; 5 V: 5.263 → 5.453 mVpp). The original files and report remain historical evidence. See the Output ripple README and source manifest for the reanalysis.

## What remains open

- Confirm the light-load output/background acquisition identities if possible.
- Rerun the reorganized subsystem and component circuits and retain fresh validation records; do not conflate archive evidence with newly relocated executions.
- Investigate actual limiter behaviour, startup and line/load step response separately from steady-state regulation.
- Improve ripple through component selection, lower DCR/ESR and layout; do not infer independent ESR validation from ripple agreement.
- Establish third-party model redistribution permission before tracking those files. Cite sources and preserve original notices regardless.

Further characterization is encouraged. This record is intended to preserve the reasoning and uncertainties of the project, not portray the prototype as an optimized production design.

**Source basis:** original course-project report §§3, 6–9; final schematic; reviewed component and subsystem archives; author-confirmed soft-start decision and repository-stage review.


