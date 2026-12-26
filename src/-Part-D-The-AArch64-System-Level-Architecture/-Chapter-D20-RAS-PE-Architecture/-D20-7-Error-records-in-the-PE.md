#### ​D20.7
Error records in the PE

#### D20.7 Error records in the PE

<div class="documents-inline-definition-list">

I <sub>KMMPK</sub>  
<div id="kmmpk">

A component that records detected errors is called a node by the RAS System Architecture. Each node implements one or more Error records.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VNLPC</sub>  
<div id="vnlpc">

It is <span class="small">IMPLEMENTATION DEFINED</span> whether the processor that implements a PE implements any nodes.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XKDRX</sub>  
<div id="xkdrx">

A PE implementing the RAS Extension might implement the System register interface to nodes.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SCVSB</sub>  
<div id="scvsb">

The System register interface to nodes is not restricted to accessing only PE nodes.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZRKKQ</sub>  
<div id="zrkkq">

When an error is recorded by a PE node, one or more of the following might be generated, according to the configuration of the node:

- A Fault handling interrupt.

- An Error recovery interrupt.

- A Critical Error interrupt.

This is in addition to any exception that might be taken by the PE if the error is consumed. That is, a synchronous abort or an asynchronous SError exception.

</div>

</div>
