##### ​D6.5.1 Prioritization of a trace buffer
management event

##### D6.5.1 Prioritization of a trace buffer management event

<div class="documents-inline-definition-list">

R <sub>MKCHT</sub>  
<div id="mkcht">

Where multiple synchronous trace buffer management events occur on writing trace data, the PE prioritizes them from highest to lowest priority, reporting the highest priority event as follows:

1.  Synchronous fault.

2.  Synchronous External abort.

3.  Buffer full event.

4.  Buffer wrap event.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BRLXK</sub>  
<div id="brlxk">

Do not confuse the prioritization of trace buffer management events with the prioritization of trace buffer management interrupts by an interrupt controller.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GTMJD</sub>  
<div id="gtmjd">

Asynchronous and <span class="small">IMPLEMENTATION DEFINED</span> trace buffer management events are not prioritized relative to synchronous trace buffer management events.

</div>

</div>
