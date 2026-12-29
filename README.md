# James Couch

Senior Software Developer at Neo Financial · Calgary, AB · [LinkedIn](https://www.linkedin.com/in/james-couch-395283118/)

I build [**sel**](https://github.com/tjamescouch/sel) (Selection Calculus) and its compilers so a numerical solver, transformer, shader, or hardware controller only has to be written once. Write an objective, PDE, or recurrence in `.sel`, differentiate it symbolically, and compile the same file to Apple Metal, NVIDIA CUDA, WebGPU, JavaScript, Python, or Q-format fixed-point Verilog RTL — checked across backends by differential tests.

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
      <a href="https://github.com/tjamescouch/owaveform"><b>owaveform</b></a> &amp; <a href="https://github.com/tjamescouch/sel2rtl"><b>sel2rtl</b></a> · <a href="https://tjamescouch.github.io/owaveform/">open simulator</a><br/>
      <sub>Browser-native 4-state Verilog / SystemVerilog simulator and LUT4 / ECP5 synthesizer, checked bit-for-bit against Icarus Verilog 13.0 and Yosys.</sub>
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
| [`omolecule`](https://github.com/tjamescouch/omolecule) | Differentiable molecular mechanics simulator, WebGPU conformer ensemble solver, and ligand-pocket workbench driven by symbolic `.sel` potentials. |
| [`owavefront`](https://github.com/tjamescouch/owavefront) | 3D time-dependent Schrödinger solver in `.sel`, checked against an independent partial-wave solution. |
| [`ospice`](https://github.com/tjamescouch/ospice) | Analog SPICE circuit simulator, phosphor CRT oscilloscope, `.optimize` sizer, and mixed-signal Verilog bridge driven by symbolic `.sel` Jacobians. |
| [`hair-trigger`](https://github.com/tjamescouch/hair-trigger) | First-person island strategy game with 3D `.sel` ballistics, shallow-water PDEs, 3D wind-sheared cloud tensors, and concurrent WebGPU VLM play. |
| [`owaveform`](https://github.com/tjamescouch/owaveform) | Verilog / SystemVerilog simulator, waveform viewer, and LUT4 synthesizer in a single browser tab. |
| [`thoughtscape`](https://github.com/tjamescouch/thoughtscape) | Game engine lowering plain-English [`owl`](https://github.com/tjamescouch/owl) world descriptions into running `.sel` terrain, 3D wind, and cloud fields. |
| [`pitchdark`](https://github.com/tjamescouch/pitchdark) | Desktop and WebXR barn-owl acoustic localization game studying asymmetric vertical ear cues in total darkness. |
| [`hf2sel`](https://github.com/tjamescouch/hf2sel) | Zero-PyTorch Hugging Face `safetensors` ingester emitting canonical `.sel` LLM / VLM definitions and aligned weights. |

## Selection Calculus & Compilers

| Repository | Description |
| --- | --- |
| [`sel`](https://github.com/tjamescouch/sel) | Language for optimization and dynamical programs with exact symbolic differentiation and recurrences. |
| [`sel2metal`](https://github.com/tjamescouch/sel2metal) | Compiles `.sel` to Apple Metal, NVIDIA CUDA, WebGPU (WGSL), WebGL2 GLSL, C++, JavaScript, and Python. |
| [`sel2rtl`](https://github.com/tjamescouch/sel2rtl) | Lowers `.sel` recurrences, controllers, and attention blocks into Q-format fixed-point Verilog RTL. |
| [`sellab`](https://github.com/tjamescouch/sellab) | REPL and plotting environment for `.sel` equations, gradients, and trajectories. |
| [`strataweave`](https://github.com/tjamescouch/strataweave) | Pure-`.sel` procedural surfaces, analytical bump normals, and terrain across Metal, WebGPU, JS, and Python. |
| [`bigbabytalk`](https://github.com/tjamescouch/bigbabytalk) / [`babytalk`](https://github.com/tjamescouch/babytalk) | Transformer language models (85M to 1.61B) written and trained directly in `.sel` without PyTorch. |
| [`emergent-inference`](https://github.com/tjamescouch/emergent-inference) | Pure-`.sel` BPE training and multi-agent game-theory evaluation harness. |

## Specification & Agent Runtime

| Repository | Description |
| --- | --- |
| [`owl`](https://github.com/tjamescouch/owl) | Plain-language declarative specification format (`owl/product.md`) for agentic software construction. |
| [`gro`](https://github.com/tjamescouch/gro) | Experimental coding-agent runtime studying virtual-memory context paging and inline control markers. |
