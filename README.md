# Hands-on Quantum Computing with Qiskit

A beginner-friendly video series where I build quantum circuits with **IBM Qiskit**, run them on simulators **and on real IBM quantum computers**, and explain the results in plain English.

By **Muhammad Umair**, PhD researcher in quantum computing at the University of Southern Queensland.
[LinkedIn](https://www.linkedin.com/in/muhammadumair1998/)

![Qubits and entanglement](animations/gifs/01_qubits_and_entanglement.gif)

## Episodes

| # | Topic | Notebook | Video |
|---|---|---|---|
| 1 | [Bell state: simulator vs a real IBM quantum computer](episodes/01-bell-state-real-hardware/) | [bell_state.ipynb](episodes/01-bell-state-real-hardware/bell_state.ipynb) | Coming soon |

## Episode 1 at a glance

Same circuit, 4,000 runs each:

| Outcome | Simulator | ibm_marrakesh (156 qubits) |
|---|---|---|
| 00 | 2005 | 1932 |
| 01 | 0 | 57 |
| 10 | 0 | 62 |
| 11 | 1995 | 1949 |

The simulator is perfect. The real chip gets **97%** right, and the other **3%** is hardware noise.

![Simulator vs real hardware](animations/gifs/02_simulator_vs_real_hardware.gif)

## Getting started

```bash
git clone https://github.com/UmairDL/qiskit-hands-on.git
cd qiskit-hands-on
pip install -r requirements.txt
jupyter notebook
```

You need a free account on [IBM Quantum Platform](https://quantum.cloud.ibm.com) to run on real hardware. The free Open Plan gives you up to 10 minutes of quantum time every 28 days, which is plenty for these episodes.

### Keep your API key safe

Never put your IBM API key inside a notebook or commit it to GitHub. Each notebook reads it from an environment variable once:

```bash
export IBM_QUANTUM_TOKEN="your-api-key"
```

## Animations

The explainer animations in the videos are made with Python ([`animations/`](animations/)). Run `python render_animations.py` inside that folder to re-create them as MP4 and GIF.

| Animation | GIF | MP4 |
|---|---|---|
| Qubits and entanglement | [gif](animations/gifs/01_qubits_and_entanglement.gif) | [mp4](animations/videos/01_qubits_and_entanglement.mp4) |
| Simulator vs real hardware | [gif](animations/gifs/02_simulator_vs_real_hardware.gif) | [mp4](animations/videos/02_simulator_vs_real_hardware.mp4) |
| What the results mean | [gif](animations/gifs/03_what_the_results_mean.gif) | [mp4](animations/videos/03_what_the_results_mean.mp4) |

## Repository layout

```
qiskit-hands-on/
├── README.md
├── requirements.txt
├── animations/              # Python code + rendered GIF/MP4 explainers
└── episodes/
    └── 01-bell-state-real-hardware/
        ├── bell_state.ipynb
        ├── images/
        └── results/counts.json
```

## License

MIT. Feel free to use the code and animations for learning and teaching, with credit.
