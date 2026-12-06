# Simulation and Characterization

## Overview

This directory contains the LTspice simulation resources developed during the investigation and implementation of a closed-loop PMOS buck DC–DC converter.

The simulations are organized into three categories:

- Component characterization
- Subsystem characterization
- Final converter design

The component and subsystem simulations represent selected investigations conducted during the development process, rather than an exhaustive characterization of every device and circuit.

## Final Converter Simulation

The `Project.asc` schematic represents the final converter architecture.

Its default simulation configuration investigates power-stage efficiency under the following conditions:

| Parameter | Value |
|---|---|
| Input voltage | 3–5 V, in steps of 0.5 V |
| Nominal output voltage | 1.2 V |
| Switching frequency | 100 kHz |
| Load resistance | 22 Ω |
| Auxiliary supply | 12 V |
| Transient simulation duration | 20 ms |
| Steady-state measurement interval | 15–20 ms |

The simulation directives calculate average output voltage, load current, input current, input power, output power, power-stage efficiency and the associated power difference.

The default efficiency calculation excludes the external auxiliary supply consumption and must not be interpreted as the overall efficiency of a self-contained converter.

## Extending the Characterization

The final schematic is not restricted to the supplied efficiency investigation.

Users are encouraged to modify the simulation directives and operating conditions to investigate other characteristics, including:

- Line and load regulation
- Output-voltage ripple
- Inductor-current ripple
- Continuous and discontinuous conduction modes
- Startup behaviour
- Line and load transient response
- Control-voltage and duty-cycle relationships
- Auxiliary power consumption and overall efficiency
- Component tolerances and sensitivity
- Alternative feedback compensation strategies

It is recommended to retain an unchanged copy of the reference schematic and perform additional investigations using separate working copies.

Existing analysis and measurement directives should be reviewed and modified as appropriate for each new investigation.

## Design Evolution

Some subsystem simulations represent preliminary design alternatives rather than features incorporated into the final converter.

In particular, an RC-based soft-start and reset mechanism was investigated but deliberately omitted from the final hardware implementation to reduce circuit complexity.

## Scope and Limitations

The supplied simulations represent an academic engineering investigation. Semiconductor models, averaged circuit representations and parasitic parameters contain approximations.

The results should not be interpreted as comprehensive device validation or guaranteed hardware performance.

Further characterization, independent verification, alternative implementations and improvements are encouraged.
## Archived configuration and model access

The archived 22 Ω efficiency sweep used a 0.750 V limiter reference (ideal command ceiling 55%), whereas the physical reference was set to 1 V (80%). The physical clamp curve was not measured. The earlier line-step fixture used a separate 0.65 V behavioral clip and reference ramp; its numerical extraction is documented in [historical line transient](../Documentation/historical-line-transient.md). The original transient raw archive is not bundled here.

Third-party model provenance and local acquisition: [model provenance](../Documentation/model-provenance.md), [external model dependencies](Models/external/README.md). Downloaded models are not original project contributions. Fresh LTspice execution of the relocated circuits remains unverified.
