##### ​D1.1.1 Execution state

##### D1.1.1 Execution state

<div class="documents-inline-definition-list">

R <sub>HTYJH</sub>  
<div id="htyjh">

The architecture defines two Execution states. The AArch32 Execution state uses 32-bit processing. The AArch64 Execution state uses 64-bit processing.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WKKGD</sub>  
<div id="wkkgd">

The AArch32 Execution state is compatible with Armv7-A operation.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NKNVR</sub>  
<div id="nknvr">

An Exception level is described as:

- *Using AArch64* when execution in that Exception level is in the AArch64 Execution state.

- *Using AArch32* when execution in that Exception level is in the AArch32 Execution state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VZTWD</sub>  
<div id="vztwd">

The PE can only change Execution state at reset, or when changing Exception level.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QNVJL</sub>  
<div id="qnvjl">

If an Exception level is using AArch32, then all lower Exception levels are using AArch32.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BDMRT</sub>  
<div id="bdmrt">

If an Exception level is using AArch64, then all higher Exception levels are using AArch64.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MWGKL</sub>  
<div id="mwgkl">

Interaction between the AArch64 and AArch32 Execution states is called *interprocessing*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KSMPY</sub>  
<div id="ksmpy">

In this chapter, the described behavior assumes the highest implemented Exception level is using AArch64.

</div>

</div>
