##### ​D17.8.1 Prioritization of Profiling Buffer
management events

##### D17.8.1 Prioritization of Profiling Buffer management events

<div class="documents-inline-definition-list">

R <sub>DTGVZ</sub>  
<div id="dtgvz">

Where multiple synchronous Profiling Buffer management events occur on writing a sample record, the PE prioritizes them as follows (from highest to lowest priority):

1.  Synchronous fault.

2.  Synchronous External abort.

3.  Buffer full event.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XQRTS</sub>  
<div id="xqrts">

Asynchronous External aborts are not prioritized with respect to other events.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CTRLW</sub>  
<div id="ctrlw">

When a Profiling Buffer management event generates an SPE interrupt request, the priority of the SPE interrupt request is separately managed by the interrupt controller. Do not confuse the prioritization of Profiling Buffer management events with the prioritization of SPE interrupt requests by an interrupt controller.

</div>

</div>
