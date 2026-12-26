##### ​D6.2.3 Effect on the exclusive
monitors

##### D6.2.3 Effect on the exclusive monitors

<div class="documents-inline-definition-list">

R <sub>DCVBN</sub>  
<div id="dcvbn">

If an operation between Load-Exclusive and Store-Exclusive instructions is traced, and the trace data is written to an unrelated address, then the write has no effect on the exclusive monitors.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NWSKV</sub>  
<div id="nwskv">

If the Trace Buffer Unit writes to the marked address of an exclusives monitor in the Exclusive Access state, then there is a <span class="small">CONSTRAINED UNPREDICTABLE</span> choice of one of the following occurring:

- The write has the same effect on the exclusives monitor as a store by the PE or any other Observer to that address.

- The write has no effect on the exclusives monitor.

</div>

</div>
