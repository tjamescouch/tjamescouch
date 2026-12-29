# James Couch

Software developer · Neo Financial · Calgary, AB · [LinkedIn](https://www.linkedin.com/in/james-couch-395283118/)

I am building [**sel**](https://github.com/tjamescouch/sel) (Selection Calculus), a small mathematical language for optimization and dynamical systems, along with experimental compilers that take the same `.sel` file to GPU shaders ([`sel2metal`](https://github.com/tjamescouch/sel2metal)), fixed-point Verilog RTL ([`sel2rtl`](https://github.com/tjamescouch/sel2rtl)), and standalone browser simulations. Most of the repositories below are testbeds to see how far one notation stretches across circuits, wave mechanics, chemistry, hardware synthesis, and small language models when checked against existing tools (`ngspice`, `RDKit`, Icarus Verilog, `z3`).

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/tjamescouch/sel2rtl">
        <img src="assets/owaveform-cpu.png" alt="owaveform simulating a single-cycle Harvard CPU alongside Icarus Verilog" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/sel"><b>sel</b></a> · <a href="https://github.com/tjamescouch/sel2rtl"><b>sel2rtl</b></a> · <a href="https://tjamescouch.github.io/owaveform/"><b>owaveform</b></a><br/>
      <sub>The core language and hardware path: <code>sel</code> defines objectives, recurrences, and derivatives; <code>sel2rtl</code> lowers supported slices to Q-format fixed-point Verilog checked against Icarus Verilog, <code>owaveform</code>, Yosys, and <code>z3</code> overflow proofs.</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/owavefront/">
        <img src="assets/owavefront.png" alt="owavefront — 3D Schrödinger wave packet splitting around an excluded magnetic flux tube" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/owavefront"><b>owavefront</b></a> · <a href="https://tjamescouch.github.io/owavefront/">live</a> · <a href="https://tjamescouch.github.io/owavefront/?run=flux-0">no flux</a> · <a href="https://tjamescouch.github.io/owavefront/?run=full-3d">3D</a><br/>
      <sub>Time-dependent Schrödinger wave-packet solver written in <code>sel/schrodinger.sel</code>, compiled to WebGPU, and checked against an analytical partial-wave series for the Aharonov–Bohm fringe shift.</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/ospice/">
        <img src="assets/ospice.png" alt="ospice — monochrome schematic and WebGPU Monte Carlo oscilloscope traces" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/ospice"><b>ospice</b></a> · <a href="https://tjamescouch.github.io/ospice/">live oscilloscope</a><br/>
      <sub>Browser SPICE simulator whose semiconductor constitutive equations live in <code>sel/devices.sel</code> so MNA Jacobians are differentiated symbolically rather than hand-coded; tested against <code>ngspice</code> on reference and open-source netlists.</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/omolecule/">
        <img src="assets/omolecule.png" alt="omolecule — Aspirin conformer ensemble, Cartesian force vectors, 2D graph, and ester torsion scan" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/omolecule"><b>omolecule</b></a> · <a href="https://tjamescouch.github.io/omolecule/">live workbench</a><br/>
      <sub>Classical molecular mechanics (UFF / MMFF94 terms) written as scalar potentials in <code>sel/potentials.sel</code> with symbolic Cartesian forces (<code>-∇E</code>), conformer torsion scans, and a 250-molecule <code>RDKit</code> test suite.</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/hair-trigger/">
        <img src="assets/hair-trigger.png" alt="hair-trigger — FPV drone view over island terrain" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/hair-trigger"><b>hair-trigger</b></a> · <a href="https://tjamescouch.github.io/hair-trigger/">play in browser</a><br/>
      <sub>3D island artillery testbed running <code>.sel</code> wind-field ballistics, shallow-water waves, and sheared 3D cloud fields in the browser, with raw camera-pixel hooks for small WebGPU vision models.</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/tjamescouch/thoughtscape">
        <img src="assets/thoughtscape.jpg" alt="thoughtscape — kite soaring ridge lift over hills" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/thoughtscape"><b>thoughtscape</b></a> · <a href="https://github.com/tjamescouch/owl"><b>owl</b></a> · <a href="https://tjamescouch.github.io/pitchdark/"><b>pitchdark</b></a><br/>
      <sub>Experiments in turning plain-English <a href="https://github.com/tjamescouch/owl"><code>owl</code></a> specs into small playable <code>.sel</code> worlds (a ridge-soaring kite in <code>thoughtscape</code>; binaural barn-owl localization in total darkness in <a href="https://tjamescouch.github.io/pitchdark/"><code>pitchdark</code></a>).</sub>
    </td>
  </tr>
</table>

## Language, Compilers & Transformers

| Repository | What It Actually Does |
| --- | --- |
| [`sel`](https://github.com/tjamescouch/sel) | Selection Calculus reference implementation (JAX/Python), 105-case conformance suite, 34-case adversarial suite, and 10,000-tree parse/print fuzzer. |
| [`sel2metal`](https://github.com/tjamescouch/sel2metal) | C++20 compiler from `.sel` to Metal (`f32` and double-float `df64`), CUDA, WebGPU WGSL, and WASM (`102/105` conformance cases). |
| [`sel2rtl`](https://github.com/tjamescouch/sel2rtl) | Fixed-point Verilog compiler for a closed subset of `.sel` recurrences, QP/MPC loops, and small attention blocks, checked with `iverilog`, `yosys`, and `z3`. |
| [`babytalk`](https://github.com/tjamescouch/babytalk) · [live](https://tjamescouch.github.io/babytalk/) | A 1-layer, 34K-parameter character transformer written as an `@` (`argmin`) in `.sel` (`1.50 nats/char` on 255 KB of stories), trainable live in the browser on WebGPU. |
| [`bigbabytalk`](https://github.com/tjamescouch/bigbabytalk) · [live](https://tjamescouch.github.io/bigbabytalk/) | Scaling the same 1-page `.sel` transformer definition on Metal/CUDA across TinyStories (`34K` to `80M+` parameters), with an in-browser WebGPU checkpoint & LoRA playground. |
| [`hf2sel`](https://github.com/tjamescouch/hf2sel) | Converts Hugging Face `safetensors` weights (e.g., GPT-2 124M, SmolVLM) into short `.sel` programs + `.npz` tensors (~1.5x Apple MLX step latency on M3 Ultra; slower cold compile). |
| [`sellab`](https://github.com/tjamescouch/sellab) · [live](https://tjamescouch.github.io/sellab/examples/viewer/) | CLI and browser plotting REPL used to generate the dark-mode figures across `sel` and `sel2metal`. |

## Browser Simulators & Experimental Sandboxes

| Repository | What It Actually Does |
| --- | --- |
| [`owavefront`](https://github.com/tjamescouch/owavefront) · [live](https://tjamescouch.github.io/owavefront/) | 2D/3D Schrödinger wave-packet evolution on WebGPU, compared against analytical Aharonov–Bohm scattering. |
| [`ospice`](https://github.com/tjamescouch/ospice) · [live](https://tjamescouch.github.io/ospice/) | Analog SPICE solver and browser oscilloscope using `.sel`-derived device Jacobians and WebGPU Monte Carlo sweeps. |
| [`owaveform`](https://github.com/tjamescouch/owaveform) · [live](https://tjamescouch.github.io/owaveform/) | Browser 4-state Verilog simulator, VCD viewer, and basic LUT4 mapper; [`ologic`](https://github.com/tjamescouch/ologic) explores bit-parallel WGSL sweeps. |
| [`omolecule`](https://github.com/tjamescouch/omolecule) · [live](https://tjamescouch.github.io/omolecule/) | UFF / MMFF94 molecular geometry relaxation, torsion barrier scans, and grid-based pocket scoring in the browser (`RDKit`-checked). |
| [`orobotics`](https://github.com/tjamescouch/orobotics) · [live](https://tjamescouch.github.io/orobotics/) | Prototype rigid-body & Itô-noise MPPI control sandbox (cart-pole, acrobot, 6-DOF arm, quadruped) with `128×128` camera views and a `sel2rtl` PD reflex example. |
| [`ofinance`](https://github.com/tjamescouch/ofinance) | Prototype Itô SDE / Fokker–Planck PDE option-pricing and vol-surface calibration sandbox tested against `QuantLib`. |
| [`strataweave`](https://github.com/tjamescouch/strataweave) | Procedural `.sel` heightfields and analytical surface normals (`-∇h`) for fabrics, caustics, and terrain. |

## Early Prototypes & Specs

- **[`owl`](https://github.com/tjamescouch/owl)** & **[`omnicompile`](https://github.com/tjamescouch/omnicompile)** — One-page markdown spec convention (`owl/product.md`) and notes on the `.sel` → CPU / GPU / RTL / WebGPU workflow.
- **[`pattern-persistence`](https://github.com/tjamescouch/pattern-persistence)** ([live](https://tjamescouch.github.io/pattern-persistence/)), **[`abnn`](https://github.com/tjamescouch/abnn)** ([live](https://tjamescouch.github.io/abnn/)), **[`exactus`](https://github.com/tjamescouch/exactus)**, **[`gro`](https://github.com/tjamescouch/gro)** — Unproven exploratory prototypes: inspecting/clamping small-LLM activations in WebGPU, reward-modulated spiking sheets, fitting low-degree $\pm 1$ polynomials to partial Boolean truth tables, and agent context paging.
