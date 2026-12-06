# Closed-Loop PMOS Buck DC–DC Converter

Design, simulation and experimental characterization of a discrete 100 kHz PMOS buck converter, targeting 1.2 V from 3–5 V at up to 100 mA. Designed and characterized by Harsha Prakash, Indian Institute of Technology Hyderabad. This is an academic engineering investigation, not manufacturer qualification or peer-reviewed research.

## Main results

- Recorded load-regulation output: 1.199–1.202 V across the tested points.
- At 22 Ω, main-input-referenced efficiency: simulation 71.22–58.55%; experiment 68.18–56.92% from 3 to 5 V. Approximate overall DC efficiency includes an estimated 96 mW auxiliary draw and excludes the external function generator.
- At 12 Ω, direct recorded ripple: 6.895 mVpp (3 V), 9.844 mVpp (5 V); the 1.2 mVpp target was not achieved.
- Ideal CCM loop predicts positive phase margin and left-half-plane closed-loop poles for the six analyzed conditions; practical hardware margins remain unmeasured.

## Technical report

[Read the compiled technical report (PDF)](Documentation/technical-report/buck-converter-report.pdf) · [LaTeX source and build instructions](Documentation/technical-report/README.md)

## Project navigation

- [Design overview](Documentation/design-overview.md), [theoretical analysis](Documentation/theoretical-analysis.md), [design evolution](Documentation/design-evolution.md)
- [Simulation](Simulation/README.md) and [model provenance](Documentation/model-provenance.md)
- [Experimental results](Experimental%20results/README.md), [output ripple](Experimental%20results/Output%20ripple/README.md), [efficiency](Experimental%20results/Efficiency/README.md), [prototype](Experimental%20results/Prototype/README.md)
- [Historical transient summary](Documentation/historical-line-transient.md)

## Reproduce the plots

From the repository root (use a separate working copy if preserving generated outputs):

```sh
python -m venv .venv
# Activate the environment using your shell's activation command.
python -m pip install -r requirements.txt
python "Experimental results/Output ripple/scripts/plot_buck_ripple.py"
python "Experimental results/Efficiency/plot_efficiency.py"
```

Both plotting scripts ran successfully during the correction pass. Full-record ripple magnitudes use 2,000 samples per acquisition; the light-load probe assignments remain inferred and the residual is approximate. Historical processing values and plots are retained separately. Raw measurements are unchanged.

## Simulation dependencies and attribution

Use LTspice and the appropriate model revisions. The final schematic is `Simulation/Final design/Project.asc`. See [external dependencies](Simulation/Models/external/README.md) for acquisition instructions. The downloaded models are third-party resources, not claimed as original work. Their copyright notices and terms remain applicable. Unresolved external model bytes are retained in the private working copy, not bundled in the proposed public distribution. AI-assisted models and symbols are identified in the provenance notes. Fresh LTspice execution was not verified during the correction pass.

No project-wide license has been selected by the author yet; third-party models are not covered by any future project license.
