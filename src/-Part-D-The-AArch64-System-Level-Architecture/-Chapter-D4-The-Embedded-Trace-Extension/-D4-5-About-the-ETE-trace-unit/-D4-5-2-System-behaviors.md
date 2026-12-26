##### ​D4.5.2
System behaviors

##### D4.5.2 System behaviors

<div class="documents-inline-definition-list">

R <sub>GFMRH</sub>  
<div id="gfmrh">

The trace unit outputs all of the trace byte stream, without external stimulus, within finite time.

</div>

</div>

###### D4.5.2.1 Behavior on enabling

<div class="documents-inline-definition-list">

R <sub>VBMLV</sub>  
<div id="vbmlv">

While both of the following are true, the trace unit is enabled:

- TRCPRGCTLR.EN is set to 1.

- The OS Lock is unlocked.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LFBBP</sub>  
<div id="lfbbp">

Some Arm trace architectures have a dedicated trace unit OS Lock, whereas ETE depends on the PE OS Lock.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KBFFQ</sub>  
<div id="kbffq">

While the trace unit is enabled, the trace unit can trace all PE execution, except when any of the following are true:

- A trace unit buffer overflow occurs.

- The authentication interface prohibits the tracing of certain pieces of code.

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_trf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_trf">FEAT_TRF</a> or <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_trbe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_trbe">FEAT_TRBE</a> prohibit the tracing of certain pieces of code.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KCDMH</sub>  
<div id="kcdmh">

No sequences of code or PE operations are exempt from this requirement. However, while the trace unit is transitioning from an enabled to a disabled state, or from a disabled to an enabled state, some loss of trace is permitted.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GDNWY</sub>  
<div id="gdnwy">

While the trace unit is enabled, writes to most trace unit trace registers might be ignored. It is <span class="small">UNKNOWN</span> whether writes to these registers succeed. When the writes are successful, the behavior of the trace unit is <span class="small">UNPREDICTABLE</span>.

</div>

</div>

<div class="documents-inline-definition-list">

S <sub>BXQJH</sub>  
<div id="bxqjh">

Trace analyzers must not write to most trace unit trace registers while the trace unit is enabled, or if TRCSTATR.IDLE indicates that the trace unit is not idle.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TPTRW</sub>  
<div id="tptrw">

While the trace unit is enabled or idle, all resources that are visible in the programmers’ model might have unstable values. Therefore, a trace analysis tool must be aware that the following values might be dynamically changing as they are being read:

- The Counter values, indicated by the TRCCNTVR\<n\>.

- The Sequencer state, indicated by TRCSEQSTR.

- The ViewInst start/stop function, indicated by TRCVICTLR.

- The Single-shot Comparator Control status, indicated by the TRCSSCSR\<n\>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VNGFG</sub>  
<div id="vngfg">

When the trace unit becomes enabled, the trace unit does not reset the state of any of the resources in the trace unit, including the Counters, the Sequencer, and the ViewInst start/stop function.

</div>

</div>

<div class="documents-inline-definition-list">

S <sub>LMPNV</sub>  
<div id="lmpnv">

While the trace unit is disabled, and before it is enabled, a trace analyzer ensures the trace unit resources are programmed with a valid initial state.

</div>

</div>

###### D4.5.2.2 Behavior on disabling

<div class="documents-inline-definition-list">

I <sub>GZPBM</sub>  
<div id="gzpbm">

While the trace unit is disabled:

- The trace unit cannot generate trace.

- The trace unit resources are disabled.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-2-Behavior-of-the-resources-while-in-the-Pausing-state?lang=en#mdsec_disabling_resources" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-2-Behavior-of-the-resources-while-in-the-Pausing-state?lang=en#mdsec_disabling_resources">Behavior of the resources while in the Pausing state</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TMLTF</sub>  
<div id="tmltf">

While either of the following is true, the trace unit is disabled:

- TRCPRGCTLR.EN is set to 0.

- The OS Lock is locked.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WSFFP</sub>  
<div id="wsffp">

Some Arm trace architectures have a dedicated trace unit OS Lock. ETE depends on the PE OS Lock.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZDTLK</sub>  
<div id="zdtlk">

When the trace unit becomes disabled, the trace unit stops generating trace and empties the trace buffers by outputting any data in them.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TNYDD</sub>  
<div id="tnydd">

When the trace buffers are empty, after the trace unit has become idle after becoming disabled, TRCSTATR.IDLE indicates that the trace unit is idle.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TMVLW</sub>  
<div id="tmvlw">

When the trace unit becomes disabled, all resources that are visible in the programmers’ model retain their values and become stable at those values.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QVYMJ</sub>  
<div id="qvymj">

When the trace unit becomes disabled, when the resources are stable, TRCSTATR.PMSTABLE indicates that the programmers’ model is stable.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GLBHL</sub>  
<div id="glbhl">

When the trace unit becomes disabled after the trace unit has generated Event elements, the trace unit outputs the Event elements before TRCSTATR.IDLE indicates that the trace unit is idle.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YFLJT</sub>  
<div id="yfljt">

While the trace unit is disabled, the following are true:

- No trace is generated.

- All trace unit resources and *ETEEvents* are disabled.

</div>

</div>

###### D4.5.2.3 Behavior on flushing

<div class="documents-inline-definition-list">

I <sub>XRMWS</sub>  
<div id="xrmws">

The trace unit is allowed to buffer the trace byte stream to make efficient use of system infrastructure.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WHZBD</sub>  
<div id="whzbd">

As the trace unit is allowed to delay the output of the trace byte stream to the system infrastructure, there are system events that require all of the trace byte stream to be observable to other observers in the system.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CXLCR</sub>  
<div id="cxlcr">

Making the trace byte stream visible to other observers is known as a trace unit flush.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JLRQH</sub>  
<div id="jlrqh">

When any of the following occur, a trace unit flush is requested:

- The trace unit transitions from an enabled to a disabled state.

- The trace capture infrastructure requests a trace unit flush.

- A `TSB CSYNC` instruction is executed in a Trace Prohibited region while the Trace Buffer Extension is implemented and enabled.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KGJRL</sub>  
<div id="kgjrl">

A trace unit flush might be requested for <span class="small">IMPLEMENTATION DEFINED</span> reasons. For example:

- Before the trace unit enters either:

  - The low-power state.

  - A powerdown state.

- The PE enters Debug state.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZWHKM</sub>  
<div id="zwhkm">

An example of a trace unit flush is one requested on an Arm AMBA ATB interface. For more information on the Arm AMBA ATB interface, see the *AMBA® ATB Protocol Specification (ARM IHI 0032)*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HGYLG</sub>  
<div id="hgylg">

When a trace unit flush is requested, the trace unit performs the following tasks before responding to the flush request:

1.  Encode any remaining elements into trace packets.

2.  Complete any packets that are in the process of being generated.

3.  Output all trace packets for all PE execution that occurred before the flush request was received.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LMVMT</sub>  
<div id="lmvmt">

An example of when the trace unit might need to encode remaining elements into trace packets before a trace unit flush is when there are *Commit elements* that are not yet encoded.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TWBVY</sub>  
<div id="twbvy">

When a trace unit flush occurs while the trace unit is recovering from a trace unit buffer overflow, the trace unit outputs the corresponding *Overflow element* before responding to the flush request.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GHKFH</sub>  
<div id="ghkfh">

When a trace unit flush occurs, the trace unit either continues to generate trace or stops generating trace, depending on what condition caused the trace flush. For example, if a flush occurs because the trace unit is entering a disabled state, then tracing becomes inactive after the trace flush.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TTDBB</sub>  
<div id="ttdbb">

When a condition causes both a trace unit flush and the trace unit to stop generating trace, the trace unit stops generating trace before responding to the flush request, and before indicating that the trace unit is idle.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NHBMZ</sub>  
<div id="nhbmz">

On entry to Debug state, Arm recommends that the *Exception element* indicating entry to Debug state is included in the flushed trace data if tracing is active.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PFHWW</sub>  
<div id="pfhww">

When a trace unit flush is requested, the trace unit outputs the data within a finite period.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DKFRL</sub>  
<div id="dkfrl">

When a trace unit flush is requested and the cause of the flush request requires an acknowledgment, the trace unit generates the acknowledgment within a finite period.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SCBMG</sub>  
<div id="scbmg">

The flush request mechanism on AMBA ATB is an example of a cause of a flush request that also requires an acknowledgment.

</div>

</div>

###### D4.5.2.4 Low-power state

<div class="documents-inline-definition-list">

I <sub>GHHNW</sub>  
<div id="ghhnw">

The low-power state in the trace unit is a mechanism to improve energy efficiency during periods where trace generation is limited.

Scenarios where the trace unit might be in the low-power state are any of the following:

- The PE is in a low-power state.

- The PE is in Debug state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LHDSS</sub>  
<div id="lhdss">

The trace unit is only permitted to be in the low-power state when any of the following are true:

- The PE is in a low-power state due to the Wait for Event mechanism.

- The PE is in a low-power state due to the Wait for Interrupt mechanism.

- The PE is in Debug state.

- The trace unit is Disabled.

</div>

</div>

###### D4.5.2.5 Trace unit behavior when the PE is in a low-power state

<div class="documents-inline-definition-list">

I <sub>MSTWP</sub>  
<div id="mstwp">

The PE that is being traced might support a low-power state where no execution occurs. This low-power state might be invoked, for example, when the PE executes a `WFI`, `WFIT`, `WFE`, or `WFET` instruction.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DPFXN</sub>  
<div id="dpfxn">

When the PE is in a low-power state, it might be advantageous if the trace unit also enters a low-power state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FBMYZ</sub>  
<div id="fbmyz">

It is <span class="small">IMPLEMENTATION DEFINED</span> whether a trace unit supports the low-power state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WMPTL</sub>  
<div id="wmptl">

While the trace unit is in the disabled state, the trace unit does not stop the PE from entering a low-power state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YLDDV</sub>  
<div id="ylddv">

While the trace unit is in Low-power Override Mode, the trace unit does not affect the operation of the PE.

</div>

</div>

###### D4.5.2.6 Trace unit behavior in the low-power state

<div class="documents-inline-definition-list">

R <sub>FMXFM</sub>  
<div id="fmxfm">

While the trace unit is enabled, when the trace unit enters the low-power state, the trace unit continues to appear enabled throughout the time it is in the low-power state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KQVNN</sub>  
<div id="kqvnn">

When the trace unit enters or leaves the low-power state, the trace unit does not lose resource events that are in transition through the trace unit, except those permitted when moving through the Pausing state of the resources. For more information on the resource events that are permitted to be lost when in the Pausing state, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-2-Behavior-of-the-resources-while-in-the-Pausing-state?lang=en#mdsec_disabling_resources" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-2-Behavior-of-the-resources-while-in-the-Pausing-state?lang=en#mdsec_disabling_resources">Behavior of the resources while in the Pausing state</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RVKHK</sub>  
<div id="rvkhk">

Observation of resource events that are in transition through the trace unit when it enters the low-power state might not occur until after the trace unit leaves the low-power state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RGFJY</sub>  
<div id="rgfjy">

While the trace unit is not in the low-power state, and before it enters the low-power state, the resources enter the Paused state. For more information on the pausing of resources, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-3-Behavior-of-the-resources-while-in-the-Paused-state?lang=en#mdsec_pausing_resources" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-3-Behavior-of-the-resources-while-in-the-Paused-state?lang=en#mdsec_pausing_resources">Behavior of the resources while in the Paused state</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MXHHN</sub>  
<div id="mxhhn">

If `WFI` and `WFE` instructions are classified as P0 instructions, see TRCIDR2.WFXMODE, and the trace unit enters the low-power state as a result of a `WFI` or `WFE` instruction, Arm strongly recommends that the following elements are generated before the trace unit enters the low-power state:

- The *Atom element* that represents a `WFI`, `WFIT`, `WFE`, or `WFET` instruction.

- Any pending *Commit elements*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LBDSM</sub>  
<div id="lbdsm">

While the trace unit is in the low-power state, the trace unit does not generate trace, including *ETEEvent* trace.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MFBDT</sub>  
<div id="mfbdt">

While the trace unit is in the low-power state, the resources remain in the state that they were in before the trace unit entered the low-power state.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QXBYK</sub>  
<div id="qxbyk">

The resources are:

- The Counters.

- The Sequencer.

- The ViewInst start/stop function.

- The Single-shot Comparator Controls.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FHYHC</sub>  
<div id="fhyhc">

While the trace unit is in the low-power state, the trace unit drives all External Outputs low.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DNKDV</sub>  
<div id="dnkdv">

While the trace-unit is in the low-power state, the PE and external debuggers ability to access the trace unit trace registers and trace unit management registers is unaffected.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XTBQX</sub>  
<div id="xtbqx">

While the trace unit is in the low-power state, when a trace protocol synchronization request occurs, the trace unit handles the trace protocol synchronization request correctly. For more information on how the trace unit handles trace protocol synchronization requests, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-3-Trace-elements/-D4-3-2-Trace-protocol-synchronization?lang=en#mdsec_elementsynchronization" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-3-Trace-elements/-D4-3-2-Trace-protocol-synchronization?lang=en#mdsec_elementsynchronization">Trace protocol synchronization</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TWQJT</sub>  
<div id="twqjt">

While the trace unit is in a retention state, external debugger accesses to the trace unit behave as if there is no power to the trace unit Core power domain.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RCXZX</sub>  
<div id="rcxzx">

While the trace unit is in the low-power state, the trace unit might not recognize external events, such as the assertion of any External Inputs.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BPQTL</sub>  
<div id="bpqtl">

While the trace unit is in the low-power state, it is <span class="small">IMPLEMENTATION DEFINED</span> whether the cycle counter continues to count or not.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VTRBC</sub>  
<div id="vtrbc">

While the trace unit is in the low-power state, timestamp requests might be ignored.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZTDMB</sub>  
<div id="ztdmb">

It is possible that the trace unit might intermittently leave and reenter the low-power state while the PE is in a low-power state. If this happens, the trace unit resources might become intermittently active during this time. In addition, trace generation might also become intermittently active, and this means that the trace unit might output some packets. This behavior is <span class="small">IMPLEMENTATION DEFINED</span>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZVDSF</sub>  
<div id="zvdsf">

There is no additional requirement for the trace unit to generate a *Trace Info element* or *Trace On element* when leaving the low-power state. However, if the trace unit entered the low-power state because the PE was in Debug state, the normal requirements for restarting trace after leaving Debug state apply, including generation of a Trace On element. For more information on the PE Debug state, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-3-Trace-unit-behavior-while-the-PE-is-in-Debug-state?lang=en#mdsec_pe_debug_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-3-Trace-unit-behavior-while-the-PE-is-in-Debug-state?lang=en#mdsec_pe_debug_state">Trace unit behavior while the PE is in Debug state</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LQFRD</sub>  
<div id="lqfrd">

The trace unit can be programmed so that it does not enter the low-power state, by enabling Low-power Override Mode. Low-power Override Mode is selected using TRCEVENTCTL1R.LPOVERRIDE.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VHSFL</sub>  
<div id="vhsfl">

When Low-power Override Mode is enabled, the resources continue operating and the trace unit can generate trace.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FRMMP</sub>  
<div id="frmmp">

Low-power Override Mode does not affect the operation of the PE, however it is not required to prevent the PE from entering a low-power state. This means that even though the trace unit can generate trace, it might only generate Event elements.

</div>

</div>
