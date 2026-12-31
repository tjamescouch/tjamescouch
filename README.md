<p>
<a href="https://github.com/tjamescouch/thoughtscape">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.jpg" />
  <img src="assets/banner-light.jpg" alt="thoughtscape, written across thousands of glowing paths that curve into six minima" width="100%" />
</picture>
</a>
</p>

<sub>5,200 points start at random and roll downhill, and each ends in the minimum it picks. Computed with <a href="https://github.com/tjamescouch/ocompute">ocompute</a> (<a href="assets/field.py">source</a>).</sub>

## I'm building [sel](https://github.com/tjamescouch/sel), a small language for optimization.

You write down what you want chosen, much as you would on paper. sel solves it and reports how far to trust the answer. The same language also compiles to GPU code, through [sel2metal](https://github.com/tjamescouch/sel2metal), and to Verilog, through [sel2rtl](https://github.com/tjamescouch/sel2rtl).

```math
\mathrm{fit} = \arg\min_{w}\ \|y - Xw\|^2
```

```
fit = @ ||y - X ?w||^2     -- choose w to minimise the residual
```

`pip install selection-calculus` · [Language tour](https://github.com/tjamescouch/sel/blob/main/docs/tour.md) · [Cheat sheet](https://github.com/tjamescouch/sel/blob/main/CHEATSHEET.md) · [Try it in your browser](https://tjamescouch.github.io/sellab/examples/viewer/)

### Working on now

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/tjamescouch/ocompute"><img src="assets/card-ocompute.jpg" alt="One Game of Life program run on several targets, with a deliberately broken one caught" width="100%" /></a><br/>
      <a href="https://github.com/tjamescouch/ocompute"><b>ocompute</b></a><br/>
      <sub>Write a numeric Python function once, run it on a CPU, an Apple GPU or a ring of browser tabs, and have the answer checked independently. Pictured: the check catching a target broken on purpose.</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/tjamescouch/oleaner"><img src="assets/card-oleaner.jpg" alt="Three repeated steps in a Lean 4 proof replaced by one shared lemma" width="100%" /></a><br/>
      <a href="https://github.com/tjamescouch/oleaner"><b>oleaner</b></a> <i>(experimental)</i><br/>
      <sub>Tries to simplify Lean 4 proofs by simulated annealing, and keeps only the rewrites Lean accepts. Pictured: three repeated steps become one shared lemma.</sub>
    </td>
  </tr>
</table>

### Open one in your browser

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="https://tjamescouch.github.io/strataweave/"><img src="assets/card-strataweave.jpg" alt="An iridescent procedural silk surface" width="100%" /></a><br/>
      <a href="https://github.com/tjamescouch/strataweave"><b>strataweave</b></a><br/>
      <sub>Fabrics, water and terrain made from formulas.</sub>
    </td>
    <td width="33%" valign="top">
      <a href="https://tjamescouch.github.io/thoughtscape/examples/kite/"><img src="assets/card-thoughtscape.jpg" alt="A kite flying over green hills" width="100%" /></a><br/>
      <a href="https://github.com/tjamescouch/thoughtscape"><b>thoughtscape</b></a><br/>
      <sub>A game engine where you describe the world in plain English. Fly its kite.</sub>
    </td>
    <td width="33%" valign="top">
      <a href="https://tjamescouch.github.io/babys-first-tensors/"><img src="assets/card-babys-first-tensors.jpg" alt="A picture-book landscape with a kite, a fox and a patchwork hill" width="100%" /></a><br/>
      <a href="https://github.com/tjamescouch/babys-first-tensors"><b>babys-first-tensors</b></a><br/>
      <sub>A picture book about tensors, with a toy on every page.</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="https://tjamescouch.github.io/ospice/"><img src="assets/card-ospice.jpg" alt="ospice schematic and oscilloscope traces" width="100%" /></a><br/>
      <a href="https://github.com/tjamescouch/ospice"><b>ospice</b></a><br/>
      <sub>A circuit simulator with an oscilloscope. Tested against ngspice.</sub>
    </td>
    <td width="33%" valign="top">
      <a href="https://tjamescouch.github.io/omolecule/"><img src="assets/card-omolecule.jpg" alt="omolecule showing aspirin and a torsion scan" width="100%" /></a><br/>
      <a href="https://github.com/tjamescouch/omolecule"><b>omolecule</b></a><br/>
      <sub>Bend and twist molecules. sel derives the forces. Tested against RDKit.</sub>
    </td>
    <td width="33%" valign="top">
      <a href="https://tjamescouch.github.io/babytalk/"><img src="assets/card-babytalk.jpg" alt="babytalk training a small transformer in the browser" width="100%" /></a><br/>
      <a href="https://github.com/tjamescouch/babytalk"><b>babytalk</b></a><br/>
      <sub>Watch a tiny transformer learn to write stories from scratch.</sub>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="https://tjamescouch.github.io/owaveform/"><img src="assets/card-owaveform.jpg" alt="owaveform simulating a single-cycle CPU" width="100%" /></a><br/>
      <a href="https://github.com/tjamescouch/owaveform"><b>owaveform</b></a><br/>
      <sub>Paste Verilog and read the waveforms. A demo circuit is loaded: press <i>Add top signals</i> to see it run. Checked against Icarus Verilog.</sub>
    </td>
    <td width="33%" valign="top">
      <a href="https://tjamescouch.github.io/owavefront/"><img src="assets/card-owavefront.jpg" alt="A quantum wave packet splitting around a magnetic flux tube" width="100%" /></a><br/>
      <a href="https://github.com/tjamescouch/owavefront"><b>owavefront</b></a><br/>
      <sub>A quantum wave splits around a magnetic field it never touches, and still feels it. Watch for the stripes that form behind it.</sub>
    </td>
    <td width="33%" valign="top">
      <a href="https://tjamescouch.github.io/hair-trigger/"><img src="assets/card-hair-trigger.jpg" alt="Two snowy islands in the hair-trigger artillery game" width="100%" /></a><br/>
      <a href="https://github.com/tjamescouch/hair-trigger"><b>hair-trigger</b></a><br/>
      <sub>An island artillery game with simulated wind and water. Downloads an AI model before you play.</sub>
    </td>
  </tr>
</table>

### Also worth a look

- [**pitchdark**](https://github.com/tjamescouch/pitchdark): you are a barn owl hunting by ear in total darkness ([play, with headphones](https://tjamescouch.github.io/pitchdark/))
- [**bigbabytalk**](https://github.com/tjamescouch/bigbabytalk): babytalk scaled from 34 thousand to 84 million parameters ([live](https://tjamescouch.github.io/bigbabytalk/))
- [**owl**](https://github.com/tjamescouch/owl): a plain-language spec format for software

<details>
<summary><b>More projects and experiments</b></summary>
<br/>

- [**sellab**](https://github.com/tjamescouch/sellab): interactive prompt and plotting for sel ([live](https://tjamescouch.github.io/sellab/examples/viewer/))
- [**hf2sel**](https://github.com/tjamescouch/hf2sel): turns Hugging Face models into sel programs
- [**ologic**](https://github.com/tjamescouch/ologic): runs one Verilog design thousands of times at once ([live](https://tjamescouch.github.io/ologic/))
- [**ofinance**](https://github.com/tjamescouch/ofinance): option pricing, tested against QuantLib ([live](https://tjamescouch.github.io/ofinance/))
- [**orobotics**](https://github.com/tjamescouch/orobotics): robot-arm control under uncertainty, a prototype ([live](https://tjamescouch.github.io/orobotics/))
- [**omnicompile**](https://github.com/tjamescouch/omnicompile): notes on taking one sel program from spec to hardware

Experimental:

- [**kindera**](https://github.com/tjamescouch/kindera): chat with a small language model while looking at its weights ([live](https://tjamescouch.github.io/kindera/))
- [**pattern-persistence**](https://github.com/tjamescouch/pattern-persistence): watch and change a model's activations as it runs ([live](https://tjamescouch.github.io/pattern-persistence/))
- [**exactus**](https://github.com/tjamescouch/exactus): a partial truth table in, gates and Verilog out ([live](https://tjamescouch.github.io/exactus/))
- [**abnn**](https://github.com/tjamescouch/abnn): a spiking neural network that learns from reward ([live](https://tjamescouch.github.io/abnn/))
- [**emergent-inference**](https://github.com/tjamescouch/emergent-inference): can agents learn inference by playing games?

</details>
