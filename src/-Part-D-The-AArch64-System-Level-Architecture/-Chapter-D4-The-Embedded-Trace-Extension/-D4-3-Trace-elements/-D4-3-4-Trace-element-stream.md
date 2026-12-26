##### ​D4.3.4 Trace element stream

##### D4.3.4 Trace element stream

<div class="documents-inline-definition-list">

I <sub>LTBWR</sub>  
<div id="ltbwr">

A *Trace element stream* is a sequence of elements which describe:

- The software control path of PE execution traced by the trace unit.

- Event-based trace.

- Temporal information.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LBSZF</sub>  
<div id="lbszf">

A Trace Info element provides a point in the trace element stream where analysis of the trace element stream can begin.

Trace Info elements include setup information about:

- The static trace programming that does not change during a trace session, including whether cycle counting is enabled, and if enabled, the cycle count threshold.

- Dynamic information that might change during a trace session, such as the speculation depth, which indicates how many unresolved P0 elements were traced before the Trace Info element.

</div>

</div>
