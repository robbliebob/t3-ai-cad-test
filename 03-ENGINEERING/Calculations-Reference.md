# Calculation reference (not a certified design tool)

- Torque: `tau = F * r`; power: `P = tau * omega`; `omega = 2*pi*rpm/60`.
- Gear reduction `G = motor_rpm/output_rpm`; ideal output torque `tau_out = tau_motor * G * eta`. Check efficiency, motor curves and current at operating point.
- Elevator raising load: `F = m*(g+a) + friction`; drum torque `tau = F*r/(reeving mechanical advantage * efficiency)` **only when the reeving geometry matches that model**. Analyze stage routing separately.
- Chain approximate length in pitches: `L ≈ 2C/p + (N1+N2)/2 + ((N2-N1)^2 * p)/(4*pi^2*C)` for open chain; verify exact geometry, even-link rounding and tensioner travel.
- Open belt approximate pitch length: `L ≈ 2C + pi*(D1+D2)/2 + (D2-D1)^2/(4*C)` for pitch diameters, with approximate formula valid for moderate pulley size differences; verify with vendor calculator and stock belt lengths.
- Beam bending, shaft deflection, bearing life and safety factors require **actual geometry, materials and loads**; do not apply generic constants without evidence.

The Python reference calculator in `tools/mechanism_calcs.py` implements selected formulas, with explicit limitations. **It does not select a safe motor or certify a design.**
