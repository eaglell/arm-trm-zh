##### ​D4.5.11
Trace unit features

##### D4.5.11 Trace unit features

<div class="documents-inline-definition-list">

I <sub>BFHRC</sub>  
<div id="bfhrc">

The architecture defines a number of optional and mandatory features that are provided to modify the trace element stream to provide additional information to aid debugging. These features include the following:

- *Q element* regions.

- Branch broadcasting.

- Context identifier tracing.

- Cycle counting.

- Event trace.

- No overflow.

- PE Stalling and overflow avoidance.

- Timestamping.

- Virtual context identifier tracing.

For the optional features, the inclusion of these optional features is indicated in TRCIDR0-TRCIDR13.

</div>

</div>

###### D4.5.11.1 Q regions

<div class="documents-inline-definition-list">

I <sub>XFPKH</sub>  
<div id="xfpkh">

The support for *Q element* is <span class="small">OPTIONAL</span>, as indicated by TRCIDR0.QSUPP.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FSXRY</sub>  
<div id="fsxry">

The use of *Q elements* must be explicitly enabled if the trace unit is to use them.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CGQZJ</sub>  
<div id="cgqzj">

While *Q elements* are enabled, the trace element stream might not contain enough information to determine the complete program flow, because some changes in flow might not be explicitly indicated.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QLVSG</sub>  
<div id="qlvsg">

Arm recommends that *Q elements* are only used in cases where generating the full ETE instruction trace element stream might cause the performance of the PE being traced to degrade significantly.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TNPWC</sub>  
<div id="tnpwc">

The use of *Q elements* degrades the information that can be extracted from the trace element stream. Arm recommends that *Q element* filtering, as indicated by TRCIDR0.QFILT, is also implemented.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CBKXZ</sub>  
<div id="cbkxz">

If TRCQCTLR is implemented, the trace unit supports the ability to control when *Q elements* are permitted in the trace element stream using ARCs. The *Q element* filtering operates in either Exclude mode, or Include mode, selected by TRCQCTLR.MODE.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DSFJZ</sub>  
<div id="dsfjz">

If *Q elements* are enabled and *Q element* filtering is in Include mode, the ARCs selected by TRCQCTLR.RANGE define where *Q elements* are permitted.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WXRDY</sub>  
<div id="wxrdy">

If *Q elements* are enabled and *Q element* filtering is in Exclude mode, the ARCs selected by TRCQCTLR.RANGE define where *Q elements* are not permitted.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RBPJF</sub>  
<div id="rbpjf">

When an instruction block contains at least one instruction where *Q elements* are permitted, the entire instruction block is permitted to generate *Q elements*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NQSLS</sub>  
<div id="nqsls">

The following equation is calculated for each instruction block and defines when *Q elements* are permitted.

<div>

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a1b9?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a1b9" />

</div>

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SGFHP</sub>  
<div id="sgfhp">

While TRCCONFIGR.QE indicates that *Q elements* are disabled, the trace unit does not generate any *Q elements*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CGHSK</sub>  
<div id="cghsk">

While TRCCONFIGR.QE indicates that *Q elements* are disabled, the trace unit is able to generate all of the elements required to trace the instruction sequence.

</div>

</div>

###### D4.5.11.2 Branch broadcasting

<div class="documents-inline-definition-list">

I <sub>WLPLZ</sub>  
<div id="wlplz">

The branch broadcasting feature forces the trace unit to explicitly trace the target addresses of taken direct *P0 instructions*.

The target addresses are traced using *Target Address elements* in the instruction trace stream.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DCYQT</sub>  
<div id="dcyqt">

Branch broadcasting is enabled by performing both of the following actions:

- Setting TRCCONFIGR.BB to 1.

- Programming TRCBBCTLR to specify how branch broadcasting behaves. TRCBBCTLR selects Address Range Comparators to define when branch broadcasting is active, and selects the operating mode of branch broadcasting:

  - Branch broadcasting is active for all instructions inside the selected ranges. This is known as Include mode.

  - Branch broadcasting is active for all instructions outside the selected ranges. This is known as Exclude mode.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MHYFV</sub>  
<div id="mhyfv">

When a direct *P0 instruction* for which branch broadcasting is active is taken, the trace unit generates a *Target Address element* to explicitly trace the target of the instruction, regardless of whether the *P0 instruction* is mispredicted.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VQTVR</sub>  
<div id="vqtvr">

While branch broadcasting is enabled, while the return stack is enabled, the trace unit prioritizes branch broadcasting over the return stack, that is, the return stack does not match on the target of any instruction for which branch broadcasting is active.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XSVSX</sub>  
<div id="xsvsx">

If TRCBBCTLR is not implemented, while branch broadcasting is enabled, branch broadcasting is active for all instructions.

</div>

</div>

###### D4.5.11.3 Context identifier tracing

<div class="documents-inline-definition-list">

I <sub>RJJZW</sub>  
<div id="rjjzw">

The trace unit can be programmed to include information about the current execution context of the program being executed on the PE, including:

- The current process identifier, stored in CONTEXTIDR_EL1. This is known as the *Context identifier*.

- The current VMID, stored in CONTEXTIDR_EL2. This is known as the *Virtual context identifier*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GVMFG</sub>  
<div id="gvmfg">

The trace unit supports tracing of the Context identifier, with TRCIDR2.CIDSIZE indicating a 32-bit Context identifier size.

</div>

</div>

###### D4.5.11.4 Cycle counting

<div class="documents-inline-definition-list">

I <sub>MKQVC</sub>  
<div id="mkqvc">

The use of the cycle counting feature introduces *Cycle Count elements* into the trace element stream to indicate the passage of PE clock cycles.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BMCMB</sub>  
<div id="bmcmb">

Counting the number of clock cycles the PE uses to perform a certain function can be useful as a way of measuring program performance, or for profiling the PE.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JMLLY</sub>  
<div id="jmlly">

While cycle counting is enabled, the trace unit outputs Cycle Count packets that contain processor clock cycle count values.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TVCCV</sub>  
<div id="tvccv">

*Cycle Count elements* are associated with *Commit elements*, so that when a *Commit element* is generated, a *Cycle Count element* might also be generated. Whether a *Cycle Count element* is generated when a *Commit element* is generated depends on what cycle count threshold has been specified when programming TRCCCCTLR.THRESHOLD.

When a *Commit element* is generated and the cycle count value is equal to or more than the threshold value, then a *Cycle Count element* is generated and a Cycle Count packet is output. The cycle count value that is contained in that packet is associated with the *Commit element* that triggered it.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BHYWB</sub>  
<div id="bhywb">

While cycle counting is enabled, and when a *Commit element* is generated and the cycle count value is greater than or equal to the threshold value that is programmed in TRCCCCTLR.THRESHOLD, the trace unit generates a *Cycle Count element*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LFLCZ</sub>  
<div id="lflcz">

Also, because cycle counting is associated with *Commit elements*, a Cycle Count packet might imply the generation of *Commit elements*, and so in addition to the cycle count value, some Cycle Count packets also contain a value for the number of *Commit elements* that the trace unit has generated.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MWQNZ</sub>  
<div id="mwqnz">

The value of cycle count that is given in a new Cycle Count packet indicates the number of processor clock cycles between the new *Commit element* that the packet is associated with, and the most recent *Commit element* prior to the new *Commit element* that had a *Cycle Count element* associated with it.

This means that if there is a requirement for a cumulative cycle count total, the cycle count values from the successive Cycle Count packets can be added together to obtain this.

</div>

</div>

###### D4.5.11.5 Event trace

<div class="documents-inline-definition-list">

I <sub>GGMQT</sub>  
<div id="ggmqt">

The ETE architecture supports the tracing of additional information in the trace stream. These are known as *ETEEvents*, also known as Event trace. The trace unit supports up to 4 *ETEEvents*. The generation of *ETEEvents* is controlled by selecting resources selectors. The occurrence of *ETEEvents* can be communicated in the following ways:

- To the system by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-12-External-Outputs?lang=en#mdsec_ete_external_outputs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-12-External-Outputs?lang=en#mdsec_ete_external_outputs">External Outputs</a>.

- To the trace analyzer by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D5-ETE-Protocol-Descriptions/-D5-3-Alphabetical-list-of-ETE-packets/-D5-3-25-Event-Packet?lang=en#packet_ete_event_packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D5-ETE-Protocol-Descriptions/-D5-3-Alphabetical-list-of-ETE-packets/-D5-3-25-Event-Packet?lang=en#packet_ete_event_packet">Event Packet</a>.

</div>

</div>

###### D4.5.11.6 No overflow

<div class="documents-inline-definition-list">

I <sub>DJCLX</sub>  
<div id="djclx">

A trace unit might include an optional feature to prevent overflows, which is indicated by TRCIDR3.NOOVERFLOW.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YSPHL</sub>  
<div id="ysphl">

TRCSTALLCTLR.NOOVERFLOW controls the no overflow feature.

</div>

</div>

<div class="documents-inline-definition-list">

S <sub>BSPDF</sub>  
<div id="bspdf">

Enabling the no overflow feature might have a significant impact on PE performance.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LCGZJ</sub>  
<div id="lcgzj">

While the no overflow feature is enabled, and while the number or frequency of *ETEEvents* is below an <span class="small">IMPLEMENTATION DEFINED</span> threshold, the trace unit does not overflow.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VHMZX</sub>  
<div id="vhmzx">

The threshold is greater than or equal to one of each numbered *ETEEvent*, for each trace session.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MYMKW</sub>  
<div id="mymkw">

When TRCIDR3.SYSSTALL is 0 the Effective value of TRCSTALLCTLR.NOOVERFLOW is 0 which means the no overflow feature is disabled.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JYYLV</sub>  
<div id="jyylv">

When TRCSTALLCTLR.ISTALL is 0 and TRCSTALLCTLR.NOOVERFLOW is 1, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether any stalling is disabled or whether the no overflow feature is enabled.

</div>

</div>

###### D4.5.11.7 Stalling the execution of the PE

<div class="documents-inline-definition-list">

I <sub>MPBVQ</sub>  
<div id="mpbvq">

The trace unit can be programmed to reduce the likelihood of a trace unit buffer overflow. If the trace unit is configured to support PE stalling, TRCIDR3.STALLCTL indicates that PE stalling is implemented and TRCIDR3.SYSSTALL indicates that PE stalling is permitted, then the execution of the PE can be slowed.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HPFQP</sub>  
<div id="hpfqp">

It is permissible that the operation of the PE can be affected by the programming of the trace unit. The amount of intrusion and when stalling occurs is <span class="small">IMPLEMENTATION DEFINED</span>. Additional stalling of the PE execution can be achieved by enabling this feature.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VZSVK</sub>  
<div id="vzsvk">

Trace unit stalling of the PE is independent of the operation of the PE.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NVBGS</sub>  
<div id="nvbgs">

PE operations which explicitly interact with the trace unit complete independently of the programming of the ability of the trace unit to stall the PE.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SCLVV</sub>  
<div id="sclvv">

The trace unit does not stall the PE while any of the following are true:

- The trace unit is in the Disabled state.

- The PE is executing in a Trace Prohibited region (see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-7-Visibility-of-the-PE-operation?lang=en#mdsec_traceprohibitedregions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-7-Visibility-of-the-PE-operation?lang=en#mdsec_traceprohibitedregions">Trace Prohibited Regions</a>).

- The PE is in Debug State.

- The PE does not allow stalling, that is, TRCIDR3.SYSSTALL == `0b0`.

- Self-hosted trace is <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D3-AArch64-Self-hosted-Trace/-D3-1-About-self-hosted-trace/-D3-1-2-Register-controls-to-enable-self-hosted-trace?lang=en#sh_trace_disabled" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D3-AArch64-Self-hosted-Trace/-D3-1-About-self-hosted-trace/-D3-1-2-Register-controls-to-enable-self-hosted-trace?lang=en#sh_trace_disabled">disabled</a> and <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-28-ExternalInvasiveDebugEnabled?lang=en#asl_func_externalinvasivedebugenabled_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-28-ExternalInvasiveDebugEnabled?lang=en#asl_func_externalinvasivedebugenabled_0"><code>ExternalInvasiveDebugEnabled</code></a>`()` == FALSE.

- When TRCSTALLCTLR.ISTALL == `0b0` and TRCSTALLCTLR.NOOVERFLOW == `0b0`.

- Trace output is disabled.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RWTYJ</sub>  
<div id="rwtyj">

When all of the following are true, the trace unit is permitted to stall the PE:

- Stalling of the PE is not prohibited by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-11-Trace-unit-features?lang=en#sclvv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-11-Trace-unit-features?lang=en#sclvv">R<sub>SCLVV</sub></a>.

- TRCSTALLCTLR.ISTALL == `0b1`.

- Any of the following are true:

  - TRCSTALLCTLR.NOOVERFLOW == `0b1`.

  - The available space in the internal storage of the trace unit is below the level indicated in TRCSTALLCTLR.LEVEL.

Otherwise, the trace unit does not stall the PE due to the stalling feature or no overflow feature.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NVKXX</sub>  
<div id="nvkxx">

The trace unit does not indefinitely stall the operation of the PE.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XPRQJ</sub>  
<div id="xprqj">

In a multi-threaded processor, if the trace unit stalls a PE, Arm recommends that stalling or disruption of the processing of other PEs is minimized. In particular, if tracing of one or more PEs in a multi-threaded processor is enabled but tracing of other PEs in the multi-threaded processor is disabled, Arm recommends that if the PEs being traced are stalled by their respective trace units then the stall has minimal effect on the PEs which are not being traced.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KBXXH</sub>  
<div id="kbxxh">

The levels indicated in TRCSTALLCTLR.LEVEL are the levels of intrusion allowed.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZRQBK</sub>  
<div id="zrqbk">

A summary of the stalling and no overflow scenarios is shown in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-11-Trace-unit-features?lang=en#tbl_mdtbl_stall_scenarios" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-11-Trace-unit-features?lang=en#tbl_mdtbl_stall_scenarios">Table D4-25</a>, when TRCIDR3.STALLCTL is 1 and TRCIDR3.SYSSTALL is 1.

<div>

| ISTALL | NOOVERFLOW | LEVEL   | Description                                                                                                                                        |
|--------|------------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| 0      | 0          | x       | Stalling is disabled.                                                                                                                              |
| 0      | 1          | x       | It is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether the no overflow feature is enabled or stalling is disabled.                     |
| 1      | 0          | Zero    | Stalling is enabled at the minimum level.                                                                                                          |
| 1      | 0          | Nonzero | Stalling is enabled and is based on the value in TRCSTALLCTLR.LEVEL.                                                                               |
| 1      | 1          | Zero    | The no overflow feature is enabled, preventing overflows.                                                                                          |
| 1      | 1          | Nonzero | The no overflow feature is enabled, preventing overflows, and TRCSTALLCTLR.LEVEL might cause stalling earlier than necessary to prevent overflows. |

Table D4-25 Summary of TRCSTALLCTLR stalling and no overflow features

</div>

</div>

</div>

###### D4.5.11.8 Timestamping

<div class="documents-inline-definition-list">

I <sub>YVBBW</sub>  
<div id="yvbbw">

The trace unit supports timestamping, where a common global time value is inserted in to the trace stream. These timestamps may be used to correlate between multiple trace streams, including those from other PEs or other sources of trace. These timestamps may be used to determine the passage of time, for analyzing performance.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VFWQS</sub>  
<div id="vfwqs">

When timestamping is enabled, the trace unit inserts *Timestamp elements* in to the trace stream. Each Timestamping element indicates the time that a recent *P0 element*, *Event element*, or *Instrumentation element* occurred, and can be used to accurately determine when that element occurred.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YFPDZ</sub>  
<div id="yfpdz">

The time value included in *Timestamp elements* is selected by TRFCR_EL1 and TRFCR_EL2 and is one of:

- Physical time, as seen by the generic timers in the PE.

- Virtual time, as seen by the generic timers in the PE.

- An <span class="small">IMPLEMENTATION DEFINED</span> time value, often supplied by a CoreSight system.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CLZKR</sub>  
<div id="clzkr">

The insertion of *Timestamp elements* is controlled by TRCCONFIGR.TS and TRCTSCTLR.

</div>

</div>

###### D4.5.11.9 Virtual context identifier tracing

<div class="documents-inline-definition-list">

I <sub>VMGBJ</sub>  
<div id="vmgbj">

Whether an implementation supports Virtual context identifier tracing is <span class="small">IMPLEMENTATION DEFINED</span>. If it does, the trace unit can be programmed to output the identifier of a virtual machine that the PE is executing.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FDDXM</sub>  
<div id="fddxm">

This option is enabled by setting TRCCONFIGR.VMID to `0b1`.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PTVYD</sub>  
<div id="ptvyd">

If the PE implements EL2, the trace unit supports a 32-bit Virtual context identifier, with TRCIDR2.VMIDSIZE indicating a 32-bit Virtual context identifier size. The source of the Virtual context identifier is CONTEXTIDR_EL2.PROCID.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BRDYF</sub>  
<div id="brdyf">

If the PE does not implement EL2, the trace unit does not support a Virtual context identifier, with TRCIDR2.VMIDSIZE indicating Virtual context identifier tracing is not supported.

> #### Note
>
> Previous trace architectures from Arm supported the ability to select the source of the Virtual context identifier. This specification does not support Virtual context identifier selection, and only permits CONTEXTIDR_EL2.PROCID as the source of the Virtual context identifier. See TRCIDR2.VMIDOPT for more details.

</div>

</div>
