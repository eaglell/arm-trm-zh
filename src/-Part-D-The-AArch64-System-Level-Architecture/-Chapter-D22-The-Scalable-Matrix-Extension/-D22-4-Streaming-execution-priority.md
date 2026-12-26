#### ​D22.4 Streaming execution priority

#### D22.4 Streaming execution priority

<div class="documents-inline-definition-list">

D <sub>DXMSW</sub>  
<div id="dxmsw">

Streaming execution refers to the execution of instructions by a PE when that PE is in *Streaming SVE mode*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CMRVS</sub>  
<div id="cmrvs">

Arm expects a variety of implementation styles for SME, including styles where more than one PE shares SME and Streaming SVE compute resources.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PQNJS</sub>  
<div id="pqnjs">

Shared SME and Streaming SVE compute resources are called a *Streaming Mode Compute Unit* (SMCU).

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MZXWD</sub>  
<div id="mzxwd">

For implementations that share an SMCU, this architecture provides per-PE mechanisms that software can use to dynamically prioritize performance characteristics experienced by each PE.

</div>

</div>
