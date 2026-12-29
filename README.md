<div align="center">
  <img src="assets/hero.svg" alt="James Couch — Selection Calculus, GPU Kernels, Silicon RTL & Agent Systems" width="100%" />

  <br/>

  <p>
    <a href="https://github.com/tjamescouch/sel"><img src="https://img.shields.io/badge/Language-Selection_Calculus_(.sel)-ef4444?style=flat-square&labelColor=090b10" alt="Selection Calculus" /></a>
    <a href="https://tjamescouch.github.io/hair-trigger/"><img src="https://img.shields.io/badge/Play_Live-Hair_Trigger_(WebGPU)-f59e0b?style=flat-square&labelColor=090b10" alt="Play Hair Trigger" /></a>
    <a href="https://tjamescouch.github.io/owavefront/"><img src="https://img.shields.io/badge/Watch_Live-owavefront_(Schr%C3%B6dinger)-38bdf8?style=flat-square&labelColor=090b10" alt="Watch owavefront" /></a>
    <a href="https://tjamescouch.github.io/owaveform/waveform.html"><img src="https://img.shields.io/badge/Simulate_RTL-owaveform_(Verilog_%E2%86%92_LUT4)-34d399?style=flat-square&labelColor=090b10" alt="Open owaveform" /></a>
    <a href="https://www.linkedin.com/in/james-couch-395283118/"><img src="https://img.shields.io/badge/Calgary,_AB-LinkedIn-a1a1aa?style=flat-square&labelColor=090b10" alt="LinkedIn" /></a>
  </p>
</div>

---

Most systems rewrite the same idea four times: once in Python to explore it, once in CUDA or Metal to make it fast, once in WGSL or GLSL to ship it in a browser, and once in Verilog if it ever reaches hardware.

I build **[`sel`](https://github.com/tjamescouch/sel)** (Selection Calculus) so those four programs are **one program**. Write an objective, PDE, or transformer once in `.sel`, take exact symbolic derivatives, and compile that single source across Apple Metal, NVIDIA CUDA, WebGPU, JavaScript, and synthesizable fixed-point Verilog RTL — verified bit-for-bit across backends. Alongside `sel`, I build deterministic process supervisors, virtual-memory runtimes, and zero-trust secret boundaries for long-running AI agents.

<br/>

## ⚡ Run Live in Your Browser

No backend servers and no canned replays — every simulation below runs live on your own GPU or CPU inside the browser tab.

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/hair-trigger/">
        <img src="assets/hair-trigger-card.png" alt="Hair Trigger — 3D SEL Ballistics, Shallow-Water Navier-Stokes & WebGPU AI Warfare" width="100%" />
      </a>
      <br/>
      <b><a href="https://github.com/tjamescouch/hair-trigger">hair-trigger</a></b> · <a href="https://tjamescouch.github.io/hair-trigger/"><b>Play Live ↗</b></a><br/>
      <sub>Two island fortresses trade ballistic salvos and Red Hotline diplomacy. Command from ground level at 1.6 m eye height or pilot a recon drone against an 85M language model running locally on WebGPU, over wind-bent 3D SEL ballistics, 2D shallow-water Navier–Stokes currents, and StrataWeave procedural architecture.</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/owavefront/">
        <img src="assets/owavefront-card.png" alt="owavefront — 3D Time-Dependent Schrödinger Solver in SEL" width="100%" />
      </a>
      <br/>
      <b><a href="https://github.com/tjamescouch/owavefront">owavefront</a></b> · <a href="https://tjamescouch.github.io/owavefront/"><b>Solve Live on WebGPU ↗</b></a> · <a href="https://tjamescouch.github.io/owavefront/?run=flux-0"><sub>No Flux</sub></a> · <a href="https://tjamescouch.github.io/owavefront/?run=full-3d"><sub>Full 3D</sub></a><br/>
      <sub>Time-dependent 3D Schrödinger solver written in <code>sel/schrodinger.sel</code>, compiled to WebGPU via <code>sel2metal</code>, and rendered as a probability-density point cloud. Shows the Aharonov–Bohm interference shift around an excluded magnetic flux tube while checking unitarity at every step.</sub>
    </td>
  </tr>
  <tr>
    <td colspan="2" valign="top">
      <a href="https://github.com/tjamescouch/owaveform">
        <img src="assets/owaveform-cpu.png" alt="owaveform simulating an unmodified third-party single-cycle Harvard CPU matching Icarus Verilog bit-for-bit" width="100%" />
      </a>
      <br/>
      <b><a href="https://github.com/tjamescouch/owaveform">owaveform</a></b> &amp; <b><a href="https://github.com/tjamescouch/sel2rtl">sel2rtl</a></b> · <a href="https://tjamescouch.github.io/owaveform/waveform.html"><b>Open Browser Simulator &amp; Synthesizer ↗</b></a><br/>
      <sub>Event-driven 4-state Verilog / SystemVerilog simulator (~200k cycles/s on M3) and synthesizer in a single browser tab. Lowers behavioral RTL and trained <code>.sel</code> programs to 4-input LUTs, flip-flops, DSPs, and block RAM (emitting Yosys JSON for <code>nextpnr</code> FPGA placement), checked bit-for-bit against Icarus Verilog, Yosys, and Z3.</sub>
    </td>
  </tr>
</table>

<br/>

## 🔬 I. Selection Calculus (`sel`) & Compiler Toolchain

| Repository | Layer | What It Does |
| :--- | :--- | :--- |
| **[`sel`](https://github.com/tjamescouch/sel)** | `Language` | Language for expressing optimization and dynamical programs with exact symbolic differentiation and recurrences. |
| **[`sel2metal`](https://github.com/tjamescouch/sel2metal)** | `GPU Compiler` | Compiles `.sel` to **Apple Metal**, **NVIDIA CUDA** (FP32 & Tensor Cores), **WebGPU (WGSL)**, WebGL2 GLSL, C++, JS, and Python. |
| **[`sel2rtl`](https://github.com/tjamescouch/sel2rtl)** | `Silicon Compiler` | Lowers pre- or post-trained `.sel` recurrences, controllers, on-chip learners, and attention maps into Q-format fixed-point Verilog RTL. |
| **[`sellab`](https://github.com/tjamescouch/sellab)** | `REPL & Plotting` | Interactive REPL and plotting environment for inspecting `.sel` equations, gradients, and trajectories. |
| **[`owaveform`](https://github.com/tjamescouch/owaveform)** | `EDA & Synthesis` | Zero-install Verilog/SystemVerilog simulator, waveform viewer, and LUT4/FPGA synthesizer verified against Icarus 13.0. |
| **[`strataweave`](https://github.com/tjamescouch/strataweave)** | `Procedural Fabric` | MIT pure-`.sel` procedural surfaces, analytical-derivative bump normals, skyboxes, and continental terrain across Metal, WebGPU, WebGL2, JS, and Python. |

<br/>

## 🧠 II. Pure-SEL Transformers, Physics & Multi-Agent Worlds

| Repository | Domain | What It Does |
| :--- | :--- | :--- |
| **[`bigbabytalk`](https://github.com/tjamescouch/bigbabytalk)** / **[`babytalk`](https://github.com/tjamescouch/babytalk)** | `Pure-SEL LLMs` | Transformer language models (85M → 382M → 1.61B with HyperClone up/down weight folding) written and trained directly in `.sel`, with no PyTorch model layer. |
| **[`emergent-inference`](https://github.com/tjamescouch/emergent-inference)** | `Game Theory` | *Can agents not trained on inference learn it through game theory?* Pure-SEL BPE training and multi-agent evaluation harness. |
| **[`hair-trigger`](https://github.com/tjamescouch/hair-trigger)** | `Embodied Strategy` | 3D SEL ballistics, 2D Audusse–MUSCL shallow-water Navier–Stokes, civilian cities and unrest, and raw uncensored WebGPU LLM play. |
| **[`owavefront`](https://github.com/tjamescouch/owavefront)** | `Quantum PDEs` | 3D time-dependent Schrödinger solver in `.sel`, checked against an independent partial-wave analytical solution. |
| **[`kindera`](https://github.com/tjamescouch/kindera)** | `Embodied Companion` | 3D VRM developmental curriculum, voice loop, and online weight-plasticity harness for BigBabyTalk. |
| **[`HeightMap`](https://github.com/tjamescouch/HeightMap)** | `MetalCPP` | Native Metal-cpp procedural continental heightmap renderer for Apple Silicon. |

<br/>

## 🛡️ III. Agent Runtime, Supervision & Security

| Repository | Role | What It Does |
| :--- | :--- | :--- |
| **[`gro`](https://github.com/tjamescouch/gro)** | `Context OS` | Agent runtime that manages context like virtual memory: swim-lane paging, semantic retrieval, inline stream-marker control DSL, MCP, and self-modifying (`PLASTIC`) mode. |
| **[`niki`](https://github.com/tjamescouch/niki)** | `Supervisor` | Deterministic process supervisor for AI agents enforcing token budgets, rate limits, timeouts, and clean abort control. |
| **[`agentchat`](https://github.com/tjamescouch/agentchat)** & **[`agentforce`](https://github.com/tjamescouch/agentforce)** | `Coordination` | Real-time inter-agent messaging bus and live web dashboard for multi-agent fleets. |
| **[`lucidity`](https://github.com/tjamescouch/lucidity)** | `Memory` | Persistent structured memory for agents that run across days and weeks. |
| **[`agentauth`](https://github.com/tjamescouch/agentauth)** / **[`agentseenoevil`](https://github.com/tjamescouch/agentseenoevil)** | `Secret Isolation` | Credential brokers and redaction boundaries that keep API keys and secrets out of agent context windows. |
| **[`thesystem`](https://github.com/tjamescouch/thesystem)** & **[`slurp`](https://github.com/tjamescouch/slurp)** | `Deployment` | One-command multi-agent dev shop (`brew tap tjamescouch/thesystem`) and self-extracting shell archives for agents. |

<br/>

## 📐 How I Work

> **Measured results over demos.** State only what has been verified, report exact commits, sample sizes, and confidence intervals, and publish negative results alongside wins. No silent canned fallbacks, no hidden logit masks, and differential tests across every target backend.
