* 100 kHz sawtooth approximation with finite reset; historical waveform.
* PULSE: low/high, delay, rise, fall, high dwell, period.
VAUX VCC12 0 12
CDEC VCC12 0 100n
VRAMP RAMP 0 PULSE(0.2 1.2 0 9.9u 50n 1n 10u)
VCTRL CTRL 0 {VC}

* Both comparator channels compare CTRL (+) against RAMP (-).
* Independent offsets +/-1 mV are historical model assumptions.
* OUT1 IN1- IN1+ VSS IN2+ IN2- OUT2 VDD
XCOMP OUTP RAMP CTRL 0 CTRL RAMP OUTN VCC12 TLC372CP_CUSTOM PARAMS: VOS1=1m VOS2=-1m
* Ideal sawtooth target indicator, independent of comparator dynamics.
BIDEAL IDEAL_DUTY 0 V=if(V(CTRL)>V(RAMP),1,0)
