# Experimental Characterization

## Overview

This directory documents the experimental investigations performed on the physical implementation of the PMOS buck DC–DC converter.

The experiments are intended to investigate the converter's switching behaviour, voltage regulation, output ripple and power conversion efficiency.

They represent the operating conditions investigated during the original academic project. Additional characterization under different operating conditions is encouraged, subject to the electrical ratings and limitations of the circuit.

## Experimental Equipment

The following equipment is required for reproducing the principal investigations:

- Adjustable DC power supplies
- External 12 V supply for the control circuitry
- Arbitrary function generator capable of producing a 100 kHz rising sawtooth waveform
- Digital storage oscilloscope
- Digital multimeter
- Suitable oscilloscope probes and short ground-spring attachments
- Resistive loads of 12 Ω, 22 Ω, 47 Ω and 120 Ω
- Physical implementation of the converter

Verify supply polarity, component pinouts, common ground connections and current limits before applying power. Oscilloscope ground clips must be connected only to the appropriate common-ground node.

The final hardware does not incorporate a dedicated soft-start mechanism.

## Experiment A — PWM Comparator Characterization

**Objective:** Investigate the relationship between the applied control voltage and the comparator output duty cycle.

**Operating conditions:**

- Ramp frequency: 100 kHz
- Ramp voltage range: 0.2–1.2 V
- Control voltage: 0.5–1.0 V, in steps of 0.1 V

**Procedure:**

1. Apply the rising sawtooth waveform to the PWM comparator circuit.
2. Apply an adjustable DC control voltage.
3. Observe the comparator output using the oscilloscope.
4. Record the negative-pulse duty cycle and switching frequency at each control voltage.
5. Compare the measured duty cycle with the theoretical PWM relationship.

The negative-pulse duty cycle measured at the comparator must be distinguished from the positive switching-node duty cycle of the power stage.

## Experiment B — Open-Loop Converter Characterization

**Objective:** Investigate the control voltage and switching duty cycle required to obtain an output voltage near 1.2 V without automatic feedback regulation.

**Operating conditions:**

- Input voltage: 3 V, 4 V and 5 V
- Load resistance: 22 Ω
- Switching frequency: 100 kHz

**Procedure:**

1. Configure the converter for open-loop operation by isolating the feedback-generated control signal and applying an adjustable external control voltage.
2. Set the input voltage and begin with a low conduction duty cycle.
3. Gradually adjust the control voltage until the output approaches 1.2 V.
4. Record the input voltage, output voltage, control voltage and positive switching-node duty cycle.
5. Repeat the measurements at the remaining input voltages.

Do not directly connect an external control-voltage source to an actively driven amplifier output.

## Experiment C — Closed-Loop Line Regulation

**Objective:** Evaluate the ability of the feedback controller to maintain a constant output voltage when the input voltage varies.

**Operating conditions:**

- Input voltage: 3–5 V, in steps of 0.5 V
- Load resistance: 22 Ω
- Nominal output voltage: 1.2 V

**Procedure:**

1. Restore the closed-loop feedback configuration.
2. Set the input voltage to 3 V.
3. Allow the converter to reach steady-state operation.
4. Record the output voltage, control voltage, switching duty cycle and frequency.
5. Increase the input voltage in steps of 0.5 V and repeat the measurements.

Calculate line regulation as the magnitude of the change in output voltage divided by the corresponding change in input voltage.

A zero recorded voltage difference indicates that no variation was resolved at the measurement resolution. It does not establish mathematically zero line regulation.

## Experiment D — Closed-Loop Load Regulation

**Objective:** Evaluate output-voltage regulation and conduction behaviour under different load conditions.

**Operating conditions:**

- Input voltages: 3 V and 5 V
- Load resistances: 120 Ω, 47 Ω, 22 Ω and 12 Ω
- Approximate nominal load-current range: 10–100 mA

**Procedure:**

1. Set the input voltage to 3 V.
2. Apply each load resistance, beginning with the lightest load.
3. Allow the converter to settle after each load change.
4. Record the output voltage, control voltage and positive switching-node duty cycle.
5. Observe the switching-node waveform for indications of continuous or discontinuous conduction.
6. Repeat the investigation at an input voltage of 5 V.

Calculate load current from the measured output voltage and load resistance.

Calculate load regulation as the magnitude of the output-voltage change divided by the corresponding load-current change.

Conduction-mode identification from switching-node waveforms is indirect. Direct inductor-current measurements or corresponding simulation waveforms provide additional evidence.

## Experiment E — Output-Voltage Ripple

**Objective:** Investigate switching-related output-voltage ripple under light-load and heavy-load conditions.

**Operating conditions:**

- Input voltages: 3 V and 5 V
- Load resistances: 12 Ω and 120 Ω

**Measurement configuration used in the original investigation:**

- Tektronix digital storage oscilloscope
- 10× probe attenuation
- AC coupling
- Short ground-spring connection
- 64-waveform averaging
- Switching-synchronous triggering using a second oscilloscope channel

**Procedure:**

1. Connect the measurement probe across the output capacitor bank.
2. Record the output-ripple waveform.
3. Without changing the converter operating conditions, disconnect the probe from the output and short its measurement tip to the common ground.
4. Record the measurement-background waveform using identical oscilloscope settings.
5. Export both waveforms as CSV files.
6. Process the recorded data using Python.
7. Report the peak-to-peak values of the directly measured waveform, background waveform and approximate background-subtracted residual.

Background subtraction is an approximate analysis technique. Separately acquired waveforms may not contain identical noise phases, and averaging may suppress nonsynchronous disturbances.

The background-subtracted waveform must not be represented as a calibrated noise-free measurement.

The original ripple target of 1.2 mV peak-to-peak was not achieved.

## Experiment F — Power Conversion Efficiency

**Objective:** Determine power conversion efficiency while distinguishing the main input supply from the auxiliary control supply.

**Operating conditions:**

- Input voltage: 3–5 V, in steps of 0.5 V
- Load resistance: 22 Ω
- Auxiliary supply voltage: 12 V

**Procedure:**

1. Configure the converter for closed-loop operation.
2. Set the main input voltage and allow the output to settle.
3. Measure the main input voltage and average input current.
4. Measure the output voltage and determine the output power.
5. Record the auxiliary supply voltage and current.
6. Repeat at each input voltage.

For the original steady-state investigation, the following relationships were used:

- Main input power: Pin = Vin × Iin
- Approximate resistive-load output power: Pout = Vout² / RL
- Auxiliary power: Paux = Vaux × Iaux
- Power-stage efficiency: 100 × Pout / Pin
- Efficiency including both DC supplies: 100 × Pout / (Pin + Paux)

Power-stage efficiency excludes the auxiliary supply consumption.

The reported overall efficiency includes both DC supplies but does not include the external function generator's own power consumption. The prototype is therefore not a fully self-contained converter.

## Extending the Experimental Investigation

The supplied experimental procedures are not exhaustive.

Further investigations may include startup behaviour, transient response, thermal performance, switching losses, improved ripple measurements and alternative component configurations.

When conducting new experiments, document the operating conditions, instrument settings, circuit modifications, measurement uncertainty and observed limitations.

Original measurements should be retained separately from processed results and subsequent experiments.


