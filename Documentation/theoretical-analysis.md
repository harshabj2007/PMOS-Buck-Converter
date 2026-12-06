# Theoretical Analysis

A compact reference for the analytical models used in the PMOS buck converter project. This is not a substitute for the full project report. Unless noted, the equations assume steady-state CCM, small ripple, ideal switching transitions and constant component parameters.

## 1. Power-stage operating principle

The switching period is $T_s=1/f_s=10\,\mu\text{s}$ at 100 kHz. Let $D$ denote the actual PMOS conduction fraction (not necessarily the duty reading at every circuit node). During conduction the ideal inductor voltage is $V_{in}-V_o$; during freewheeling it is $-V_F-V_o$ for an assumed constant diode drop $V_F$.

Inductor volt-second balance in periodic CCM gives

$D(V_{in}-V_o)+(1-D)(-V_F-V_o)=0,$

$V_o=D(V_{in}+V_F)-V_F.$

For a lossless diode this reduces to $V_o=DV_{in}$. Including winding resistance $R_{DCR}$ and PMOS resistance $R_{DS(on)}$ gives the first-order relation

$V_o\approx DV_{in}-(1-D)V_F-I_oR_{DCR}-DI_oR_{DS(on)}.$

Neglecting the last term, at 3 V input, 1.2 V output, 100 mA, $R_{DCR}=4.2\,\Omega$ and assumed $V_F=0.3$ V, the required duty is approximately 0.582. This is a CCM estimate, not a measured maximum or a hard limiter specification.

## 2. Inductor current and conduction modes

With series resistance neglected and triangular ripple,

$\Delta I_L\approx\frac{(V_o+V_F)(1-D)}{Lf_s},\qquad I_{L,\min}\approx I_o-\frac{\Delta I_L}{2}.$

The approximate boundary is $I_{crit}=\Delta I_L/2$. For $L=330\,\mu H$, $V_o=1.2$ V and $V_F=0.3$ V, the report estimates 12.4 mA at 3 V and 16.3 mA at 5 V, neglecting winding losses. At 12 Ω the nominal load draws 100 mA; at 120 Ω it draws about 10 mA. The lighter load may therefore enter DCM. In DCM the inductor current has a zero-current interval, and the CCM conversion law no longer directly applies. Practical mode identification from switching-node waveforms is indirect.

## 3. Capacitor and ripple

For a nominal output capacitance $C=220\,\mu F$,

$i_C=i_L-i_o,\qquad \frac{dv_C}{dt}=\frac{i_C}{C}.$

For triangular CCM ripple the capacitive contribution is approximately

$\Delta V_{C,pp}\approx\frac{\Delta I_L}{8f_sC}.$

A useful conservative first-order estimate including ESR is

$\Delta V_{o,pp}\lesssim\Delta I_L\left(R_{ESR}+\frac{1}{8f_sC}\right).$

The capacitive term is equivalent to about 5.68 mΩ; at a nominal 33 mA current ripple, a 1.2 mVpp target suggests an ESR budget near 30.7 mΩ under this approximation. The 0.24 Ω simulation ESR was inferred from the measured full-load ripple, not measured independently. Thus agreement with those measurements is not independent validation. The original ripple target was not achieved. Switching spikes, layout, probe pickup, capacitor ESL and DCM alter the simple estimate.

For a load increase $\Delta I$, the initial ideal capacitor voltage slope is approximately $-\Delta I/C$; an ESR-related step may also occur. For a nominal 22 Ω to 12 Ω load step, the current change is 45.5 mA and the ideal initial slope about −0.207 mV/µs. This is a theoretical illustration, not a recorded hardware transient result.

## 4. PWM and feedback

For a linear rising ramp, the fraction of time for which $V_{ctrl}>V_{ramp}$ is

$D_{cmd}=\operatorname{clip}\left(\frac{V_{ctrl}-0.2}{1.2-0.2},0,1\right).$

The ideal small-signal modulation gain away from limiting is $G_{PWM}=1\,V^{-1}$. Comparator outputs, gate voltage and switching node can have different polarities, threshold definitions and delays. The original practical PWM table labels its reading as negative-pulse duty; verify the actual measurement node and convention before equating that reading to this commanded conduction fraction. Do not assume that a provisional limiter reference equals the effective clamp voltage.

With direct output feedback, the voltage error is $e=V_{ref}-V_o$. The controller increases the command when output voltage falls. The nominal ideal averaged CCM equations are

$L\frac{di_L}{dt}=dV_{in}-v_o,\qquad C\frac{dv_o}{dt}=i_L-\frac{v_o}{R_L}.$

Linearizing about an operating point at fixed input voltage yields

$G_{vd}(s)=\frac{\widehat v_o(s)}{\widehat d(s)}=\frac{V_{in}}{LCs^2+(L/R_L)s+1}.$

The nominal undamped LC frequency is $f_0=1/(2\pi\sqrt{LC})\approx591$ Hz (reported as about 590 Hz). The phase lag of the second-order plant motivates phase-lead compensation. The real power stage differs through diode drop, winding resistance, capacitor ESR, device dynamics and switching.

## 5. Type-III compensator

For the implemented ideal-op-amp network, use the schematic labels and the following impedances:

$Z_{in}=R_9\parallel\left(R_{10}+\frac{1}{sC_3}\right),\qquad Z_f=\frac{1}{sC_4}\parallel\left(R_{11}+\frac{1}{sC_5}\right).$

With the reference fixed and the error defined as minus the small-signal output voltage,

$G_c(s)=\frac{Z_f}{Z_{in}}=\frac{[1+s(R_9+R_{10})C_3](1+sR_{11}C_5)}{sR_9(C_4+C_5)(1+sR_{10}C_3)\left(1+s\frac{R_{11}C_4C_5}{C_4+C_5}\right)}.$

The ideal network contains an integrator, two finite zeros and two finite poles.

| Break frequency | Formula                         | Nominal value |
| --------------- | ------------------------------- | ------------- |
| Zero 1          | $1/[2\pi(R_9+R_{10})C_3]$       | 392 Hz        |
| Zero 2          | $1/(2\pi R_{11}C_5)$            | 404 Hz        |
| Pole 1          | $1/(2\pi R_{10}C_3)$            | 26.7 kHz      |
| Pole 2          | $(C_4+C_5)/(2\pi R_{11}C_4C_5)$ | 16.3 kHz      |

Values use R9 = 22.2 kΩ, R10 = 330 Ω, R11 = 23.3 kΩ, C3 = 18.03 nF, C4 = 430 pF and C5 = 16.9 nF. The zeros introduce phase lead near the LC/crossover region; the high-frequency poles reduce gain toward the switching range. The actual TS272 is not an ideal amplifier.

## 6. Loop response and stability boundaries

For unity feedback, ideal small-signal PWM and an inactive limiter,

$T(s)=G_c(s)G_{PWM}G_{vd}(s),\qquad \frac{\widehat v_o}{\widehat v_{in}}=\frac{G_{vg}(s)}{1+T(s)}.$

The unity-gain crossover satisfies $|T(j\omega_c)|=1$; the conventional phase margin is $180^\circ+\arg T(j\omega_c)$ with appropriate phase unwrapping. Check the operating point, all relevant crossings and closed-loop stability; a single reported phase margin is not sufficient in every system. Historical averaged-plant estimates and newly added nonideal averaged fixtures are not measured hardware phase margins. Steady-state line/load sweeps do not establish transient recovery time or stability under every disturbance. Startup, line/load steps and switching-loop response are appropriate extensions.

## 7. Losses and efficiency

Approximate triangular CCM inductor RMS current:

$I_{L,rms}^2\approx I_o^2+\frac{(\Delta I_L)^2}{12}.$

Conduction losses include $P_{DCR}=I_{L,rms}^2R_{DCR}$, $P_{MOS}\approx DI_{L,rms}^2R_{DS(on)}$ and $P_{diode}\approx(1-D)V_FI_o$. At nominal 100 mA, DCR alone contributes at least approximately 42 mW under the nominal resistance assumption. First-order switching and gate-charge estimates are $P_{sw}\approx V_{in}I_o(t_r+t_f)f_s/2$ and $P_g\approx Q_gV_{drive}f_s$. These approximations do not separately quantify measured loss contributions.

For periodic steady-state simulation, use averaged instantaneous powers:

$P_{in}=\langle-v_{in}i_{Vin}\rangle,\qquad P_o=\langle v_oi_{load}\rangle,\qquad \eta_{stage}=100\frac{P_o}{P_{in}}.$

The minus sign follows LTspice's voltage-source current convention. For practical nearly constant resistive-load voltage, $P_o\approx V_o^2/R_L$. Efficiency including the auxiliary DC supply uses $100P_o/(P_{in}+P_{aux})$. Neither reported metric includes the external ramp generator's own power consumption. The original 22 Ω simulated and practical stage efficiencies span 71.22–58.55% and 68.18–56.92%, respectively, as input increases from 3 to 5 V.

**Source basis:** original project report §§6–7, with the assumptions and distinctions made explicit. Equations are analytical approximations; no new physical measurements or stability guarantees are implied.
