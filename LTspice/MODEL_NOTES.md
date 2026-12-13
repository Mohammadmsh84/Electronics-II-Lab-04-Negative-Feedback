# Model and measurement notes

The original topology and all passive values follow the supplied Lab4.pdf. The primary topologies are 01_OpenLoop_AC.asc and 02_Feedback_AC.asc. Other schematics are independent measurement setups.

The base 2N3904 parameters were checked against standard.bjt inside the official LTspice XVII 17.0.34.5 installer from https://ltspice.analog.com/software/LTspiceXVII.exe. BF in that library is 300. This package deliberately sets BF={BETA}, with BETA=100, to make the calculation assumption explicit. The local name Q2N3904 prevents collisions with the installed standard model. Internal transistor DC and AC current gains need not equal BF exactly.

All ASC files and their symbols use ASCII, a subset of Windows-1252. Local symbols declare every pin and its SpiceOrder. The connectivity checker compared every symbol pin, wire junction, ground label and component value with the corresponding executable CIR file. It found no mismatches in the final 24 files.

Rref=1G provides a DC reference to the capacitively coupled output and represents an essentially unloaded measurement. No unspecified low-resistance output load was introduced. In feedback mode OUT is approximately at the first emitter DC voltage, because Rf connects those nodes while C5 blocks DC to the second collector.

Input impedance is evaluated at PORT, excluding the 50-ohm source resistance. Gain is OUT/IN, including its small attenuation. The output impedance test retains the source resistor and bias networks, zeros the input AC source, and injects an independent AC current from ground to OUT.

The loop analyzer implements the resistor's exact y network: two diagonal shunts 1/RF and two cross transconductances -1/RF. Only the reverse transconductance control is driven by TEST; output loading and feedforward are retained. The TEST DC value matches the nominal OUT DC voltage. This is a test equivalent, not a proposal to replace the physical resistor.

This is an AC-coupled bandpass loop, so inspect BOTH unity crossings. PM/PM_HF in the results refers to the descending high-frequency crossing. PMlow/PM_LF is 180 degrees minus the positive phase at the ascending low-frequency crossing. At RF=10k these are about 94.2 and 98.4 degrees; at RF=10 ohms they are about 21.4 and 2.9 degrees. A positive high-frequency margin alone is insufficient to assess the entire loop.

The loaded-open-loop auxiliary circuit is a MIDBAND h-parameter loading approximation. Its input shunt is AC coupled by a large 1 F capacitor to preserve the original transistor bias. Its output load is RF+47. Its low-frequency response is not claimed to be the full original feedback circuit.

The included numerical results were executed in NGspice 44.2. Native LTspice execution was unavailable in the preparation environment. The original LTspice analysis commands and measurements remain in the delivered files. THD boundaries use harmonics 2--10 at 10 kHz, the last 10 cycles, and a 1% criterion. Do not confuse a clipped peak-to-peak output with a usable linear output swing.
