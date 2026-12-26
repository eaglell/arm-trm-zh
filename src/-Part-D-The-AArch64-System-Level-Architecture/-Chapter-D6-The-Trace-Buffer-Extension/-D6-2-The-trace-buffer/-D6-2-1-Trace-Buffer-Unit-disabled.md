##### ​D6.2.1
Trace Buffer Unit disabled

##### D6.2.1 Trace Buffer Unit disabled

<div class="documents-inline-definition-list">

R <sub>HNTLG</sub>  
<div id="hntlg">

When the Trace Buffer Unit is disabled, the Trace Buffer Unit *discards* trace data from the trace unit.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BSMLW</sub>  
<div id="bsmlw">

The Trace Buffer Unit does not prefetch and cache address translations when the Trace Buffer Unit is disabled.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YHJDQ</sub>  
<div id="yhjdq">

When the Trace Buffer Unit is disabled the trace unit might send trace data to an <span class="small">IMPLEMENTATION DEFINED</span> trace bus.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JYTYH</sub>  
<div id="jytyh">

The trace unit does not send trace data to the <span class="small">IMPLEMENTATION DEFINED</span> trace bus when the Trace Buffer Unit is enabled.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FPXHD</sub>  
<div id="fpxhd">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-1-About-the-Trace-Buffer-Extension?lang=en#fig_mdfig_trbe_logical" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-1-About-the-Trace-Buffer-Extension?lang=en#fig_mdfig_trbe_logical">Figure D6-1</a> shows this <span class="small">IMPLEMENTATION DEFINED</span> trace bus as a dotted line to an external trace *Sink*.

Details of this bus are outside the scope of this architecture, and might require further configuration. For example, if the trace unit implements <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_ete" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_ete">FEAT_ETE</a> and the trace bus is AMBA ATB, the ATID value is configured through the trace unit external trace registers.

</div>

</div>
