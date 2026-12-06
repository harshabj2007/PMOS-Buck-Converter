# Final Converter Design Overview

This document describes the reference circuit implemented during the undergraduate PMOS buck converter project at IIT Hyderabad. The final LTspice schematic (`Project.asc` in `simulation/Final design/`) is the electrical reference. The component and subsystem experiments investigate selected aspects of the design; they are not all part of the final hardware. The project involved theoretical study, AI-assisted circuit development, simulation and practical breadboard measurements.

## Specifications and scope

| Parameter | Target / configuration |
| --- | --- |
| Main DC input | 3–5 V |
| Nominal output | 1.2 V |
| Maximum nominal load current | 100 mA |
| Switching frequency | 100 kHz |
| Ripple target | ≤1.2 mV peak-to-peak (not achieved) |
| External control supply | +12 V |
| External PWM ramp | 0.2–1.2 V rising sawtooth, 100 kHz |
| Implementation | Discrete analog control, asynchronous buck power stage, breadboard |

## Functional architecture

```mermaid
flowchart LR
    VIN[Main DC input] --> P[PMOS and freewheel diode]
    P --> LC[LC output filter]
    LC --> O[Regulated output / load]
    O --> E[TS272 error amplifier / Type-III network]
    REF[Zener-derived reference] --> E
    E --> L[Control-voltage limiter]
    REF --> L
    L --> PWM[TLC372CP PWM comparator]
    AFG[External 100 kHz ramp] --> PWM
    PWM --> GD[Complementary BJT gate driver]
    GD --> P
    AUX[External 12 V supply] --> REF
    AUX --> E
    AUX --> PWM
```

The diagram shows functional signal flow, not literal wiring or every supply connection. The driver and comparator output pull-ups use the main input rail. Use the schematic for pin connections.

## Power stage

The high-side AO3401A P-channel MOSFET connects the input to the switching node when conducting. A 1N5819 Schottky diode provides a freewheeling path when the MOSFET is off and the inductor current remains positive. The output filter smooths the switching waveform. In light-load DCM, the inductor current reaches zero before the next cycle.

| Component | Value / part |
| --- | --- |
| High-side switch | AO3401A |
| Freewheel diode | 1N5819 |
| Inductor | 330 µH; measured winding resistance ≈4.2 Ω |
| Output capacitor bank | 10 × 22 µF in parallel; nominal 220 µF |
| Lumped capacitor ESR in simulation | 0.24 Ω, inferred from measured ripple, not independently measured |
| Input decoupling (schematic) | 47 µF and 100 nF |
| Test loads | 120 Ω, 47 Ω, 22 Ω, 12 Ω |

The measured winding resistance introduces substantial loss and raises the required CCM duty cycle. The capacitor bank was chosen to obtain the nominal capacitance and potentially reduce equivalent ESR, but the original ripple target was not met.

## PWM generation and gate drive

The TLC372CP dual open-drain comparator compares the control voltage with the external ramp. The ideal commanded conduction fraction increases with control voltage. Actual comparator output duty, gate-low duty and switching-node-high duty are different measured quantities and may differ because of polarity, loading and delays. Always identify the measured node and pulse polarity.

A 2N3906 PNP and 2N3904 NPN drive the PMOS gate toward the source rail (off) and ground (on), respectively. With the source connected to the main input, the ideal gate-source swing is approximately 0 V to −Vin. The final circuit uses two 5.6 kΩ comparator pull-ups, two 180 Ω collector resistors and a 100 kΩ gate-to-source resistor; the complete bias network is shown in Project.asc.

## Voltage reference and control-voltage limiter

The +12 V auxiliary supply biases a BZX55C5V1 Zener via 1.5 kΩ. Two 10 kΩ potentiometers derive the error-amplifier reference (nominally 1.2 V) and an adjustable limiter reference. The TS272 contains the error amplifier and active upper control-voltage limiter. The latter uses a 3.3 kΩ series resistor and 1N5819 diode to sink current when limiting is required.

The final schematic sets `alpha_ref=0.226109` and `alpha_lim=0.141318`. These are divider fractions, not guaranteed terminal voltages; loading and the Zener operating point matter. A provisional limiter reference near 0.75 V is discussed in the original theory, but actual clamping must be established from the full circuit. The recorded 3 V, 12 Ω practical control voltage is 0.814 V, so the reference should not be represented as a hard 0.75 V clamp. This limiter is not direct inductor-current protection.

A preliminary RC soft-start and reset circuit was investigated but omitted from the final hardware to reduce complexity. Its retained subsystem files describe an alternative, not the implemented startup circuit.

## Type-III feedback compensation

The error amplifier compares output voltage with the reference. Its frequency-dependent input and feedback networks shape loop gain and phase. Final equivalent component values (schematic labels):

| Component | Practical combination | Equivalent |
| --- | --- | --- |
| R9 | 20 kΩ + 2.2 kΩ series | 22.2 kΩ |
| R10 | Single resistor | 330 Ω |
| R11 | 20 kΩ + 3.3 kΩ series | 23.3 kΩ |
| C3 | 22 nF and 100 nF series | 18.03 nF |
| C4 | 330 pF + 100 pF parallel | 430 pF |
| C5 | 10 nF + 4.7 nF + 2.2 nF parallel | 16.9 nF |

See [theoretical analysis](theoretical-analysis.md) for the ideal network transfer function and the limitations of averaged loop analysis.

## Operating modes and validation

The original experiments investigated PWM duty, manually adjusted open-loop operation, closed-loop line and load regulation, output ripple and conversion efficiency. The final schematic is configured by default for the 22 Ω power-stage efficiency sweep, not an exhaustive test suite. Additional investigations can use working copies and changed simulation directives.

The main-input-referenced efficiency excludes the external control supply; the reported efficiency including both DC supplies also excludes the external function generator's own power consumption. The prototype is not a self-contained commercial regulator.

See [design evolution](design-evolution.md) for the distinction between preliminary and final implementations and [model provenance](model-provenance.md) for simulation model boundaries. For reproduction, follow the simulation and experimental README files. Use current-limited low-voltage supplies and verify the pinouts, grounding and actual operating conditions; the photos are not a wiring guide.

**Source basis:** original course-project report, §§2–7 and 8.4, and the supplied final `Project.asc`. No additional hardware validation is claimed here.
