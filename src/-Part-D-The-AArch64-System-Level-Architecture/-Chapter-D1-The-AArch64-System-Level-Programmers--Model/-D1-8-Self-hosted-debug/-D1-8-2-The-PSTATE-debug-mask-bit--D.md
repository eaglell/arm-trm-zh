##### ​D1.8.2 The PSTATE debug mask bit,
D

##### D1.8.2 The PSTATE debug mask bit, D

<div class="documents-inline-definition-list">

R <sub>DYRLS</sub>  
<div id="dyrls">

The debug exception mask bit, PSTATE.D, can mask Watchpoint, Breakpoint, and Software Step exceptions if the target Exception level is the current Exception level.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RDYDM</sub>  
<div id="rdydm">

If in AArch64 state and the target Exception level of a debug exception is lower than the current Exception level, the debug exception is masked.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JWZFQ</sub>  
<div id="jwzfq">

If the target Exception level is higher than the current Exception level, debug exceptions are not masked by PSTATE.D.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KCHGM</sub>  
<div id="kchgm">

If PSTATE.D is 1 and the PE is already handling an exception in AArch64 state, the Watchpoint, Breakpoint, and Software Step exceptions are masked.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LVYYH</sub>  
<div id="lvyyh">

If an exception is already being handled, masking prevents software from generating another instance of an exception and prevents recursive entry into the exception handler and loss of return state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NCHXS</sub>  
<div id="nchxs">

Masking debug interrupts with PSTATE.D prevents the generation of new debug exceptions, therefore, any masked debug exceptions are not taken if PSTATE.D is later set to 0.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VSTYD</sub>  
<div id="vstyd">

The behavior described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-8-Self-hosted-debug/-D1-8-2-The-PSTATE-debug-mask-bit--D?lang=en#nchxs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-8-Self-hosted-debug/-D1-8-2-The-PSTATE-debug-mask-bit--D?lang=en#nchxs">R<sub>NCHXS</sub></a> differs from the behavior for interrupts, where the PSTATE.{A, I, F} mask prevents the interrupt from being taken, but instead the interrupt remains pending.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KWFMZ</sub>  
<div id="kwfmz">

When an exception is taken, PSTATE.D is set to 1.

</div>

</div>
