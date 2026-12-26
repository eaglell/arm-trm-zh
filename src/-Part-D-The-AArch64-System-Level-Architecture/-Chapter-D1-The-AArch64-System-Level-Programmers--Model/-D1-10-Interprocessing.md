#### ​D1.10 Interprocessing

#### D1.10 Interprocessing

<div class="documents-inline-definition-list">

R <sub>FKKJY</sub>  
<div id="fkkjy">

Moving between the AArch64 and AArch32 Execution states is called *interprocessing*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NKBQL</sub>  
<div id="nkbql">

The Execution state can only change on a change of Exception level.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WNJBK</sub>  
<div id="wnjbk">

Therefore, Execution state can change only on taking an exception to a higher Exception level or returning from an exception to a lower Exception level. For an exception that is taken to the same Exception level or is returning from the same Exception level, the Execution state cannot change.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GLNVF</sub>  
<div id="glnvf">

When taking an exception to a higher Exception level, the Execution state is one of the following:

- Unchanged.

- Changed from AArch32 state to AArch64 state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KTCXV</sub>  
<div id="ktcxv">

When returning from an exception to a lower Exception level, the Execution state is one of the following:

- Unchanged.

- Changed from AArch64 state to AArch32 state.

</div>

</div>
