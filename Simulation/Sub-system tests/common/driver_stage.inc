* Complementary BJT driver from the archived GD-1/GD-15 experiments.
* Required parent nodes: S, OUTP, OUTN; parameters RPU, RDRV.
* OUTP and OUTN receive the SAME logical decision.
* LOW -> PNP pull-up / PMOS OFF; HIGH -> NPN pull-down / PMOS ON.
* Rail-current measurement includes comparator pull-ups and driver.
VSENSE S DRVRAIL 0
RPU1 DRVRAIL OUTP {RPU}
RPU2 DRVRAIL OUTN {RPU}

RBP OUTP BP 5.1k
RBE_P BP DRVRAIL 2.2k
QPNP CP BP DRVRAIL 2N3906
RCP CP G {RDRV}

RBN OUTN BN 2.2k
RBE_N BN 0 4.7k
QNPN CN BN 0 2N3904
RCN CN G {RDRV}
RGS G S 100k

* D, G, S (subcircuit pin order); intentionally resistive test load.
XQ1 D G S AO3401A
RLOAD D 0 47

* Diagnostic monitors (no electrical connection back to driver).
* DUTYFLAG: drain above VIN/2, not a direct channel-current measurement.
BSTATE DUTYFLAG 0 V=if(V(D)>V(S)/2,1,0)
* Branch overlap proxy: simultaneous current toward gate from PNP
* and away from gate toward NPN, each > 0.1 mA.
* It is not a direct measurement of internal BJT cross-conduction energy.
BOVER OVERLAP 0 V=if(V(CP,G)/{RDRV}>0.1m,if(V(G,CN)/{RDRV}>0.1m,1,0),0)
