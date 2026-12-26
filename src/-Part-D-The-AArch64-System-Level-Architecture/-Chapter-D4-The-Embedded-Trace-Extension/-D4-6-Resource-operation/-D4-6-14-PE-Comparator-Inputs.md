##### ​D4.6.14
PE Comparator Inputs

##### D4.6.14 PE Comparator Inputs

<div class="documents-inline-definition-list">

I <sub>CXBPR</sub>  
<div id="cxbpr">

The ETE architecture provides up to eight PE Comparator Inputs, that is, inputs that can be driven from comparators within the PE. For example, a PE might contain <span class="small">IMPLEMENTATION DEFINED</span> comparators.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CNVSS</sub>  
<div id="cnvss">

The number of PE Comparator Inputs is indicated by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-39-TRCIDR4--Trace-ID-Register-4?lang=en#reg_aarch64_trcidr4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-39-TRCIDR4--Trace-ID-Register-4?lang=en#reg_aarch64_trcidr4">TRCIDR4</a>.NUMPC.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BDWHM</sub>  
<div id="bdwhm">

While the PE is executing in a Trace Prohibited region, the PE Comparator Inputs are inactive.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DDXFB</sub>  
<div id="ddxfb">

Each PE Comparator Input can be used in any of the following ways:

- To control the ViewInst start/stop function.

- To control the Single-shot Comparator Controls.

- As an independent resource.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SKDCW</sub>  
<div id="skdcw">

The timing of the effects of the PE Comparator Inputs on the resources and the filtering of the trace unit is <span class="small">IMPLEMENTATION DEFINED</span>.

</div>

</div>
