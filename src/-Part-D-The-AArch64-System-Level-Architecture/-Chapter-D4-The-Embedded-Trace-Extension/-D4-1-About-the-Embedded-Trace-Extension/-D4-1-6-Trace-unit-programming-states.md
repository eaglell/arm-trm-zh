##### ​D4.1.6 Trace unit programming
states

##### D4.1.6 Trace unit programming states

<div class="documents-inline-definition-list">

R <sub>WMGGP</sub>  
<div id="wmggp">

The trace unit is always in one of the states shown in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-1-About-the-Embedded-Trace-Extension/-D4-1-6-Trace-unit-programming-states?lang=en#fig_mdfig_progstates" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-1-About-the-Embedded-Trace-Extension/-D4-1-6-Trace-unit-programming-states?lang=en#fig_mdfig_progstates">Figure D4-1</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-1-About-the-Embedded-Trace-Extension/-D4-1-6-Trace-unit-programming-states?lang=en#tbl_mdtbl_progstates" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-1-About-the-Embedded-Trace-Extension/-D4-1-6-Trace-unit-programming-states?lang=en#tbl_mdtbl_progstates">Table D4-1</a>.

<div id="fig_mdfig_progstates" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D4-1 Trace unit programming states</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b224?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b224" alt="Trace unit programming states" />

</div>

<div>

| State    | TRCSTATR.IDLE | TRCSTATR.PMSTABLE                  | Trace unit enabled |
|----------|---------------|------------------------------------|--------------------|
| Idle     | `0b1`         | `0b1`                              | No                 |
| Enabling | `0b1`         | <span class="small">UNKNOWN</span> | Yes                |
| Running  | `0b0`         | <span class="small">UNKNOWN</span> | Yes                |
| Unstable | `0b0`         | `0b0`                              | No                 |
| Stable   | `0b0`         | `0b1`                              | No                 |

Table D4-1 Trace unit programming states

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DXFFN</sub>  
<div id="dxffn">

When the trace unit becomes enabled, the trace unit transitions from the Idle state to the Enabling state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZFPHC</sub>  
<div id="zfphc">

The trace unit transitions from the Enabling state to the Running state in a finite amount of time.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TZSRP</sub>  
<div id="tzsrp">

When the trace unit becomes disabled, the trace unit transitions from the Running state to the Unstable state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CZHWF</sub>  
<div id="czhwf">

The trace unit transitions from the Unstable state to the Stable state in a finite amount of time.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BPTKT</sub>  
<div id="bptkt">

While the trace unit is in the Stable and Idle states, the states of the following fields do not change other than by direct writes or external writes:

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-75-TRCVICTLR--Trace-ViewInst-Main-Control-Register?lang=en#reg_ext_trcvictlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-75-TRCVICTLR--Trace-ViewInst-Main-Control-Register?lang=en#reg_ext_trcvictlr">TRCVICTLR</a>.SSSTATUS.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-66-TRCSEQSTR--Trace-Sequencer-State-Register?lang=en#reg_ext_trcseqstr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-66-TRCSEQSTR--Trace-Sequencer-State-Register?lang=en#reg_ext_trcseqstr">TRCSEQSTR</a>.STATE.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-18-TRCCNTVR-n---Trace-Counter-Value-Register--n---n---0---3?lang=en#reg_ext_trccntvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-18-TRCCNTVR-n---Trace-Counter-Value-Register--n---n---0---3?lang=en#reg_ext_trccntvrn">TRCCNTVR&lt;n&gt;</a>.VALUE.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-68-TRCSSCSR-n---Trace-Single-shot-Comparator-Control-Status-Register--n---n---0---7?lang=en#reg_ext_trcsscsrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-68-TRCSSCSR-n---Trace-Single-shot-Comparator-Control-Status-Register--n---n---0---7?lang=en#reg_ext_trcsscsrn">TRCSSCSR&lt;n&gt;</a>.STATUS.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-63-TRCRSR--Trace-Resources-Status-Register?lang=en#reg_ext_trcrsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-63-TRCRSR--Trace-Resources-Status-Register?lang=en#reg_ext_trcrsr">TRCRSR</a>.EVENT.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-63-TRCRSR--Trace-Resources-Status-Register?lang=en#reg_ext_trcrsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-63-TRCRSR--Trace-Resources-Status-Register?lang=en#reg_ext_trcrsr">TRCRSR</a>.EXTIN.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-63-TRCRSR--Trace-Resources-Status-Register?lang=en#reg_ext_trcrsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-63-TRCRSR--Trace-Resources-Status-Register?lang=en#reg_ext_trcrsr">TRCRSR</a>.TA.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TDLZL</sub>  
<div id="tdlzl">

The trace unit programmers’ model state can be safely read when in any of the Stable or Idle states.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TRZCP</sub>  
<div id="trzcp">

When the trace unit becomes fully idle and both of the following are true, the trace unit transitions from the Stable state to the Idle state:

- The trace unit is drained of any trace.

- With the exception of the programming interfaces, all external interfaces on the trace unit are quiescent.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RWYQD</sub>  
<div id="rwyqd">

While the trace unit is not in the Idle state, direct writes and external writes to the trace unit registers are <span class="small">CONSTRAINED UNPREDICTABLE</span>, except for the following registers:

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-60-TRCPRGCTLR--Trace-Programming-Control-Register?lang=en#reg_ext_trcprgctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-60-TRCPRGCTLR--Trace-Programming-Control-Register?lang=en#reg_ext_trcprgctlr">TRCPRGCTLR</a>.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-15-TRCCLAIMSET--Trace-Claim-Tag-Set-Register?lang=en#reg_ext_trcclaimset" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-15-TRCCLAIMSET--Trace-Claim-Tag-Set-Register?lang=en#reg_ext_trcclaimset">TRCCLAIMSET</a>.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-14-TRCCLAIMCLR--Trace-Claim-Tag-Clear-Register?lang=en#reg_ext_trcclaimclr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-14-TRCCLAIMCLR--Trace-Claim-Tag-Clear-Register?lang=en#reg_ext_trcclaimclr">TRCCLAIMCLR</a>.

This <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior is one of the following:

- The write is ignored.

- The register takes an <span class="small">UNKNOWN</span> value.

The trace byte stream might also be corrupted and analysis of the byte stream might be impossible.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MDZDN</sub>  
<div id="mdzdn">

While the trace unit is not in the Idle or Running states, changing the value of <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-60-TRCPRGCTLR--Trace-Programming-Control-Register?lang=en#reg_ext_trcprgctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-60-TRCPRGCTLR--Trace-Programming-Control-Register?lang=en#reg_ext_trcprgctlr">TRCPRGCTLR</a>.EN is <span class="small">CONSTRAINED UNPREDICTABLE</span>.

This <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior is one of the following:

- The write is ignored.

- The register takes an <span class="small">UNKNOWN</span> value.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PRQRD</sub>  
<div id="prqrd">

For more information, see:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-2-System-behaviors?lang=en#mdsec_trace_unit_enabling" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-2-System-behaviors?lang=en#mdsec_trace_unit_enabling">Behavior on enabling</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-2-System-behaviors?lang=en#mdsec_trace_unit_disabling" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-2-System-behaviors?lang=en#mdsec_trace_unit_disabling">Behavior on disabling</a>.

- Access permissions on the corresponding register page.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FJPCN</sub>  
<div id="fjpcn">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-1-About-the-Embedded-Trace-Extension/-D4-1-6-Trace-unit-programming-states?lang=en#fig_mdfig_externalprogrammingprocedure" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-1-About-the-Embedded-Trace-Extension/-D4-1-6-Trace-unit-programming-states?lang=en#fig_mdfig_externalprogrammingprocedure">Figure D4-2</a> shows the procedure that must be used when programming the trace unit registers using the external debug interface.

<div id="fig_mdfig_externalprogrammingprocedure" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D4-2 External debug interface programming procedure</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac11?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac11" alt="External debug interface programming procedure" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZGJRF</sub>  
<div id="zgjrf">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-1-About-the-Embedded-Trace-Extension/-D4-1-6-Trace-unit-programming-states?lang=en#fig_mdfig_systemprogrammingprocedure" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-1-About-the-Embedded-Trace-Extension/-D4-1-6-Trace-unit-programming-states?lang=en#fig_mdfig_systemprogrammingprocedure">Figure D4-3</a> shows the procedure that is used when programming the trace unit registers using the System instruction interface.

<div id="fig_mdfig_systemprogrammingprocedure" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D4-3 System instruction programming procedure</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aba3?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aba3" alt="System instruction programming procedure" />

</div>

</div>

</div>
