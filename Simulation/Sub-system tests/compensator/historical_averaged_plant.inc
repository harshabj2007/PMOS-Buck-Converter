* Historical AC-5S model: ideal CCM averaged stage, hard limiter.
* Required parameters: K, VIN_DC, LINE_AC, LOOP_AC.
* The 0.65 V hard clamp limits ideal duty to 0.45.
* At the ideal 3 V / 1.2 V operating point, D=0.4.
* Not the final physical limiter or nonideal switching plant.
VLINE VIN 0 DC {VIN_DC} AC {LINE_AC}
VSUP VCC12 0 12
VREF REF 0 DC 1.2

* TS27X: IN- IN+ OUT VDD VSS.
XERROR FB REF CTRL_RAW VCC12 0 TS27X
* Zero-DC series injection; preserves the original DC feedback path.
VPROBE SENSE OUT DC 0 AC {LOOP_AC}

* Historical Type-III network. K scales feedback resistance and
* inversely scales capacitances, preserving their RC products.
R1 SENSE FB 22k
R3 SENSE NZ 330
C3 NZ FB 18n
R2 CTRL_RAW NF {8.2k*K}
C2 NF FB {47n/K}
C1 CTRL_RAW FB {1.2n/K}

BCTRL CTRL 0 V=max(0,min(V(CTRL_RAW),0.65))
BDUTY DUTY 0 V=max(0,min((V(CTRL)-0.2)/1,0.45))
BAVG SW 0 V=V(VIN)*V(DUTY)

LBUCK SW OUT 330u
COUT OUT 0 220u
RLOAD OUT 0 12
