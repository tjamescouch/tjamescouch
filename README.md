# James Couch

Software developer · Neo Financial · Calgary, AB · [LinkedIn](https://www.linkedin.com/in/james-couch-395283118/)

I'm building [**sel**](https://github.com/tjamescouch/sel) (Selection Calculus), a small language for optimization. You write down what you want chosen, much as you would on paper, and sel solves it and reports how far to trust the answer.

```math
\hat w \;=\; \arg\min_{w}\ \lVert y - Xw\rVert^2
```

```
fit = @ ||y - X ?w||^2     -- choose w to minimise the residual
fit via lbfgs              -- optional: how to solve it
```

```sh
pip install selection-calculus
```

[Language tour](https://github.com/tjamescouch/sel/blob/main/docs/tour.md) · [Cheat sheet](https://github.com/tjamescouch/sel/blob/main/CHEATSHEET.md) · [Try the plotting lab in your browser](https://tjamescouch.github.io/sellab/examples/viewer/)

The same language can also be compiled to GPU code and hardware. These projects test how far it stretches, checked against established tools where they exist.

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/owaveform/">
        <img src="assets/owaveform-cpu.png" alt="owaveform simulating a single-cycle CPU" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/sel2rtl"><b>sel2rtl</b></a> · <a href="https://github.com/tjamescouch/owaveform"><b>owaveform</b></a> · <a href="https://tjamescouch.github.io/owaveform/">open the simulator</a><br/>
      <sub>Turn a sel program into Verilog, then simulate it in your browser. Results are checked against Icarus Verilog.</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/tjamescouch/sel2metal">
        <img src="assets/sel2metal-bec.png" alt="Vortices in a rotating Bose-Einstein condensate, solved by sel2metal" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/sel2metal"><b>sel2metal</b></a><br/>
      <sub>A native compiler from sel to Metal, CUDA, WebGPU and WebAssembly. Pictured: vortices in a rotating quantum gas.</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/ospice/">
        <img src="assets/ospice.png" alt="ospice schematic and oscilloscope traces" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/ospice"><b>ospice</b></a> · <a href="https://tjamescouch.github.io/ospice/">open the oscilloscope</a><br/>
      <sub>A circuit simulator in a browser tab. The device equations are written once and sel works out the derivatives. Tested against <code>ngspice</code>.</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/owavefront/">
        <img src="assets/owavefront.png" alt="A quantum wave packet splitting around a magnetic flux tube" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/owavefront"><b>owavefront</b></a> · <a href="https://tjamescouch.github.io/owavefront/">watch it</a> · <a href="https://tjamescouch.github.io/owavefront/?run=flux-0">no flux</a> · <a href="https://tjamescouch.github.io/owavefront/?run=full-3d">3D</a><br/>
      <sub>A quantum wave splits around a magnetic field it never touches, and the field still shifts the pattern behind it.</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/omolecule/">
        <img src="assets/omolecule.png" alt="omolecule showing aspirin, its 2D graph and a torsion scan" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/omolecule"><b>omolecule</b></a> · <a href="https://tjamescouch.github.io/omolecule/">open the workbench</a><br/>
      <sub>Bend and twist molecules in the browser. You write the energy and sel derives the forces. Tested against <code>RDKit</code>.</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/babytalk/">
        <img src="assets/babytalk.jpg" alt="babytalk training a small transformer in the browser" width="100%" />
      </a>
      <br/>
      <a href="https://github.com/tjamescouch/babytalk"><b>babytalk</b></a> · <a href="https://tjamescouch.github.io/babytalk/">train it live</a><br/>
      <sub>Watch a tiny transformer learn to write stories from scratch in your browser tab.</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/tjamescouch/oleaner"><img src="assets/oleaner.png" alt="oleaner annealing a Lean 4 proof from energy 209 down to 119" width="100%" /></a><br/>
      <a href="https://github.com/tjamescouch/oleaner"><b>oleaner</b></a><br/>
      <sub>Simulated annealing over Lean 4 proofs. Every proposed cut or shared lemma is checked by the Lean kernel before it is kept.</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://tjamescouch.github.io/strataweave/"><img src="assets/strataweave.jpg" alt="strataweave procedural fabrics, water and terrain in the browser" width="100%" /></a><br/>
      <a href="https://github.com/tjamescouch/strataweave"><b>strataweave</b></a> · <a href="https://tjamescouch.github.io/strataweave/">open it</a><br/>
      <sub>Procedural fabrics, water and terrain woven from layered fields in your browser tab.</sub>
    </td>
  </tr>
</table>

## More projects

**Tools**
- [**sellab**](https://github.com/tjamescouch/sellab): interactive prompt and plotting for sel ([live](https://tjamescouch.github.io/sellab/examples/viewer/))
- [**hf2sel**](https://github.com/tjamescouch/hf2sel): turns Hugging Face models into sel programs
- [**ologic**](https://github.com/tjamescouch/ologic): one Verilog design, 4,096 runs at once ([live](https://tjamescouch.github.io/ologic/))
- [**owl**](https://github.com/tjamescouch/owl) and [**omnicompile**](https://github.com/tjamescouch/omnicompile): one-page project specs, and notes on taking sel from spec to hardware

**Simulations and worlds**
- [**ofinance**](https://github.com/tjamescouch/ofinance): option pricing from 65,536 simulated price paths, tested against `QuantLib` ([live](https://tjamescouch.github.io/ofinance/))
- [**orobotics**](https://github.com/tjamescouch/orobotics): robot-arm control under uncertainty, a prototype ([live](https://tjamescouch.github.io/orobotics/))
- [**hair-trigger**](https://github.com/tjamescouch/hair-trigger): an island artillery game with simulated wind and water ([play](https://tjamescouch.github.io/hair-trigger/))
- [**strataweave**](https://github.com/tjamescouch/strataweave): procedural fabrics, water and terrain ([live](https://tjamescouch.github.io/strataweave/))
- [**thoughtscape**](https://github.com/tjamescouch/thoughtscape) and [**pitchdark**](https://github.com/tjamescouch/pitchdark): a game engine ([fly its kite](https://tjamescouch.github.io/thoughtscape/examples/kite/)), and a world where you are an owl ([play pitchdark](https://tjamescouch.github.io/pitchdark/))
- [**babys-first-tensors**](https://github.com/tjamescouch/babys-first-tensors): a picture book about tensors, with a toy to play with on every page ([read](https://tjamescouch.github.io/babys-first-tensors/))

**Language models**
- [**bigbabytalk**](https://github.com/tjamescouch/bigbabytalk): babytalk scaled from 34K to over 80M parameters ([live](https://tjamescouch.github.io/bigbabytalk/))
- [**kindera**](https://github.com/tjamescouch/kindera) *(experimental)*: chat with a small language model while looking at its weights ([live](https://tjamescouch.github.io/kindera/))
- [**pattern-persistence**](https://github.com/tjamescouch/pattern-persistence) *(experimental)*: watch and change a model's activations as it runs ([live](https://tjamescouch.github.io/pattern-persistence/))
- [**gro**](https://github.com/tjamescouch/gro) *(experimental)*: an agent runtime that pages context like virtual memory

**Other experiments**
- [**exactus**](https://github.com/tjamescouch/exactus) *(experimental)*: a partial truth table in, gates and Verilog out ([live](https://tjamescouch.github.io/exactus/))
- [**abnn**](https://github.com/tjamescouch/abnn) *(experimental)*: a spiking neural network that learns from reward ([live](https://tjamescouch.github.io/abnn/))
- [**emergent-inference**](https://github.com/tjamescouch/emergent-inference) *(experimental)*: can agents learn inference by playing games?
