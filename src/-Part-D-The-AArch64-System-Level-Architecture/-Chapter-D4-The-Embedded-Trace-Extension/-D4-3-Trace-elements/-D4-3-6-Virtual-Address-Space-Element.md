##### ​D4.3.6 Virtual Address Space
Element

##### D4.3.6 Virtual Address Space Element

###### D4.3.6.1 Trace On element

<div class="documents-inline-definition-list">

R <sub>NHDCF</sub>  
<div id="nhdcf">

A *Trace On element* indicates a discontinuity in the trace element stream. The trace unit inserts a *Trace On element* after a gap in the generation of the trace element stream:

- When the trace generation becomes operative and before any *P0 elements*.

- If some instructions are filtered out of the trace.

- The first traced instructions after:

  - A Trace Prohibited region.

  - The PE leaves Debug state.

- When instruction trace is lost because a trace unit buffer overflow occurs.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KMFKP</sub>  
<div id="kmfkp">

When a *Trace On element* is generated, the trace unit generates a *Target Address element* before the next *P0 element*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TJLYH</sub>  
<div id="tjlyh">

When a *Trace On element* is generated, the trace unit generates a *Context element* before the next *Atom element*, *Exception element* or *Q element*, to indicate where tracing starts, unless the context has not changed since the previous *Context element* was output.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JKFBS</sub>  
<div id="jkfbs">

When the first *Trace On element* is generated, the trace unit outputs the corresponding *Context element* before the first *P0 element*.

</div>

</div>

###### D4.3.6.2 Target Address element

<div class="documents-inline-definition-list">

R <sub>QWBLT</sub>  
<div id="qwblt">

A *Target Address element* indicates both of the following for the next instruction to be executed:

- The instruction set.

- The virtual address of the instruction.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JYKHH</sub>  
<div id="jykhh">

The instruction set for a *Target Address element* is one of the following:

- AArch64 A64.

- AArch32 A32.

- AArch32 T32.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HMWHY</sub>  
<div id="hmwhy">

The trace unit generates *Target Address elements* in program order relative to other *P0 elements*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XCKNM</sub>  
<div id="xcknm">

*Target Address element* values can be corrected by another *Target Address element* if both *Target Address elements* are generated before the next *P0 element* or *Trace On element*.

</div>

</div>

###### D4.3.6.3 Context element

<div class="documents-inline-definition-list">

I <sub>KQKFF</sub>  
<div id="kqkff">

The *Context element* indicates the execution context for the next instruction to be executed.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VHQYV</sub>  
<div id="vhqyv">

The *Context element* provides the following *Context information*:

- The Security state.

- The Exception level.

- The Execution state of the PE.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WSVRL</sub>  
<div id="wsvrl">

The *Context element* can optionally provide the following *Context information*:

- The Context identifier.

- The Virtual context identifier.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WJDWF</sub>  
<div id="wjdwf">

The trace unit generates *Context elements* in program order relative to *P0 elements*.

</div>

</div>
