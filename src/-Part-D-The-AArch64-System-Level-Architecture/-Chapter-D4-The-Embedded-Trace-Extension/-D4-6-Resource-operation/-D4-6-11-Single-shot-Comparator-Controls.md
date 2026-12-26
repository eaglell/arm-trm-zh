##### ​D4.6.11 Single-shot Comparator
Controls

##### D4.6.11 Single-shot Comparator Controls

<div class="documents-inline-definition-list">

I <sub>QSKXC</sub>  
<div id="qskxc">

If a trace unit is exposed to speculative execution when Address Comparators are used to activate resource events in the trace unit, then those resource events might be activated when speculative execution occurs:

- A Single Address Comparator might signal a match on speculative execution.

- An Address Range Comparator might signal a match on speculative execution.

For example, this means that if an Address Comparator is used to activate a Counter or assert an External Output, then that Counter might decrement, or that External Output might become asserted, as a result of speculative execution. The Single-shot Comparator Controls for Address Comparators make it possible for resource events in the trace unit to be activated based only on non-speculative execution, that is, only on architectural execution.

A trace unit can provide up to eight Single-shot Comparator Controls. Each Single-shot Comparator Control can be used with one or more Address Comparators.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TLFLF</sub>  
<div id="tlflf">

Single-shot Comparator Controls can be used as a trace unit resource, to activate trace unit resource events. For example, a Single-shot Comparator Control can be selected to:

- Enable or reload a trace unit Counter.

- Initiate a transition in the trace unit Sequencer state machine.

- Assert an External Output.

A Single-shot Comparator Control can therefore, if programmed to assert an External Output, be used to indicate to a trace analyzer that a particular instruction has been resolved for execution. This means that a trace analyzer can start or stop trace capture that is based on the architectural execution of that instruction.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RBMXW</sub>  
<div id="rbmxw">

If a trace unit contains one or more Address Comparators, Arm recommends that at least one Single-shot Comparator Control is implemented.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VNBPG</sub>  
<div id="vnbpg">

A Single-shot Comparator Control works in the following way:

1.  One or more Address Comparators are selected by using the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-58-TRCSSCCR-n---Trace-Single-shot-Comparator-Control-Register--n---n---0---7?lang=en#reg_aarch64_trcssccrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-58-TRCSSCCR-n---Trace-Single-shot-Comparator-Control-Register--n---n---0---7?lang=en#reg_aarch64_trcssccrn">TRCSSCCR&lt;n&gt;</a> for the Single-shot Comparator Control. The selected Address Comparators can be all Single Address Comparators, all Address Range Comparators, or a combination of both.

2.  When one of the selected Address Comparators matches, then when the instruction is confirmed to have architecturally executed, the Single-shot Comparator Control fires.

When a selected Address Comparator matches, but the instruction is confirmed to have not architecturally executed, the Single-shot Comparator Control does not fire.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XVVYX</sub>  
<div id="xvvyx">

When an instruction which matches an Address Comparator is confirmed to have architecturally executed, and the Address Comparator is selected by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-58-TRCSSCCR-n---Trace-Single-shot-Comparator-Control-Register--n---n---0---7?lang=en#reg_aarch64_trcssccrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-58-TRCSSCCR-n---Trace-Single-shot-Comparator-Control-Register--n---n---0---7?lang=en#reg_aarch64_trcssccrn">TRCSSCCR&lt;n&gt;</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-59-TRCSSCSR-n---Trace-Single-shot-Comparator-Control-Status-Register--n---n---0---7?lang=en#reg_aarch64_trcsscsrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-59-TRCSSCSR-n---Trace-Single-shot-Comparator-Control-Status-Register--n---n---0---7?lang=en#reg_aarch64_trcsscsrn">TRCSSCSR&lt;n&gt;</a>.STATUS is 0 or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-58-TRCSSCCR-n---Trace-Single-shot-Comparator-Control-Register--n---n---0---7?lang=en#reg_aarch64_trcssccrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-58-TRCSSCCR-n---Trace-Single-shot-Comparator-Control-Register--n---n---0---7?lang=en#reg_aarch64_trcssccrn">TRCSSCCR&lt;n&gt;</a>.RST is 1, the Single-shot Comparator Control \<n\> fires.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XFJGB</sub>  
<div id="xfjgb">

When a <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-488-TSB?lang=en#isa_tsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-488-TSB?lang=en#isa_tsb"><code>TSB CSYNC</code></a> instruction is executed while a Single-shot Comparator Control is programmed to fire due to the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-488-TSB?lang=en#isa_tsb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-488-TSB?lang=en#isa_tsb"><code>TSB CSYNC</code></a> instruction, only when the related Trace synchronization event has completed, the Single-shot Comparator fires.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SWNFV</sub>  
<div id="swnfv">

When a Single-shot Comparator Control fires, the trace unit considers this an indirect write to set <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-59-TRCSSCSR-n---Trace-Single-shot-Comparator-Control-Status-Register--n---n---0---7?lang=en#reg_aarch64_trcsscsrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-59-TRCSSCSR-n---Trace-Single-shot-Comparator-Control-Status-Register--n---n---0---7?lang=en#reg_aarch64_trcsscsrn">TRCSSCSR&lt;n&gt;</a>.STATUS to 1.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GBDCK</sub>  
<div id="gbdck">

While the resources are in the Paused state, when the conditions for a Single-shot Comparator Control to fire are met:

- If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-58-TRCSSCCR-n---Trace-Single-shot-Comparator-Control-Register--n---n---0---7?lang=en#reg_aarch64_trcssccrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-58-TRCSSCCR-n---Trace-Single-shot-Comparator-Control-Register--n---n---0---7?lang=en#reg_aarch64_trcssccrn">TRCSSCCR&lt;n&gt;</a>.RST is 1 or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-59-TRCSSCSR-n---Trace-Single-shot-Comparator-Control-Status-Register--n---n---0---7?lang=en#reg_aarch64_trcsscsrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-59-TRCSSCSR-n---Trace-Single-shot-Comparator-Control-Status-Register--n---n---0---7?lang=en#reg_aarch64_trcsscsrn">TRCSSCSR&lt;n&gt;</a>.STATUS is 0 then <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-59-TRCSSCSR-n---Trace-Single-shot-Comparator-Control-Status-Register--n---n---0---7?lang=en#reg_aarch64_trcsscsrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-59-TRCSSCSR-n---Trace-Single-shot-Comparator-Control-Status-Register--n---n---0---7?lang=en#reg_aarch64_trcsscsrn">TRCSSCSR&lt;n&gt;</a>.PENDING is indirectly written to 1.

- If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-58-TRCSSCCR-n---Trace-Single-shot-Comparator-Control-Register--n---n---0---7?lang=en#reg_aarch64_trcssccrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-58-TRCSSCCR-n---Trace-Single-shot-Comparator-Control-Register--n---n---0---7?lang=en#reg_aarch64_trcssccrn">TRCSSCCR&lt;n&gt;</a>.RST is 0 and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-59-TRCSSCSR-n---Trace-Single-shot-Comparator-Control-Status-Register--n---n---0---7?lang=en#reg_aarch64_trcsscsrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-59-TRCSSCSR-n---Trace-Single-shot-Comparator-Control-Status-Register--n---n---0---7?lang=en#reg_aarch64_trcsscsrn">TRCSSCSR&lt;n&gt;</a>.STATUS is 1 then <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-59-TRCSSCSR-n---Trace-Single-shot-Comparator-Control-Status-Register--n---n---0---7?lang=en#reg_aarch64_trcsscsrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-59-TRCSSCSR-n---Trace-Single-shot-Comparator-Control-Status-Register--n---n---0---7?lang=en#reg_aarch64_trcsscsrn">TRCSSCSR&lt;n&gt;</a>.PENDING is either indirectly written to 1 or is unchanged.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NKKSN</sub>  
<div id="nkksn">

When the trace unit becomes disabled and an Address Comparator selected by a Single-shot Comparator Control has matched on an instruction that is still speculative, the Single-shot Comparator Control does not fire.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DQZSD</sub>  
<div id="dqzsd">

When tracing becomes prohibited and an Address Comparator selected by a Single-shot Comparator Control has matched on an instruction that is still speculative, the Single-shot Comparator Control waits until the instruction speculation is resolved and fires if the instruction is architecturally executed.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VTWXJ</sub>  
<div id="vtwxj">

While a Single-shot Comparator Control is used for instruction address comparisons, when the conditions for the Single-shot Comparator Control to fire are met, the Single-shot Comparator Control fires, regardless of whether either of the following are true:

- The instruction fails its condition code check.

- The instruction is a failed store-exclusive operation.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XZKFW</sub>  
<div id="xzkfw">

When a Single-shot Comparator Control is used to activate a resource event, the resource event might not become activated until some time after the trace unit has traced the instruction. This is because although the trace unit traces the instruction it is executed, the PE might not confirm whether the instruction was architecturally executed or canceled because of mis-speculation until some time later, and therefore the Single-shot Comparator Control might not fire until some time later.

</div>

</div>

###### D4.6.11.1 Single-shot Comparator Control modes

<div class="documents-inline-definition-list">

I <sub>XZJSV</sub>  
<div id="xzjsv">

Each Single-shot Comparator Control operates in one of the following modes:

- Single-shot mode: The Single-shot Comparator Control only fires once. That is, after it has fired, it never fires again.

- Multi-shot mode: The Single-shot Comparator Control resets after each time it fires. That is, it can fire again when a selected Address Comparator next signals an address match for an instruction is architecturally executed.

TRCSSCCR\<n\>.RST selects the mode.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KJBCH</sub>  
<div id="kjbch">

While a Single-shot Comparator Control is in multi-shot mode, when the Single-shot Comparator Control fires, it fires for a maximum of one processor clock cycle.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SNDBZ</sub>  
<div id="sndbz">

While a Single-shot Comparator Control is in multi-shot mode, when multiple of the comparators selected for the Single-shot Comparator Control match in close succession, only the first match is guaranteed to cause the Single-shot Comparator Control to fire.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HSGTY</sub>  
<div id="hsgty">

Examples of multiple comparator matches in close succession include:

- More than one of the Address Comparators that are selected signal an address match simultaneously.

- One Address Comparator matches multiple times while a first match is still waiting to be resolved.

</div>

</div>

###### D4.6.11.2 Operation while in Paused state

<div class="documents-inline-definition-list">

I <sub>SPQLS</sub>  
<div id="spqls">

The resolution of a speculative instruction might occur after the PE has entered a Trace Prohibited region and the resources have entered the Paused state. If the conditions for the Single-shot Comparator Control to fire are met while the resources are in the Paused state, then the Single-shot Comparator Control resource event is delayed to ensure that the Single-shot Comparator Control resource event is seen.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TQHNK</sub>  
<div id="tqhnk">

While the resources are in the Paused state, the Single-shot Comparator Controls do not fire.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PVRGR</sub>  
<div id="pvrgr">

When the resources enter the Running state while TRCSSCSR\<n\>.PENDING is 1, the following occur:

- If TRCSSCCR\<n\>.RST is 1 or TRCSSCSR\<n\>.STATUS is 0, the Single-shot Comparator Control fires.

- TRCSSCSR\<n\>.PENDING is indirectly written to 0.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DMGDY</sub>  
<div id="dmgdy">

Some implementations might have no scenarios where TRCSSCSR\<n\>.PENDING can be set to 1 by an indirect write by the trace unit, in particular if the trace unit is not exposed to any speculative execution. However all implementations support software setting TRCSSCSR\<n\>.PENDING to 1, and the Single-shot Comparator fires when the trace unit enters the Running state. This behavior ensures the state from one trace unit can be migrated to a different trace unit.

</div>

</div>
