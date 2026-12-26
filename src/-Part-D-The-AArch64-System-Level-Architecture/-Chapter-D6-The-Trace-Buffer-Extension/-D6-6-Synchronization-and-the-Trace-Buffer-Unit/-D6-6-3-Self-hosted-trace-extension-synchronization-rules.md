##### ​D6.6.3 Self-hosted trace extension
synchronization rules

##### D6.6.3 Self-hosted trace extension synchronization rules

<div class="documents-inline-definition-list">

I <sub>CMGRF</sub>  
<div id="cmgrf">

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_trf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_trf">FEAT_TRF</a> defines further rules for the `TSB CSYNC` instruction. In particular, how a `TSB CSYNC` instruction synchronizes direct reads and indirect writes to a System register with respect to indirect reads and indirect writes of the same System register made by trace operations.

These rules restate the synchronization behavior described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers?lang=en#beigfafg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers?lang=en#beigfafg">Memory barriers</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D3-AArch64-Self-hosted-Trace/-D3-4-Synchronization-in-self-hosted-trace?lang=en#babehbgd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D3-AArch64-Self-hosted-Trace/-D3-4-Synchronization-in-self-hosted-trace?lang=en#babehbgd">Synchronization in self-hosted trace</a>.

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit/-D6-6-3-Self-hosted-trace-extension-synchronization-rules?lang=en#tspxf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit/-D6-6-3-Self-hosted-trace-extension-synchronization-rules?lang=en#tspxf">R<sub>TSPXF</sub></a> is similar to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit/-D6-6-1-Trace-Synchronization-event?lang=en#zcdds" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit/-D6-6-1-Trace-Synchronization-event?lang=en#zcdds">R<sub>ZCDDS</sub></a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-9-Trace-in-Debug-state?lang=en#xqvzw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-9-Trace-in-Debug-state?lang=en#xqvzw">R<sub>XQVZW</sub></a>. However:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit/-D6-6-3-Self-hosted-trace-extension-synchronization-rules?lang=en#tspxf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit/-D6-6-3-Self-hosted-trace-extension-synchronization-rules?lang=en#tspxf">R<sub>TSPXF</sub></a> applies whether the `TSB CSYNC` operation is executed in a trace prohibited or trace allowed region, in both Non-debug state and Debug state. <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit/-D6-6-1-Trace-Synchronization-event?lang=en#zcdds" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit/-D6-6-1-Trace-Synchronization-event?lang=en#zcdds">R<sub>ZCDDS</sub></a> applies only when the `TSB CSYNC` is executed in a Trace Prohibited region and the PE is in Non-debug state, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-9-Trace-in-Debug-state?lang=en#xqvzw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-9-Trace-in-Debug-state?lang=en#xqvzw">R<sub>XQVZW</sub></a> applies only when the `TSB CSYNC` is executed when the trace unit is disabled and the PE is in Debug state.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit/-D6-6-3-Self-hosted-trace-extension-synchronization-rules?lang=en#tspxf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit/-D6-6-3-Self-hosted-trace-extension-synchronization-rules?lang=en#tspxf">R<sub>TSPXF</sub></a> applies only to System registers accessed by the trace unit as part of a trace operation. <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit/-D6-6-1-Trace-Synchronization-event?lang=en#zcdds" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit/-D6-6-1-Trace-Synchronization-event?lang=en#zcdds">R<sub>ZCDDS</sub></a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-9-Trace-in-Debug-state?lang=en#xqvzw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-9-Trace-in-Debug-state?lang=en#xqvzw">R<sub>XQVZW</sub></a> apply to all System register accesses made by the trace operation and includes indirect reads and indirect writes made by the Trace Buffer Unit.

See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit?lang=en#sxxqj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit?lang=en#sxxqj">R<sub>SXXQJ</sub></a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit?lang=en#ddlvc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit?lang=en#ddlvc">I<sub>DDLVC</sub></a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BFJKD</sub>  
<div id="bfjkd">

An indirect read r<sub>1</sub> of a System register made by a trace operation t<sub>A</sub> for a traced instruction A Reads-from a direct write W<sub>2</sub> to the same System register made by an instruction B if all of the following are true:

- A is executed in program order after a Context synchronization event CSE.

- B is executed in program order before CSE.

See also <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-10-Synchronization-litmus-tests?lang=en#fvbpf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-10-Synchronization-litmus-tests?lang=en#fvbpf">I<sub>FVBPF</sub></a>.

</div>

</div>

<div class="documents-inline-definition-list">

S <sub>YPWVJ</sub>  
<div id="ypwvj">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit/-D6-6-3-Self-hosted-trace-extension-synchronization-rules?lang=en#bfjkd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit/-D6-6-3-Self-hosted-trace-extension-synchronization-rules?lang=en#bfjkd">R<sub>BFJKD</sub></a> means that, if the PE enters a region where tracing is allowed by executing a Context synchronization event, such as an `ERET` instruction when <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.EOS is 1, then all indirect reads and writes of System registers made by trace operations generated after entering the tracing allowed region will observe the values in those System registers written by direct writes before the Context synchronization event.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MJQXM</sub>  
<div id="mjqxm">

An indirect write w<sub>1</sub> of a System register made by a trace operation t<sub>A</sub> for a traced instruction A is Coherence-after a direct write W<sub>2</sub> of the same System register made by an instruction B if all of the following are true:

- A is executed in program order after a Context synchronization event CSE.

- B is executed in program order before CSE.

See also <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-10-Synchronization-litmus-tests?lang=en#fvbpf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-10-Synchronization-litmus-tests?lang=en#fvbpf">I<sub>FVBPF</sub></a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TSPXF</sub>  
<div id="tspxf">

A direct write W<sub>2</sub> to a System register made by an instruction B is Coherence-after an indirect read or indirect write rw<sub>1</sub> of the same System register made by the trace unit as part of a trace operation t<sub>A</sub> for a traced instruction A if all of the following are true:

- Either A is executed in program order before a Context synchronization event CSE, or A is CSE.

- CSE is in program order before a Trace synchronization barrier TSB.

- B is executed in program order after TSB.

See also <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-10-Synchronization-litmus-tests?lang=en#mqtrq" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-10-Synchronization-litmus-tests?lang=en#mqtrq">I<sub>MQTRQ</sub></a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VTNCS</sub>  
<div id="vtncs">

A direct read R<sub>2</sub> of a System register made by an instruction B Reads-from an indirect write w<sub>1</sub> to the same System register made by a trace operation t<sub>A</sub> for a traced instruction A if all of the following are true:

- Either A is executed in program order before a first Context synchronization event CSE<sub>1</sub>, or A is CSE<sub>1</sub>.

- CSE<sub>1</sub> is in program order before a Trace synchronization barrier TSB.

- TSB is executed in program order before a second Context synchronization event CSE<sub>2</sub>.

- B is executed in program order after CSE<sub>2</sub>.

See also <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-10-Synchronization-litmus-tests?lang=en#slwrw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-10-Synchronization-litmus-tests?lang=en#slwrw">I<sub>SLWRW</sub></a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NNRHD</sub>  
<div id="nnrhd">

An instruction A in program-order after a direct write W that modifies one of the trace filter controls, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-73-TRFCR-EL1--Trace-Filter-Control-Register--EL1-?lang=en#reg_aarch64_trfcr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-73-TRFCR-EL1--Trace-Filter-Control-Register--EL1-?lang=en#reg_aarch64_trfcr_el1">TRFCR_EL1</a>.{E1TRE, E0TRE} and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-74-TRFCR-EL2--Trace-Filter-Control-Register--EL2-?lang=en#reg_aarch64_trfcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-74-TRFCR-EL2--Trace-Filter-Control-Register--EL2-?lang=en#reg_aarch64_trfcr_el2">TRFCR_EL2</a>.{E2TRE, E0HTRE}, Reads-from W when determining whether A should generate a trace operation, if there is no intervening direct write to the same register and any of the following is true:

- A is in program-order after a Context synchronization event CSE and CSE is in program-order after W.

- An instruction B Reads-from W when determining whether B should generate a trace operation, and A is in program-order after B.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VKRGM</sub>  
<div id="vkrgm">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit/-D6-6-3-Self-hosted-trace-extension-synchronization-rules?lang=en#nnrhd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension/-D6-6-Synchronization-and-the-Trace-Buffer-Unit/-D6-6-3-Self-hosted-trace-extension-synchronization-rules?lang=en#nnrhd">R<sub>NNRHD</sub></a> means that for the instructions between a direct write to one of the trace filter controls to either enable or disable trace at the current Exception level and a following Context synchronization event, although it is <span class="small">UNPREDICTABLE</span> whether each instruction observes the old or new values of the trace filter controls, once one instruction has observed the new value, all subsequent instructions also observe the new value.

However this might not happen, and all instructions might observe the old values until the Context synchronization event occurs.

This guarantees that trace switches either on and off cleanly, and is required by Program Flow Trace protocols.

</div>

</div>
