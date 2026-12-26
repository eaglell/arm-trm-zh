##### ​B1.4.1 Maximum implemented SVE vector
lengths

##### B1.4.1 Maximum implemented SVE vector lengths

<div class="documents-inline-definition-list">

R <sub>QSVCQ</sub>  
<div id="qsvcq">

There are the following <span class="small">IMPLEMENTATION DEFINED</span> vector lengths for the SVE scalable vector registers, Z0-Z31:

- A *Maximum implemented Streaming SVE vector length*.

- A *Maximum implemented Non-streaming SVE vector length*.

For each <span class="small">IMPLEMENTATION DEFINED</span> vector length, all the following apply:

- The smallest architecturally defined maximum length is 128 bits.

- The largest architecturally defined maximum length is 2048 bits.

- The length is a power of 2.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GZRPL</sub>  
<div id="gzrpl">

There is no requirement for the Maximum implemented Streaming SVE vector length to be greater than or equal to the Maximum implemented Non-streaming SVE vector length.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SGCVT</sub>  
<div id="sgcvt">

Where this architecture specification uses the term *Maximum implemented SVE vector length*, it means:

- The Maximum implemented Streaming SVE vector length when the PE is in *Streaming SVE mode*.

- The Maximum implemented Non-streaming SVE vector length otherwise.

</div>

</div>

See also:

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#beifadjbg4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#beifadjbg4">Z0-Z31</a>.

- <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-2-Configurable-SVE-vector-lengths?lang=en#beijgdghi3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-2-Configurable-SVE-vector-lengths?lang=en#beijgdghi3">Configurable SVE vector lengths</a>.
