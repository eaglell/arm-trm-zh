##### ​D4.1.5
Trace sessions

##### D4.1.5 Trace sessions

<div class="documents-inline-definition-list">

R <sub>GLTKQ</sub>  
<div id="gltkq">

At any one time, the trace unit is either enabled or disabled. For more information on the possible states of the trace unit, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-1-About-the-Embedded-Trace-Extension/-D4-1-6-Trace-unit-programming-states?lang=en#mdsec_trace_unit_programming_states" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-1-About-the-Embedded-Trace-Extension/-D4-1-6-Trace-unit-programming-states?lang=en#mdsec_trace_unit_programming_states">Trace unit programming states</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XBPSQ</sub>  
<div id="xbpsq">

A *trace session* is the period between the trace unit becoming enabled, and when the trace unit next becomes disabled.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MTLFH</sub>  
<div id="mtlfh">

While the trace unit is enabled, the ViewInst() function is either *active* or *inactive*. While ViewInst() is *active*, the trace unit generates trace for instructions that are executed, unless trace generation is *inoperative*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MFNWB</sub>  
<div id="mfnwb">

Whether ViewInst() is *active* or *inactive* is independent of whether trace generation is *operative* or *inoperative*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZVNKV</sub>  
<div id="zvnkv">

Trace generation is *operative* while neither of the following are true:

- The trace unit is disabled.

- The trace unit is recovering from a trace unit buffer overflow.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RDPSW</sub>  
<div id="rdpsw">

Trace generation *becomes operative* when trace generation transitions from being *inoperative* to *operative*, and occurs when any of the following occur:

- When the trace unit transitions from being disabled to being enabled.

- When the trace unit recovers from a trace unit buffer overflow.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BDRKW</sub>  
<div id="bdrkw">

Trace generation *becomes inoperative* when trace generation transitions from being *operative* to *inoperative*, and occurs either:

- When the trace unit transitions from being enabled to being disabled.

- When the trace unit encounters a trace unit buffer overflow.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LDDLP</sub>  
<div id="lddlp">

When the trace unit is unable to generate at least one trace packet which is required by the architecture, a *trace unit buffer overflow* occurs.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HDJWW</sub>  
<div id="hdjww">

A trace unit buffer overflow is typically caused when any buffering in the trace unit is unable to receive more trace packets. Inability to receive trace packets is often caused by being unable to sustain output of trace packets to any trace capture infrastructure.

> #### Note
>
> A trace unit buffer overflow is independent of the Trace Buffer Unit filling or wrapping a trace buffer in memory. However a trace unit buffer overflow might be caused by the Trace Buffer Unit rejecting trace data due to insufficient capacity, and the limit of any trace unit internal buffers is subsequently reached.

</div>

</div>
