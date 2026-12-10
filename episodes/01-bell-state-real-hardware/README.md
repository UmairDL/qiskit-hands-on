# Episode 1: Bell State on a Simulator vs a Real IBM Quantum Computer

Build two entangled qubits (a Bell state), run the circuit on a simulator and on **ibm_marrakesh** (a real 156-qubit IBM quantum computer), and compare the results.

![Qubits and entanglement](../../animations/gifs/01_qubits_and_entanglement.gif)

## The circuit

![Bell state circuit](images/bell_circuit.png)

| Step | Gate | What it does (in plain English) |
|---|---|---|
| 1 | `H` on qubit 0 | Spins the first coin: a 50/50 mix of 0 and 1 |
| 2 | `CNOT` (0 → 1) | Links the second coin to the first (entanglement) |
| 3 | Measure | Looks at both coins: should always be `00` or `11` |

## Results (4,000 runs each)

![Simulator vs hardware](images/simulator_vs_hardware.png)

| Outcome | Simulator | ibm_marrakesh |
|---|---|---|
| 00 | 2005 | 1932 |
| 01 | 0 | 57 |
| 10 | 0 | 62 |
| 11 | 1995 | 1949 |

- **97%** of real runs gave `00` or `11`, so the entanglement worked.
- **3%** (119 of 4,000) gave `01` or `10`. That is **hardware noise**.

Raw numbers: [`results/counts.json`](results/counts.json). Job ID on IBM Quantum: `dcdbtkahqbjc73adp0ng` (run on 11 Dec 2026).

![What the results mean](../../animations/gifs/03_what_the_results_mean.gif)

## Run it yourself

Open [`bell_state.ipynb`](bell_state.ipynb) and run the cells in order. Step 0 explains how to save your IBM key safely. Your numbers will be a little different every time, because noise changes from run to run and from chip to chip.
