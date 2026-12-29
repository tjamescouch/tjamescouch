# James Couch

Senior Software Developer at Neo Financial · Calgary, AB · [LinkedIn](https://www.linkedin.com/in/james-couch-395283118/)

I build [**sel**](https://github.com/tjamescouch/sel) (Selection Calculus) and its [**omnicompilation**](https://github.com/tjamescouch/omnicompile) toolchain (*state the math once; compile to every silicon; fuzz differentially; prove formally*). Specify a system declaratively in [`owl`](https://github.com/tjamescouch/owl), write its objective, PDE, or recurrence once in `.sel`, differentiate it symbolically, and lower the same syntax tree across Apple Metal, NVIDIA CUDA, WebGPU, JavaScript, Python, and `z3`-proved Q-format fixed-point Verilog RTL.

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/omolecule/">
        <img src="assets/omolecule.png" alt="omolecule — 3D Boltzmann conformer cloud, symbolic Cartesian forces, ARIA 2D chemical graph, and ester torsion scope" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/omolecule"><b>omolecule</b></a> · <a href="https://tjamescouch.github.io/omolecule/">open molecular workbench</a><br/>
      <sub>Browser-native differentiable molecular mechanics, WebGPU conformer ensembles, and ligand-pocket relaxation driven by symbolic Cartesian forces (<code>-∇E</code>) in <code>sel/potentials.sel</code>, held against <code>RDKit</code> MMFF94 / UFF in CI.</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/owavefront/">
        <img src="assets/owavefront.png" alt="owavefront — 3D Schrödinger wave packet splitting around an excluded magnetic flux tube" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/owavefront"><b>owavefront</b></a> · <a href="https://tjamescouch.github.io/owavefront/">watch live</a> · <a href="https://tjamescouch.github.io/owavefront/?run=flux-0">no flux</a> · <a href="https://tjamescouch.github.io/owavefront/?run=full-3d">full 3D</a><br/>
      <sub>3D time-dependent Schrödinger solver in <code>sel/schrodinger.sel</code>, compiled to WebGPU by <code>sel2metal</code> and drawn as an inverse-CDF point cloud on black. Shows the Aharonov–Bohm fringe shift around an excluded flux tube.</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/ospice/">
        <img src="assets/ospice.png" alt="ospice — monochrome IEEE schematic and 2,048-circuit WebGPU Monte Carlo phosphor oscilloscope traces" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/ospice"><b>ospice</b></a> · <a href="https://tjamescouch.github.io/ospice/">open oscilloscope</a><br/>
      <sub>Browser-native analog SPICE simulator and phosphor CRT oscilloscope driven by symbolic semiconductor Jacobians in <code>sel/devices.sel</code>, with point-to-probe schematics, <code>.optimize</code> sizing, WebGPU Monte Carlo, and 250-deck <code>ngspice</code> CI verification.</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/hair-trigger/">
        <img src="assets/hair-trigger.png" alt="hair-trigger — live browser view from an FPV recon drone over snow terrain and monochrome HUD" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/hair-trigger"><b>hair-trigger</b></a> · <a href="https://tjamescouch.github.io/hair-trigger/">play in browser</a><br/>
      <sub>Two island bases trading ballistic salvos from first-person ground level and VR recon drones against concurrent WebGPU vision-language models, over 3D <code>.sel</code> ballistics, shallow-water ocean currents, and wind-sheared 3D cloud tensors.</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/owaveform/">
        <img src="assets/owaveform-cpu.png" alt="owaveform simulating an unmodified single-cycle Harvard CPU matching Icarus Verilog" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/owaveform"><b>owaveform</b></a> · <a href="https://github.com/tjamescouch/ologic"><b>ologic</b></a> · <a href="https://github.com/tjamescouch/sel2rtl"><b>sel2rtl</b></a> · <a href="https://tjamescouch.github.io/owaveform/">open simulator</a><br/>
      <sub>Browser-native 4-state Verilog / SystemVerilog simulator, 65,536-lane WebGPU bit-parallel GPGPU sweep engine (<code>ologic</code>), and <code>z3</code>-proved Q-format LUT4 / ECP5 synthesizer, checked bit-for-bit against Icarus Verilog and Yosys.</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/tjamescouch/thoughtscape">
        <img src="assets/thoughtscape.jpg" alt="thoughtscape — kite soaring ridge lift with 3D wind streamers and cloud bands compiled from an owl spec into sel" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/thoughtscape"><b>thoughtscape</b></a> · <a href="https://github.com/tjamescouch/owl"><b>owl</b></a> · <a href="https://tjamescouch.github.io/pitchdark/"><b>pitchdark</b></a><br/>
      <sub>Plain-language game engine where <a href="https://github.com/tjamescouch/owl"><code>owl</code></a> specs become running <code>.sel</code> heightmaps, 3D ridge-lift wind fields, and cloud bands — alongside <a href="https://github.com/tjamescouch/pitchdark"><code>pitchdark</code></a>, a desktop/VR barn-owl acoustic localization experiment.</sub>
    </td>
  </tr>
</table>

## Solvers, Instruments & Worlds

| Repository | Description |
| --- | --- |
| [`omolecule`](https://github.com/tjamescouch/omolecule) | Differentiable molecular mechanics simulator, WebGPU conformer ensemble solver, and ligand-pocket workbench driven by symbolic `.sel` potentials (`RDKit`-verified). |
| [`orobotics`](https://github.com/tjamescouch/orobotics) | Differentiable articulated dynamics, pure-pixel VLA cameras, Itô `2σ` belief-tube WebGPU MPPI control, WebXR hand-plane teleop, and `sel2rtl` Verilog motor reflexes. |
| [`ofinance`](https://github.com/tjamescouch/ofinance) | Symbolic Itô SDE, pathwise/Malliavin Greeks, 65,536-path WebGPU Monte Carlo, and Fokker–Planck PDE stochastic calculus workbench (`QuantLib`-verified). |
| [`owavefront`](https://github.com/tjamescouch/owavefront) | 3D time-dependent Schrödinger solver in `.sel`, checked against an independent partial-wave solution. |
| [`ospice`](https://github.com/tjamescouch/ospice) | Analog SPICE circuit simulator, phosphor CRT oscilloscope, `.optimize` sizer, and mixed-signal Verilog bridge driven by symbolic `.sel` Jacobians (`ngspice`-verified). |
| [`owaveform`](https://github.com/tjamescouch/owaveform) / [`ologic`](https://github.com/tjamescouch/ologic) | Browser-native Verilog simulator, LUT4 synthesizer, and 65,536-lane WebGPU WGSL bit-parallel GPGPU logic & fault-sweep engine (`iverilog`-verified). |
| [`hair-trigger`](https://github.com/tjamescouch/hair-trigger) | First-person island strategy game with 3D `.sel` ballistics, shallow-water PDEs, 3D wind-sheared cloud tensors, and concurrent pure-pixel WebGPU VLM play. |
| [`thoughtscape`](https://github.com/tjamescouch/thoughtscape) | Game engine lowering plain-English [`owl`](https://github.com/tjamescouch/owl) world descriptions into running `.sel` terrain, 3D wind, and cloud fields. |
| [`pitchdark`](https://github.com/tjamescouch/pitchdark) | Desktop and WebXR barn-owl acoustic localization game studying asymmetric vertical ear cues in total darkness. |
| [`hf2sel`](https://github.com/tjamescouch/hf2sel) | Zero-PyTorch Hugging Face `safetensors` ingester emitting canonical `.sel` LLM / VLM definitions and aligned weights. |

## Selection Calculus, Compilers & Experimental Archives

| Repository | Description |
| --- | --- |
| [`sel`](https://github.com/tjamescouch/sel) | Language for optimization and dynamical programs with exact symbolic differentiation, recurrences, and 10,000-tree AST round-trip fuzzing. |
| [`sel2metal`](https://github.com/tjamescouch/sel2metal) | Native C++20 compiler lowering `.sel` to Apple Metal (`f32` & `df64`), NVIDIA CUDA, WebGPU (WGSL), C++, JavaScript, and Python. |
| [`sel2rtl`](https://github.com/tjamescouch/sel2rtl) | Closed compiler lowering `.sel` recurrences, controllers, and attention blocks into `yosys` + `z3`-proved Q-format fixed-point Verilog RTL. |
| [`sellab`](https://github.com/tjamescouch/sellab) | Interactive browser and CLI REPL and dark-mode plotting laboratory for `.sel` equations, gradients, and trajectories. |
| [`strataweave`](https://github.com/tjamescouch/strataweave) | Pure-`.sel` procedural surfaces, analytical bump normals, caustics, and terrain across Metal, WebGPU, WebGL2, JS, and Python. |
| [`bigbabytalk`](https://github.com/tjamescouch/bigbabytalk) / [`babytalk`](https://github.com/tjamescouch/babytalk) | Transformer language models (character-level to 1.61B) written and trained directly as `@` (`argmin`) selections in `.sel` without PyTorch. |
| [`emergent-inference`](https://github.com/tjamescouch/emergent-inference) | Pure-`.sel` BPE training and multi-agent game-theory deductive inference harness. |
| [`abnn`](https://github.com/tjamescouch/abnn) · [`pattern-persistence`](https://github.com/tjamescouch/pattern-persistence) · [`exactus`](https://github.com/tjamescouch/exactus) | *[Experimental]* Million-synapse WebGPU STDP spiking arena (`abnn`), real-time LLM activation viewer & causal steering (`pattern-persistence`), and $\pm 1$ Walsh-polynomial truth-table-to-Verilog recovery (`exactus`). |

## Doctrine, Specification & Agent Runtime

| Repository | Description |
| --- | --- |
| [`omnicompile`](https://github.com/tjamescouch/omnicompile) | Five-stage engineering doctrine (*Compile once, govern everywhere*): `owl` spec -> float64 CPU & differential fuzzing -> Metal/CUDA GPU -> `z3`-proved Verilog RTL -> zero-backend WebGPU browser instruments. |
| [`owl`](https://github.com/tjamescouch/owl) | One-page plain-language declarative specification format (`owl/product.md`) for agentic software construction. |
| [`gro`](https://github.com/tjamescouch/gro) | Experimental coding-agent runtime studying virtual-memory context paging and inline control markers. |
