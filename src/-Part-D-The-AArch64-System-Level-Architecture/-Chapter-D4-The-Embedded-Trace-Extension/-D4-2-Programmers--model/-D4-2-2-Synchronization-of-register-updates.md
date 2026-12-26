##### ​D4.2.2 Synchronization of register
updates

##### D4.2.2 Synchronization of register updates

###### D4.2.2.1 System registers

<div class="documents-inline-definition-list">

I <sub>KWCGH</sub>  
<div id="kwcgh">

As defined in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-2-General-behavior-of-accesses-to-the-AArch64-System-registers?lang=en#beibiibd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-2-General-behavior-of-accesses-to-the-AArch64-System-registers?lang=en#beibiibd">Synchronization requirements for AArch64 System registers</a>, direct writes to trace unit registers are only guaranteed to be visible to execution after a subsequent Context synchronization event, which consists of one of the following:

- Taking an exception.

- Returning from an exception.

- Performing an Instruction Synchronization Barrier operation.

- Exit from Debug state.

- Executing a `DCPS` instruction in Debug state.

- Executing a `DRPS` instruction in Debug state.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PNZZH</sub>  
<div id="pnzzh">

Direct reads of trace unit registers while the trace unit is not in the Stable or Idle states are not guaranteed to contain the results of the trace operation of execution previous to the direct read operation.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QPVJQ</sub>  
<div id="qpvjq">

As defined in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-2-General-behavior-of-accesses-to-the-AArch64-System-registers?lang=en#beibiibd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-2-General-behavior-of-accesses-to-the-AArch64-System-registers?lang=en#beibiibd">Synchronization requirements for AArch64 System registers</a>, a direct write to a register using the same register number that was used by a previous System instruction to write it, the final result is the value of the second write, without requiring any context synchronization between the two write instructions.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WLGQK</sub>  
<div id="wlgqk">

As defined in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-2-General-behavior-of-accesses-to-the-AArch64-System-registers?lang=en#beibiibd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-2-General-behavior-of-accesses-to-the-AArch64-System-registers?lang=en#beibiibd">Synchronization requirements for AArch64 System registers</a>, a direct read of a register using the same register number that was used by an earlier direct write is guaranteed to observe the value that was written, without requiring any context synchronization between the write and read instructions.

</div>

</div>

<div class="documents-inline-definition-list">

S <sub>HSXGZ</sub>  
<div id="hsxgz">

Context synchronization events are important when changing the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-51-TRCPRGCTLR--Trace-Programming-Control-Register?lang=en#reg_aarch64_trcprgctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-51-TRCPRGCTLR--Trace-Programming-Control-Register?lang=en#reg_aarch64_trcprgctlr">TRCPRGCTLR</a>.EN or when changing the OS Lock. After writing to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-51-TRCPRGCTLR--Trace-Programming-Control-Register?lang=en#reg_aarch64_trcprgctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-51-TRCPRGCTLR--Trace-Programming-Control-Register?lang=en#reg_aarch64_trcprgctlr">TRCPRGCTLR</a> to change the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-51-TRCPRGCTLR--Trace-Programming-Control-Register?lang=en#reg_aarch64_trcprgctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-51-TRCPRGCTLR--Trace-Programming-Control-Register?lang=en#reg_aarch64_trcprgctlr">TRCPRGCTLR</a>.EN, one read of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-62-TRCSTATR--Trace-Status-Register?lang=en#reg_aarch64_trcstatr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-62-TRCSTATR--Trace-Status-Register?lang=en#reg_aarch64_trcstatr">TRCSTATR</a> is required before programming any other registers. A Context synchronization event is required between writing to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-51-TRCPRGCTLR--Trace-Programming-Control-Register?lang=en#reg_aarch64_trcprgctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-51-TRCPRGCTLR--Trace-Programming-Control-Register?lang=en#reg_aarch64_trcprgctlr">TRCPRGCTLR</a> and reading <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-62-TRCSTATR--Trace-Status-Register?lang=en#reg_aarch64_trcstatr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-62-TRCSTATR--Trace-Status-Register?lang=en#reg_aarch64_trcstatr">TRCSTATR</a>. If multiple reads of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-62-TRCSTATR--Trace-Status-Register?lang=en#reg_aarch64_trcstatr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-62-TRCSTATR--Trace-Status-Register?lang=en#reg_aarch64_trcstatr">TRCSTATR</a> are required, a Context synchronization event is required between each read of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-62-TRCSTATR--Trace-Status-Register?lang=en#reg_aarch64_trcstatr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-62-TRCSTATR--Trace-Status-Register?lang=en#reg_aarch64_trcstatr">TRCSTATR</a> to ensure any change to the trace unit state is observed.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WPWWS</sub>  
<div id="wpwws">

When indirect writes or external writes to the registers in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-2-Programmers--model/-D4-2-2-Synchronization-of-register-updates?lang=en#tbl_mdtbl_regobserve" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-2-Programmers--model/-D4-2-2-Synchronization-of-register-updates?lang=en#tbl_mdtbl_regobserve">Table D4-2</a> occur, both of the following can observe the writes:

- Direct reads in finite time without explicit synchronization.

- Subsequent indirect reads without explicit synchronization.

<div>

| Register                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | Notes                                          |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------|
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-21-TRCCLAIMSET--Trace-Claim-Tag-Set-Register?lang=en#reg_aarch64_trcclaimset" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-21-TRCCLAIMSET--Trace-Claim-Tag-Set-Register?lang=en#reg_aarch64_trcclaimset">TRCCLAIMSET</a>                                                                                 | Claim Tag Set Register                         |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-20-TRCCLAIMCLR--Trace-Claim-Tag-Clear-Register?lang=en#reg_aarch64_trcclaimclr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-20-TRCCLAIMCLR--Trace-Claim-Tag-Clear-Register?lang=en#reg_aarch64_trcclaimclr">TRCCLAIMCLR</a>                                                                             | Claim Tag Clear Register                       |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-24-TRCCNTVR-n---Trace-Counter-Value-Register--n---n---0---3?lang=en#reg_aarch64_trccntvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-24-TRCCNTVR-n---Trace-Counter-Value-Register--n---n---0---3?lang=en#reg_aarch64_trccntvrn">TRCCNTVR&lt;n&gt;</a>                                                 | Counter Value Register \<n\>                   |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-57-TRCSEQSTR--Trace-Sequencer-State-Register?lang=en#reg_aarch64_trcseqstr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-57-TRCSEQSTR--Trace-Sequencer-State-Register?lang=en#reg_aarch64_trcseqstr">TRCSEQSTR</a>                                                                                       | Sequencer State Register                       |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-59-TRCSSCSR-n---Trace-Single-shot-Comparator-Control-Status-Register--n---n---0---7?lang=en#reg_aarch64_trcsscsrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-59-TRCSSCSR-n---Trace-Single-shot-Comparator-Control-Status-Register--n---n---0---7?lang=en#reg_aarch64_trcsscsrn">TRCSSCSR&lt;n&gt;</a> | Single-shot Comparator Control Status Register |

Table D4-2 Registers with a guarantee of observability

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JQTMC</sub>  
<div id="jqtmc">

When the trace unit becomes enabled or disabled as a result of a direct write, for any instruction in program order before the direct write, the new state of the trace unit does not affect trace operations.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KNQWS</sub>  
<div id="knqws">

When the trace unit becomes enabled or disabled as a result of a direct write, for any instruction after a Context synchronization event in program order after the direct write, the new state of the trace unit takes effect for any trace operations.

> #### Note
>
> The registers which control whether the trace unit is enabled or disabled are:
>
> - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-51-TRCPRGCTLR--Trace-Programming-Control-Register?lang=en#reg_aarch64_trcprgctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-51-TRCPRGCTLR--Trace-Programming-Control-Register?lang=en#reg_aarch64_trcprgctlr">TRCPRGCTLR</a>.
>
> - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-27-OSLAR-EL1--OS-Lock-Access-Register?lang=en#reg_aarch64_oslar_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-27-OSLAR-EL1--OS-Lock-Access-Register?lang=en#reg_aarch64_oslar_el1">OSLAR_EL1</a>.

</div>

</div>

<div class="documents-inline-definition-list">

S <sub>YKGMP</sub>  
<div id="ykgmp">

Arm recommends that a Context synchronization event is executed after programming the Trace Unit registers, to ensure that all updates are synchronized to the trace unit before normal code execution resumes.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WZQWC</sub>  
<div id="wzqwc">

When a Context synchronization event occurs while the trace unit is in the Idle or Stable states, and at no other time, indirect writes to the trace unit registers are guaranteed to be visible to direct reads.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GQKGX</sub>  
<div id="gqkgx">

When either of the following events occurs, and at no other time, indirect writes to the trace unit registers are guaranteed to be visible to indirect reads or external reads:

- The trace unit transitions into the Stable state.

- The trace unit transitions into the Idle state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XLXQL</sub>  
<div id="xlxql">

The trace unit functions perform indirect writes to the registers and indirect reads from the registers in architectural order.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RCKQJ</sub>  
<div id="rckqj">

See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-1-About-the-Embedded-Trace-Extension/-D4-1-6-Trace-unit-programming-states?lang=en#mdsec_trace_unit_programming_states" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-1-About-the-Embedded-Trace-Extension/-D4-1-6-Trace-unit-programming-states?lang=en#mdsec_trace_unit_programming_states">Trace unit programming states</a> for more details on programming the trace unit.

</div>

</div>

###### D4.2.2.2 External debugger registers

<div class="documents-inline-definition-list">

I <sub>KNWDX</sub>  
<div id="knwdx">

As defined in the <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-3-Synchronization-of-changes-to-the-external-debug-registers?lang=en#ciheghgh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-3-Synchronization-of-changes-to-the-external-debug-registers?lang=en#ciheghgh">Synchronization of changes to the external debug registers</a>, this section refers to accesses from the external debug interface as *external reads* and *external writes*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HMNWB</sub>  
<div id="hmnwb">

As defined in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-3-Synchronization-of-changes-to-the-external-debug-registers?lang=en#ciheghgh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-3-Synchronization-of-changes-to-the-external-debug-registers?lang=en#ciheghgh">Synchronization of changes to the external debug registers</a>, explicit synchronization is not required for an external read or an external write by an external agent to be observable to a following external read or external write by that agent to the same register using the same address, so explicit synchronization is never required for registers that are accessible only in the external debug interface.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YXWFD</sub>  
<div id="yxwfd">

As defined in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-3-Synchronization-of-changes-to-the-external-debug-registers?lang=en#ciheghgh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-3-Synchronization-of-changes-to-the-external-debug-registers?lang=en#ciheghgh">Synchronization of changes to the external debug registers</a>, when an external write to a register using the same register number that was used by a previous external write is performed, the final result is the value of the second write, without requiring any context synchronization between the two write accesses.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PGTLX</sub>  
<div id="pgtlx">

The trace unit does not require explicit synchronization for an external write to be visible to indirect reads.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DYRZC</sub>  
<div id="dyrzc">

The trace unit does not require explicit synchronization for an external write to be visible to subsequent external reads.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RDFSX</sub>  
<div id="rdfsx">

As defined in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-3-Synchronization-of-changes-to-the-external-debug-registers?lang=en#ciheghgh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-3-Synchronization-of-changes-to-the-external-debug-registers?lang=en#ciheghgh">Synchronization of changes to the external debug registers</a>, explicit synchronization is required for an external write to be visible to direct reads.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MMYRJ</sub>  
<div id="mmyrj">

While the trace unit is in the Stable or Idle states, the trace unit does not require explicit synchronization for indirect writes to be visible to external reads.

</div>

</div>

###### D4.2.2.3 Synchronization and the authentication interface

<div class="documents-inline-definition-list">

R <sub>WYWMJ</sub>  
<div id="wywmj">

Changes to the authentication interface are indirect writes to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-13-TRCAUTHSTATUS--Trace-Authentication-Status-Register?lang=en#reg_aarch64_trcauthstatus" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-13-TRCAUTHSTATUS--Trace-Authentication-Status-Register?lang=en#reg_aarch64_trcauthstatus">TRCAUTHSTATUS</a> by the controller of the authentication interface. It is <span class="small">IMPLEMENTATION DEFINED</span> whether a change on the authentication interface is guaranteed to be observable to an external read of the register only after a Context synchronization event or in finite time.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XVVKN</sub>  
<div id="xvvkn">

For more information, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-3-Synchronization-of-changes-to-the-external-debug-registers/-H8-3-1-Synchronization-and-the-authentication-interface?lang=en#cihibefh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers/-H8-3-Synchronization-of-changes-to-the-external-debug-registers/-H8-3-1-Synchronization-and-the-authentication-interface?lang=en#cihibefh">Synchronization and the authentication interface</a>.

</div>

</div>
