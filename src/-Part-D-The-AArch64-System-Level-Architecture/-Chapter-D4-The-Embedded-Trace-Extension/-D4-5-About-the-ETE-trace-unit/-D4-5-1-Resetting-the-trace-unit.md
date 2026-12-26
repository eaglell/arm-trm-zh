##### ​D4.5.1
Resetting the trace unit

##### D4.5.1 Resetting the trace unit

<div class="documents-inline-definition-list">

R <sub>PCXJC</sub>  
<div id="pcxjc">

A trace unit includes a trace unit reset, which resets all of the:

- Trace unit trace registers.

- Trace unit management registers.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PTZDH</sub>  
<div id="ptzdh">

When the trace unit Core power domain is powered up, a trace unit reset is applied.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZXRHG</sub>  
<div id="zxrhg">

It is <span class="small">IMPLEMENTATION DEFINED</span> whether the system has a mechanism to initiate a trace unit reset on demand.

</div>

</div>

<div class="documents-inline-definition-list">

S <sub>WVMHS</sub>  
<div id="wvmhs">

In a PE with <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_trf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_trf">FEAT_TRF</a>, a PE Cold reset causes EDSCR.TFO to be reset to 0 which means that tracing is prohibited after the Cold reset until explicitly permitted by software. If tracing from a Cold reset is required, the debugger needs to ensure any relevant controls, including EDSCR.TFO, are programmed to permit tracing. Programming such registers might involve causing the PE to enter Debug state to ensure the registers can be programmed before the PE starts executing instructions.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WKLGX</sub>  
<div id="wklgx">

When a trace unit reset is applied, the trace unit resets the values of all trace unit registers to the values described in the individual register descriptions.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CQWFH</sub>  
<div id="cqwfh">

Some other Arm trace architectures support multiple types of reset for the trace unit.

</div>

</div>
