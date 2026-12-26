##### ​D4.5.3
Trace unit behavior while the PE is in Debug state

##### D4.5.3 Trace unit behavior while the PE is in Debug state

<div class="documents-inline-definition-list">

R <sub>XJXQS</sub>  
<div id="xjxqs">

While ViewInst is active, when the PE enters Debug state, the trace unit generates an Exception element which indicates that the PE has entered Debug state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YMJFJ</sub>  
<div id="ymjfj">

When the PE enters Debug state, ViewInst becomes inactive, and remains inactive throughout the time the PE is in Debug state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DPKSC</sub>  
<div id="dpksc">

While the PE is in Debug state, the trace unit does not trace:

- Instructions that are executed.

- The effects of instructions that are executed.

- Exceptional occurrences.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HBNFJ</sub>  
<div id="hbnfj">

When the PE exits Debug state and ViewInst becomes active, the trace unit generates a Trace On element.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TGFHM</sub>  
<div id="tgfhm">

While the PE is in Debug state, the ViewInst start/stop function maintains its state.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WFYLQ</sub>  
<div id="wfylq">

If an Exceptional occurrence occurs between the PE exiting Debug state and the PE executing the first instruction, the value of TRCRSR.TA is used to determine if the Exceptional occurrence is traced. In general, if the entry to Debug state was traced then TRCRSR.TA will be set to 1, and therefore this Exceptional occurrence on exit from Debug state is traced.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NPQLT</sub>  
<div id="npqlt">

If a PE Reset occurs when the PE is in Debug state this is treated as leaving Debug state. This means that a Trace On element and an Exception element indicating a PE Reset are traced if tracing is not prohibited and either of the following are true:

- TRCRSR.TA is 1.

- Forced tracing of PE Resets is active.

</div>

</div>
