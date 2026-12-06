# Hardware Prototype and Laboratory Setup

The photographs in this directory document the breadboard implementation and laboratory instruments used during the practical investigation of the closed-loop PMOS buck DC–DC converter. They are representative records of the original work, not a complete wiring guide or a record of every experimental operating point.

## Breadboard implementation

![Breadboard implementation of the converter](images/breadboard_prototype.png)

The prototype implements a PMOS switching power stage and discrete supporting circuitry for PWM generation, gate driving, voltage referencing and feedback compensation. The output filter includes a bank of electrolytic capacitors. The nominal design converts a 3–5 V main input to approximately 1.2 V at 100 kHz, using an external 12 V control supply and an external ramp generator.

The final hardware does not include the RC soft-start and reset mechanism investigated in the preliminary reference-network simulations. It was omitted to reduce hardware complexity. Breadboard wiring and component parasitics are relevant limitations when interpreting the measured ripple and switching behaviour.

## Laboratory instruments

| Instrument | Model | Role in the investigation |
| --- | --- | --- |
| Digital oscilloscope | Tektronix TBS2102B | Switching waveforms, duty cycle, frequency and ripple |
| Triple-channel DC supply | Keithley 2231A-30-3 | Main converter input and auxiliary control supply |
| Arbitrary function generator | Tektronix AFG1022 | External 100 kHz PWM ramp |
| Digital multimeters | Fluke 101 (two units pictured) | DC and AC voltage readings |

### Switching waveform

![Oscilloscope displaying a switching waveform](images/oscilloscope_switching_waveform.png)

The oscilloscope shows a periodic switching waveform with a displayed frequency of approximately 100.1 kHz and a peak-to-peak voltage of 3.920 V. The exact probe node and load condition are not identified in the photograph alone. This image is evidence of switching operation, not a measurement of the regulated DC output or its millivolt-level ripple.

### Main and auxiliary DC supplies

![DC power supply showing main and auxiliary rails](images/dc_power_supply.png)

The photograph shows channel 1 at 12.00 V and approximately 0.008 A, and channel 2 at 3.00 V and approximately 0.032 A. These readings are consistent with the reported 3 V efficiency operating point. The photograph alone does not establish the load resistance or whether other readings were acquired simultaneously.

The main-input-referenced power-stage efficiency and the efficiency including the auxiliary DC supply are distinct quantities. The external function generator's own power consumption was not included in the original efficiency accounting.

### External ramp generator

![Function generator configured for the PWM ramp](images/function_generator_ramp.png)

The display shows a 100 kHz arbitrary waveform, a 10 µs period, a 1.000 V peak-to-peak amplitude, a 700 mV offset and a High Z load setting. The displayed ramp rises from approximately 0.2 V to 1.2 V. These are the nominal PWM excitation settings used in the project. The waveform should be verified at the actual comparator input when reproducing the experiment.

### Multimeter readings

![Two multimeters in DC and AC voltage modes](images/multimeter_readings.png)

The left meter displays approximately 1.200 V in DC voltage mode; the right meter is set to AC voltage mode and displays 0.009. The latter is not a current measurement, nor should it be interpreted as a calibrated 9 mV peak-to-peak switching-ripple measurement. The exact measurement connections are not visible.

## Reproducing the experiments

Refer to the [experimental characterization guide](../README.md) for the operating conditions and measurement procedures. The [efficiency datasets](../Efficiency/) provide numerical results for comparison with the final simulation.

Before powering a reproduction, verify the circuit connections, device pinouts, supply polarities, current limits, common-ground arrangement and actual ramp amplitude. Connect earth-referenced oscilloscope probe grounds only to the appropriate common ground. The photographs are illustrative; use the final circuit schematic as the electrical reference.

## Image provenance

All five photographs are original project images supplied by the project author. The original project photographs were supplied in WebP format and converted here to PNG for broader Markdown viewer compatibility. No visual edits or synthetic additions were made; only the file format and filenames were changed for clarity.
