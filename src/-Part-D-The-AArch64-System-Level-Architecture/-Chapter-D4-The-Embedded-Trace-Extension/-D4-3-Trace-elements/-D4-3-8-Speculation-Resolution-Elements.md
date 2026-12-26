##### ​D4.3.8
Speculation Resolution Elements

##### D4.3.8 Speculation Resolution Elements

<div class="documents-inline-definition-list">

I <sub>YYMXT</sub>  
<div id="yymxt">

The ETE architecture allows trace to be generated speculatively and then later committed or removed by the decompression process. Each *P0 element* is traced and is considered speculative until either committed by a *Commit element* or canceled by a *Cancel element*. This method of generating speculative trace allows for the tracing of speculative execution.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SRRZZ</sub>  
<div id="srrzz">

Speculation resolution elements provide a trace analyzer with information about which trace elements were correctly or incorrectly generated, and ensure the trace analyzer can reconstruct the program execution. The following speculation resolution elements are supported by ETE:

The Mispredict element  
Corrects the most recent *Atom element*.

The Cancel element  
Indicates that one or more *P0 elements* are canceled.

The Commit element  
Indicates that one or more *P0 elements* are resolved for execution.

The Discard element  
Removes all speculative *P0 elements*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XLHWT</sub>  
<div id="xlhwt">

TRCIDR8.MAXSPEC specifies the maximum number of uncommitted *P0 elements* which can be discarded at a later stage using *Cancel elements*.

</div>

</div>

###### D4.3.8.1 Commit element

<div class="documents-inline-definition-list">

I <sub>KQQML</sub>  
<div id="kqqml">

A *Commit element* indicates that a number of unresolved *P0 elements* have been resolved for execution. The resolved *P0 elements* are the oldest *P0 elements*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PNBGQ</sub>  
<div id="pnbgq">

The *Commit element* resolves all types of *P0 element*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KHYLN</sub>  
<div id="khyln">

*Commit elements* might be merged if the total number of *P0 elements* resolved is less than TRCIDR8.MAXSPEC. *Commit elements* are merged by adding their respective commit count values together.

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-3-Trace-elements/-D4-3-8-Speculation-Resolution-Elements?lang=en#fig_mdfig_commitoperationexample" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-3-Trace-elements/-D4-3-8-Speculation-Resolution-Elements?lang=en#fig_mdfig_commitoperationexample">Figure D4-8</a> shows an example operation for a *Commit element*:

<div id="fig_mdfig_commitoperationexample" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D4-8 Commit Operation Example</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae55?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae55" alt="Commit Operation Example" />

</div>

</div>

</div>

###### D4.3.8.2 Cancel element

<div class="documents-inline-definition-list">

I <sub>MRGLC</sub>  
<div id="mrglc">

The *Cancel element* indicates the number of youngest unresolved and uncanceled *P0 elements* that are canceled from execution. A trace unit might cancel elements because of many reasons, including but not limited to:

- A *P0 instruction* is mis-speculated.

- An exception occurs.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WLTNX</sub>  
<div id="wltnx">

The *Cancel element* cancels all types of *P0 element*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NDQKN</sub>  
<div id="ndqkn">

*Cancel elements* might be merged if no *P0 elements* have been generated in between. *Cancel elements* are merged by adding their respective cancel numbers together.

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-3-Trace-elements/-D4-3-8-Speculation-Resolution-Elements?lang=en#fig_mdfig_canceloperationexample" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-3-Trace-elements/-D4-3-8-Speculation-Resolution-Elements?lang=en#fig_mdfig_canceloperationexample">Figure D4-9</a> shows an example operation for a *Cancel element*:

<div id="fig_mdfig_canceloperationexample" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D4-9 Cancel Operation Example</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a786?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a786" alt="Cancel Operation Example" />

</div>

</div>

</div>

###### D4.3.8.3 Discard element

<div class="documents-inline-definition-list">

I <sub>TCWCN</sub>  
<div id="tcwcn">

A *Discard element* is generated if uncommitted *P0 elements* remain when trace generation becomes inoperative or if the resolution of uncommitted *P0 elements* cannot be output by the trace unit.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>STXQZ</sub>  
<div id="stxqz">

If trace generation remains inoperative, the outcomes of instructions that are traced by *P0 elements*, such as conditional *P0 instructions*, cannot be resolved, and therefore a *Discard element* indicates that all uncommitted *P0 elements* must be discarded.

</div>

</div>

###### D4.3.8.4 Mispredict element

<div class="documents-inline-definition-list">

I <sub>GBKKQ</sub>  
<div id="gbkkq">

The *Mispredict element* indicates that the most recent non-canceled *Atom element* has the incorrect E or N status.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RGVGL</sub>  
<div id="rgvgl">

For example, if a branch instruction is predicted as taken, it is traced with an E *Atom element*. If the prediction becomes incorrect, then a *Mispredict element* is traced to indicate to a trace analyzer that the E *Atom element* changes to an N *Atom element*.

</div>

</div>
