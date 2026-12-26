#### ​D6.10
Synchronization litmus tests

#### D6.10 Synchronization litmus tests

<div class="documents-inline-definition-list">

I <sub>DJJBQ</sub>  
<div id="djjbq">

This section details example synchronization scenarios and litmus tests for `TSB CSYNC`. These are derived from <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_trf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_trf">FEAT_TRF</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit/-D6-6-1-Trace-Synchronization-event?lang=en#mdsec_trace_synch_event" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit/-D6-6-1-Trace-Synchronization-event?lang=en#mdsec_trace_synch_event">Trace Synchronization event</a>.

This section uses the terms program order, Reads-from and Coherence-after to define the ordering of System register and memory accesses made by trace operations. These terms are defined for memory accesses in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh">Ordering requirements defined by the formal concurrency model</a>. For the purposes of this section, these terms are used for System registers as well as memory accesses.

The terms external agent, Observer, and Observed-by, also used in this section, are also defined in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-3-Ordering-requirements-defined-by-the-formal-concurrency-model?lang=en#beifddeh">Ordering requirements defined by the formal concurrency model</a>.

This section does not describe the synchronization rules in Debug state defined in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-9-Trace-in-Debug-state?lang=en#mdsec_synch_debug_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-9-Trace-in-Debug-state?lang=en#mdsec_synch_debug_state">Trace in Debug state</a>. In general, litmus tests for Debug state can be derived by applying the following modifications:

- Where a rule mentions a Context synchronization event (CSE) coming before a `TSB CSYNC` operation, if the `TSB CSYNC` is executed in Debug state, then the entry to Debug state can replace that CSE for the rule.

- Where a rule mentions the PE executing instructions in a Trace Prohibited region following the CSE, then executing the instructions in Debug state with the trace unit disabled is sufficient for the rule.

Exit from Debug state is a Context synchronization event.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FVBPF</sub>  
<div id="fvbpf">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-10-Synchronization-litmus-tests?lang=en#fig_mdfig_top_rw_after_cse" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-10-Synchronization-litmus-tests?lang=en#fig_mdfig_top_rw_after_cse">Figure D6-3</a> shows <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit/-D6-6-3-Self-hosted-trace-extension-synchronization-rules?lang=en#bfjkd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit/-D6-6-3-Self-hosted-trace-extension-synchronization-rules?lang=en#bfjkd">R<sub>BFJKD</sub></a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit/-D6-6-3-Self-hosted-trace-extension-synchronization-rules?lang=en#mjqxm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit/-D6-6-3-Self-hosted-trace-extension-synchronization-rules?lang=en#mjqxm">R<sub>MJQXM</sub></a>.

<div id="fig_mdfig_top_rw_after_cse" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D6-3 Indirect read or indirect write by Trace operation after direct write</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c2c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c2c" alt="Indirect read or indirect write by Trace operation after direct write" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MQTRQ</sub>  
<div id="mqtrq">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-10-Synchronization-litmus-tests?lang=en#fig_mdfig_w_after_cse_top_rw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-10-Synchronization-litmus-tests?lang=en#fig_mdfig_w_after_cse_top_rw">Figure D6-4</a> shows <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit/-D6-6-3-Self-hosted-trace-extension-synchronization-rules?lang=en#tspxf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit/-D6-6-3-Self-hosted-trace-extension-synchronization-rules?lang=en#tspxf">R<sub>TSPXF</sub></a>.

<div id="fig_mdfig_w_after_cse_top_rw" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D6-4 Direct write after indirect read or indirect write by Trace operation</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aebb?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aebb" alt="Direct write after indirect read or indirect write by Trace operation" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SLWRW</sub>  
<div id="slwrw">

In <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit/-D6-6-3-Self-hosted-trace-extension-synchronization-rules?lang=en#vtncs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit/-D6-6-3-Self-hosted-trace-extension-synchronization-rules?lang=en#vtncs">R<sub>VTNCS</sub></a>, the second Context synchronization event CSE<sub>2</sub> is required to ensure the direct read B is not executed before the synchronization barrier TSB. <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-10-Synchronization-litmus-tests?lang=en#fig_mdfig_r_after_cse_top_w" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-10-Synchronization-litmus-tests?lang=en#fig_mdfig_r_after_cse_top_w">Figure D6-5</a> shows this.

<div id="fig_mdfig_r_after_cse_top_w" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D6-5 Direct read after indirect write by Trace operation</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b2c0?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b2c0" alt="Direct read after indirect write by Trace operation" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LPPFQ</sub>  
<div id="lppfq">

If the trace is not prohibited after the Context synchronization event, further trace operations might be generated that are not guaranteed to be synchronized by the `TSB CSYNC`. For <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-10-Synchronization-litmus-tests?lang=en#slwrw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-10-Synchronization-litmus-tests?lang=en#slwrw">I<sub>SLWRW</sub></a>, this applies to the first Context synchronization event CSE<sub>1</sub>.

Trace is prohibited at higher Exception levels than the owning Exception level. This means that if the PE takes an exception to a higher Exception level than the owning Exception level then trace is prohibited at by taking the exception.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NWRPJ</sub>  
<div id="nwrpj">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-10-Synchronization-litmus-tests?lang=en#fig_mdfig_mem_before_dsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-10-Synchronization-litmus-tests?lang=en#fig_mdfig_mem_before_dsb">Figure D6-6</a> shows <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-7-Trace-synchronization-and-memory-barriers?lang=en#dfhwv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-7-Trace-synchronization-and-memory-barriers?lang=en#dfhwv">R<sub>DFHWV</sub></a> for an explicit read or a write M<sub>1</sub> of a Location made by an instruction B in program order before DSB.

<div id="fig_mdfig_mem_before_dsb" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D6-6 Trace operation observing memory operation</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ea9?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ea9" alt="Trace operation observing memory operation" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JBRHG</sub>  
<div id="jbrhg">

If all of the following are true, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-7-Trace-synchronization-and-memory-barriers?lang=en#vlwdm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-7-Trace-synchronization-and-memory-barriers?lang=en#vlwdm">R<sub>VLWDM</sub></a> requires that a `DSB` with required access types of reads and writes does not complete until at least all reads or writes RW made by the Trace Buffer Unit for all trace operations t<sub>A</sub> relating to a traced instruction A are complete for the set of the observers in the required Shareability domain:

- Either A is executed in program order before a Context synchronization event CSE, or A is CSE.

- The PE is executing in a Trace Prohibited region after CSE.

- CSE is in program order before a Trace synchronization barrier TSB.

- TSB is executed in program order before the `DSB`.

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-10-Synchronization-litmus-tests?lang=en#fig_mdfig_mem_after_dsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-10-Synchronization-litmus-tests?lang=en#fig_mdfig_mem_after_dsb">Figure D6-7</a> shows a read or a write RW<sub>1</sub> of a Location made by the Trace Buffer Unit for a trace operation t<sub>A</sub> relating to a traced instruction A is complete and therefore will be Observed-by a read or a write RW<sub>2</sub> of the same Location made by an instruction B executed in program order after a `DSB ISH` instruction.

<div id="fig_mdfig_mem_after_dsb" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D6-7 Observation of Trace operation memory access</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aeaf?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aeaf" alt="Observation of Trace operation memory access" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WLLQH</sub>  
<div id="wllqh">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-8-Trace-of-Speculative-execution?lang=en#hcvvs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-8-Trace-of-Speculative-execution?lang=en#hcvvs">R<sub>HCVVS</sub></a> defines Trace synchronization for Speculative instructions.

For example, an indirect read r<sub>1</sub> of a System register made by a trace operation t<sub>S</sub> for a traced Speculative instruction S Reads-from a direct write W<sub>2</sub> to the same System register made by an instruction B, if all of the following are true:

- S is executed in speculative execution-order after a Resolved instruction A.

- A is executed in program order after a Context synchronization event CSE.

- B is executed in program order before CSE.

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-10-Synchronization-litmus-tests?lang=en#fig_mdfig_top_sr_after_cse" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-10-Synchronization-litmus-tests?lang=en#fig_mdfig_top_sr_after_cse">Figure D6-8</a> shows this.

<div id="fig_mdfig_top_sr_after_cse" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D6-8 Speculative indirect read or indirect write by Trace operation after direct write</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b0e0?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b0e0" alt="Speculative indirect read or indirect write by Trace operation after direct write" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JGXWM</sub>  
<div id="jgxwm">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-8-Trace-of-Speculative-execution?lang=en#hcvvs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-8-Trace-of-Speculative-execution?lang=en#hcvvs">R<sub>HCVVS</sub></a> defines Trace synchronization for Speculative instructions.

For example, if all of the following are true, a `DSB` with required access types of reads and writes does not complete until at least all reads or writes RW made by the Trace Buffer Unit for all trace operations t<sub>S</sub> relating to a traced Speculative instructions S are complete for the required Shareability domain:

- S is executed in speculative execution-order after a Resolved instruction A.

- A is executed in program order before a Context synchronization event CSE.

- S is not in speculative execution-order after CSE.

- CSE is in program order before a Trace synchronization barrier TSB.

- The PE is executing in a Trace Prohibited region after CSE.

- TSB is executed in program order before the `DSB`.

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-10-Synchronization-litmus-tests?lang=en#fig_mdfig_mem_after_dsb_s" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-10-Synchronization-litmus-tests?lang=en#fig_mdfig_mem_after_dsb_s">Figure D6-9</a> shows a read or a write RW<sub>1</sub> of a Location made by the Trace Buffer Unit for a trace operation t<sub>S</sub> relating to a traced Speculative instruction S is Complete and therefore will be Observed-by a read or a write RW<sub>2</sub> of the same Location made by an instruction B executed in program order after a `DSB ISH` instruction.

<div id="fig_mdfig_mem_after_dsb_s" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D6-9 Observation of Speculative Trace operation memory access</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8abbe?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8abbe" alt="Observation of Speculative Trace operation memory access" />

</div>

</div>

</div>
