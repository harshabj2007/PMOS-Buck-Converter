# Semiconductor Model Provenance and Dependencies

The models below are used in LTspice for the academic PMOS buck converter project. Source attribution is not a grant of redistribution permission. Third-party model bytes remain local dependencies unless their applicable terms explicitly permit distribution. Preserve the manufacturer's notices. The repository's own eventual license must not be represented as applying to third-party libraries.

## Dependency inventory

Paths below are relative to the simulation directory; `Models` denotes the existing centralized model folder. Retain its actual capitalization in includes (especially on Linux).

| File                                     | Interface / role                                   | Intended distribution                      |
| ---------------------------------------- | -------------------------------------------------- | ------------------------------------------ |
| `Models/external/AO3401A.mod`            | `AO3401A`, D–G–S                                   | Local external dependency                  |
| `Models/external/BZX55C5V1.lib`          | `BZX5V1`, anode–cathode                            | Local external dependency                  |
| `Models/external/ts27x_family.lib`       | `TS27X`, IN−, IN+, OUT, VDD, VSS                   | Local external dependency                  |
| `Models/external/TS272.lib`              | TS27X core plus TS272_DUAL wrapper                 | Local combined library for final schematic |
| `Models/custom/TS272_wrapper.lib`        | `TS272_DUAL` DIP-8 interface                       | Project-specific wrapper                   |
| `Models/custom/TLC372CP_mod.lib`         | `TLC372CP_CUSTOM` DIP-8 behavioural model          | Project-specific AI-assisted model         |
| `TLC372CP_DIP8.asy`, `TS272_DIP8.asy`    | Custom graphical symbols alongside final schematic | Project-specific AI-assisted symbols       |
| LTspice built-in BJT and diode libraries | 2N3904, 2N3906, 1N5819                             | Supplied by simulator; do not bundle       |

## AO3401A P-channel MOSFET

The archived model was obtained from the public rdmeneze/LTSpiceModels collection. The collection source is established; the original model author and applicability to the precise manufacturer of the physical device are not established by this alone. The final schematic uses the standard PMOS symbol with prefix `X` and the external subcircuit, not the collection's associated custom symbol.

- [Pinned AO3401A model](https://github.com/rdmeneze/LTSpiceModels/blob/5317aae70fc8d73b6eed53a70ff46ec8005ce2fa/AO3401A.mod)
- [Associated upstream symbol (not required)](https://github.com/rdmeneze/LTSpiceModels/blob/5317aae70fc8d73b6eed53a70ff46ec8005ce2fa/AO3401A.asy)
- [UMW electrical-characteristics reference used for resistance comparison](https://www.umw-ic.com/static/pdf/7089d81660f8613ad5b8bb5f610db72f.pdf)

The characterization is a consistency check under stated fixtures, not a manufacturer qualification. The gate-charge fixture uses a resistive load and does not exactly reproduce the datasheet test. Redistribution permission for the model has not been established.

## BZX55C5V1 Zener diode

The Zener was simulated using a typical PSpice macromodel from Vishay Intertechnology, attributed in its header to S. Reuter, November 12, 1996. It was stored locally as `BZX55C5V1.lib` with the original `BZX5V1` subcircuit identifier.

- [Vishay design tools](https://www.vishay.com/en/product/85604/tab/designtools-ppg/)
- [Original model text](https://www.vishay.com/docs/85285/bzx55c5v1.txt)

Keep the copyright notice intact. The reviewed archive records an electrical-content match with the downloaded source, not an identical whole-file hash. The hash below identifies the local archived version. Redistribution permission has not been established.

## TS272 operational amplifier

The TS27X family PSpice macromodel was obtained from STMicroelectronics. The local final library is renamed `TS272.lib` and contains the single-amplifier core and a project-specific dual-amplifier wrapper. Comparison of the two local cores found formatting differences and the optional name on `.ENDS`; the corrected characterization archive records the same electrical core after normalization. The model is not an independently developed transistor-level representation of ST silicon.

- [STMicroelectronics TS272 product resources](https://www.st.com/en/amplifiers-and-comparators/ts272.html)
- [TS272 datasheet](https://www.st.com/resource/en/datasheet/ts272.pdf)

A durable official direct model URL/revision was not established in the audit. The exact local bytes are identified below. The standalone TS272 test and compensation experiments call `TS27X` directly and need only `ts27x_family.lib`. The current final schematic references the combined `TS272.lib`; the separate wrapper is not an additional requirement when that combined library is used. To reconstruct it locally, obtain the correct manufacturer core and append the project wrapper after the core's `.ENDS`, retaining the original notices and checking for any file-level termination directive. Verify equivalence and run the final schematic; no automated installer is claimed here.

Wrapper interface in physical DIP-8 order:

```spice
.SUBCKT TS272_DUAL OUT1 IN1M IN1P VSS IN2P IN2M OUT2 VDD
XA IN1M IN1P OUT1 VDD VSS TS27X
XB IN2M IN2P OUT2 VDD VSS TS27X
.ENDS TS272_DUAL
```

## TLC372CP comparator

The `TLC372CP_mod.lib` model is project-specific AI-assisted behavioural modelling informed by [TI's TLC372 datasheet](https://www.ti.com/lit/ds/symlink/tlc372.pdf). It is not an official TI model. The header describes it as experimental and datasheet-calibrated, but no independent calibration dataset was supplied. It uses a smooth decision function, approximate overdrive-dependent dynamics, open-drain output NMOS, output capacitance, leakage and supply-current approximations. It does not comprehensively capture process/temperature variation, common-mode violations, channel coupling, noise or input protection.

The final revision adds `RDEL DEL VSS 1G` to the internal dynamic-response node. The revised component archive reports no earlier floating-node errors. This numerical improvement is not proof of device-model accuracy. Recorded corrected rising and falling timing results differ (about 204 and 284 ns under their stated fixture), so neither should be treated as a guaranteed TI specification.

Both custom symbols were made with AI assistance and use the same physical DIP-8 ordering as the corresponding subcircuits: OUT1, IN1−, IN1+, VSS, IN2+, IN2−, OUT2, VDD. The comparator symbol sets offsets of +1 mV and −1 mV for the two channels. Standalone test fixtures may use different loads, ramp timing and pull-ups from the final circuit.

## Publication and reproduction policy

- Retain the full original models privately; publicly track only project-specific files and third-party materials with established redistribution rights. Check Git's actual tracked files, not merely `.gitignore`.
- Provide acquisition and local installation instructions, respecting any download conditions; preserve exact filenames, subcircuit pin ordering and notices.
- Do not assume all circuit directories have the same relative path depth. Verify every include and rerun the relocated simulations in LTspice. Built-in library availability can depend on simulator version.
- AI-assisted models, symbols, circuit development and later review are acknowledged. Neither model ownership nor manufacturer endorsement is inferred from successful simulations.

The SHA-256 identifiers for the archived local model files are listed in [external dependencies](../Simulation/Models/external/README.md). The project author claims no ownership of downloaded semiconductor models. Any project license excludes these third-party materials.
