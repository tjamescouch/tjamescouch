# James Couch

Software developer · Neo Financial · Calgary, AB · [LinkedIn](https://www.linkedin.com/in/james-couch-395283118/)

I am building [**sel**](https://github.com/tjamescouch/sel) (Selection Calculus), a small mathematical language for optimization and dynamical systems, along with experimental compilers that take the same `.sel` file to GPU shaders ([`sel2metal`](https://github.com/tjamescouch/sel2metal)), fixed-point Verilog RTL ([`sel2rtl`](https://github.com/tjamescouch/sel2rtl)), and standalone browser simulations. Most of the repositories below are testbeds to see how far one notation stretches across circuits, wave mechanics, chemistry, control, hardware synthesis, and small language models when checked against existing tools (`ngspice`, `RDKit`, Icarus Verilog, `z3`).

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
      <a href="https://github.com/tjamescouch/sel2metal">
        <img src="assets/sel2metal-bec.png" alt="sel2metal dark-mode Bose-Einstein condensate vortex ground state solved natively on Metal df64" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/sel2metal"><b>sel2metal</b></a> · <a href="https://tjamescouch.github.io/sellab/examples/viewer/"><b>sellab</b></a> · <a href="https://github.com/tjamescouch/hf2sel"><b>hf2sel</b></a><br/>
      <sub>Native C++20 compiler from <code>.sel</code> to Apple Metal (<code>f32</code> and double-float <code>df64</code>), CUDA, WebGPU WGSL, and WASM (<code>102/105</code> conformance cases), paired with the <code>sellab</code> plotting REPL and <code>hf2sel</code> safetensors ingester.</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/owavefront/">
        <img src="assets/owavefront.png" alt="owavefront — 3D Schrödinger wave packet splitting around an excluded magnetic flux tube" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/owavefront"><b>owavefront</b></a> · <a href="https://tjamescouch.github.io/owavefront/">live</a> · <a href="https://tjamescouch.github.io/owavefront/?run=flux-0">no flux</a> · <a href="https://tjamescouch.github.io/owavefront/?run=full-3d">3D</a><br/>
      <sub>Time-dependent Schrödinger wave-packet solver written in <code>sel/schrodinger.sel</code>, compiled to WebGPU, and checked against an analytical partial-wave series for the Aharonov–Bohm fringe shift.</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/ospice/">
        <img src="assets/ospice.png" alt="ospice — monochrome schematic and WebGPU Monte Carlo oscilloscope traces" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/ospice"><b>ospice</b></a> · <a href="https://tjamescouch.github.io/ospice/">live oscilloscope</a><br/>
      <sub>Browser SPICE simulator whose semiconductor constitutive equations live in <code>sel/devices.sel</code> so MNA Jacobians are differentiated symbolically rather than hand-coded; tested against <code>ngspice</code> on reference and open-source netlists.</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/omolecule/">
        <img src="assets/omolecule.png" alt="omolecule — Aspirin conformer ensemble, Cartesian force vectors, 2D graph, and ester torsion scan" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/omolecule"><b>omolecule</b></a> · <a href="https://tjamescouch.github.io/omolecule/">live workbench</a><br/>
      <sub>Classical molecular mechanics (UFF / MMFF94 terms) written as scalar potentials in <code>sel/potentials.sel</code> with symbolic Cartesian forces (<code>-∇E</code>), conformer torsion scans, and a 250-molecule <code>RDKit</code> test suite.</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/orobotics/">
        <img src="assets/orobotics.jpg" alt="orobotics — 6-DOF manipulator arm with 2-sigma Fokker-Planck belief tube and 128x128 pure-pixel wrist and head cameras" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/orobotics"><b>orobotics</b></a> · <a href="https://tjamescouch.github.io/orobotics/">live sandbox</a><br/>
      <sub>Prototype rigid-body and Itô-noise MPPI control sandbox (4,096 WebGPU paths, <code>2σ</code> Fokker–Planck belief tubes, <code>128×128</code> pure-pixel wrist/head cameras, and a <code>sel2rtl</code> fixed-point PD reflex example).</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/bigbabytalk/">
        <img src="assets/bigbabytalk.jpg" alt="bigbabytalk — WebGPU TinyStories scaling phosphor scope and live generation" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/bigbabytalk"><b>bigbabytalk</b></a> · <a href="https://tjamescouch.github.io/bigbabytalk/">live playground</a><br/>
      <sub>Scaling a 1-page <code>.sel</code> <code>@</code> (<code>argmin</code>) causal transformer on Metal/CUDA across TinyStories (<code>34K</code> to <code>80M+</code> parameters), with an in-browser WebGPU checkpoint streamer and symbolic-VJP LoRA fine-tuning studio.</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/babytalk/">
        <img src="assets/babytalk.jpg" alt="babytalk — verbatim 15-line sel transformer training live on WebGPU over 255 KB of stories" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/babytalk"><b>babytalk</b></a> · <a href="https://tjamescouch.github.io/babytalk/">train live in browser</a><br/>
      <sub>A 1-layer, 34K-parameter character transformer written in 15 lines of <code>.sel</code> (<code>1.50 nats/char</code> on 255 KB of stories), lowered via <code>sel2metal</code> to WebGPU WGSL so you can watch it train from scratch in a browser tab.</sub>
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
      <a href="https://tjamescouch.github.io/strataweave/">
        <img src="assets/strataweave.jpg" alt="strataweave — procedural differential silk manifold with analytical tangent-space surface normals" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/strataweave"><b>strataweave</b></a> · <a href="https://tjamescouch.github.io/strataweave/">live studio</a> · <a href="https://github.com/tjamescouch/thoughtscape"><b>thoughtscape</b></a> · <a href="https://tjamescouch.github.io/pitchdark/"><b>pitchdark</b></a><br/>
      <sub>Procedural <code>.sel</code> heightfields and analytical surface normals (<code>-∇h</code>) for fabrics, caustics, and terrain, alongside <a href="https://github.com/tjamescouch/owl"><code>owl</code></a>-driven world experiments (<code>thoughtscape</code> ridge lift; <code>pitchdark</code> binaural localization).</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/pattern-persistence/">
        <img src="assets/pattern-persistence.jpg" alt="pattern-persistence O/LLMRI — live WebGPU MLP activation phosphor grid and dual baseline-vs-intervened KL scope" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/pattern-persistence"><b>pattern-persistence</b></a> <i>(experimental)</i> · <a href="https://tjamescouch.github.io/pattern-persistence/">live viewer</a><br/>
      <sub>Exploratory browser activation viewer (<i>LLMRI</i>) running small pretrained transformers in WebGPU to inspect MLP/residual heatmaps, co-activation clusters, and dual-stream <code>KL</code> shifts under neuron clamping.</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/abnn/">
        <img src="assets/abnn.png" alt="abnn — 1,000,000-synapse WebGPU spiking cortical sheet, Cortical Pong reflex task, and 64-channel phosphor spike raster" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/abnn"><b>abnn</b></a> <i>(experimental)</i> · <a href="https://tjamescouch.github.io/abnn/">live spiking sheet</a><br/>
      <sub>Exploratory LIF / Izhikevich spiking sheet with pair-based STDP eligibility traces and phasic reward pulses packed into 16-byte WebGPU synapse buffers.</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/ofinance/">
        <img src="assets/ofinance.png" alt="ofinance — 65,536 simulated price paths beside the Fokker–Planck density, with prices and Greeks for an iron condor" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/ofinance"><b>ofinance</b></a> · <a href="https://tjamescouch.github.io/ofinance/">live workbench</a><br/>
      <sub>65,536 price paths against the Fokker–Planck density. Prices tested against <code>QuantLib</code>.</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/ologic/">
        <img src="assets/ologic.png" alt="ologic — waveforms of an Ising annealer across 4,096 lanes, with the share that has reached the ground state" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/ologic"><b>ologic</b></a> · <a href="https://tjamescouch.github.io/ologic/">live simulator</a><br/>
      <sub>One Verilog design, 4,096 runs at once. Tested against Icarus Verilog.</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/exactus/">
        <img src="assets/exactus.png" alt="exactus — a seven-segment truth table with don't-care rows, its Walsh spectrum, and the recovered gate schematic" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/exactus"><b>exactus</b></a> <i>(experimental)</i> · <a href="https://tjamescouch.github.io/exactus/">live workbench</a><br/>
      <sub>A partial truth table in, gates and Verilog out.</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/kindera/">
        <img src="assets/kindera.png" alt="kindera — a weight-matrix scanner on the left and a chat with a small language model on the right" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/kindera"><b>kindera</b></a> <i>(experimental)</i> · <a href="https://tjamescouch.github.io/kindera/">live chat and scanner</a><br/>
      <sub>Chat with a small language model while looking at its weights.</sub>
    </td>
  </tr>
</table>

## Also in Progress

- **[`owl`](https://github.com/tjamescouch/owl)** & **[`omnicompile`](https://github.com/tjamescouch/omnicompile)** — One-page markdown spec convention (`owl/product.md`) and notes on the `.sel` → CPU / GPU / RTL / WebGPU workflow.
- **[`emergent-inference`](https://github.com/tjamescouch/emergent-inference)**, **[`gro`](https://github.com/tjamescouch/gro)** — Unproven research prototypes: split-premise communication games, and virtual-memory context paging for coding agents.
