##### ​D1.7.2 Wait for Interrupt
mechanism

##### D1.7.2 Wait for Interrupt mechanism

<div class="documents-inline-definition-list">

I <sub>LMJGQ</sub>  
<div id="lmjgq">

A PE can use the Wait for Interrupt mechanism to enter a low-power state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JHZBN</sub>  
<div id="jhzbn">

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_wfxt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_wfxt">FEAT_WFxT</a> is implemented, the Wait for Interrupt with Timeout (WFIT) instruction is implemented.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DBXLJ</sub>  
<div id="dbxlj">

Software can use the Wait for Interrupt (WFI) and Wait for Interrupt with Timeout (WFIT) instructions to cause the PE to enter a low-power state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HSPJD</sub>  
<div id="hspjd">

If a Wait for Interrupt (WFI) and Wait for Interrupt with Timeout (WFIT) instructions causes the PE to enter a low-power state, the PE remains in that low-power state until any of the following occur:

- The PE detects a WFI wakeup event.

- An <span class="small">IMPLEMENTATION DEFINED</span> wake event that is architecturally permitted to occur at any time.

- A reset is asserted.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MFLXH</sub>  
<div id="mflxh">

The architecture permits all of the following:

- The PE is permitted to leave the low-power state for any reason.

- The PE is permitted to treat WFI as a NOP, but this is not recommended for lowest power operation.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MRVLC</sub>  
<div id="mrvlc">

When the PE leaves a low-power state that was entered because of a WFI or WFIT instruction, the WFI or WFIT instruction completes.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HJPJY</sub>  
<div id="hjpjy">

Except for all of the following, the architecture does not define the exact nature of the low-power state:

- When a WFI or WFIT instruction is executed, the architecture requires that memory coherency is not lost.

- If the system is configured such that the WFI or WFIT instruction can be completed, then the architecture requires that the architectural state is not lost.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WWYXS</sub>  
<div id="wwyxs">

In some implementations, based on the configuration of system specific registers, WFI can be used as part of a powerdown sequence where no interrupts will cause WFI wakeup events, and restoration of power involves resetting of the PE. In those cases, the WFI is permitted to cause a loss of architectural state, as it is assumed that this state will have been saved by software as part of the powerdown sequence before the WFI.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CHMWP</sub>  
<div id="chmwp">

The WFI and WFIT instructions are available at all Exception levels. Attempts to enter a low-power state made by software executing at EL0, EL1, or EL2 can be configured to trap to a higher Exception level.

</div>

</div>

###### D1.7.2.1 WFI wakeup events

<div class="documents-inline-definition-list">

I <sub>CYKVZ</sub>  
<div id="cykvz">

In this section, AllIntMask refers to the value described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#xzpdt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#xzpdt">R<sub>XZPDT</sub></a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VRLPB</sub>  
<div id="vrlpb">

All of the following are WFI wakeup events:

- Any physical SError exception, physical IRQ interrupt, or physical FIQ interrupt received by the PE that is marked as A or B in the tables in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#mdsec_asynchronous_exception_masking" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#mdsec_asynchronous_exception_masking">Asynchronous exception masking</a>, regardless of the value of the corresponding PSTATE.{A, I, F} mask bit.

- If the PE is executing at EL1 or EL0, any virtual SError exception, virtual IRQ interrupt, or virtual FIQ interrupt received by the PE, that is marked as B in the tables in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#mdsec_virtual_asynchronous_exception_masking" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#mdsec_virtual_asynchronous_exception_masking">Virtual asynchronous exception masking</a>, regardless of the value of the corresponding PSTATE.{A, I, F} mask bit.

- If the PE is executing at EL2, EL1, or EL0, any delegated SError exception received by the PE that is marked as A or B in the table in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#mdsec_delegated_serror_exception_masking" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#mdsec_delegated_serror_exception_masking">Delegated SError exception masking</a>, regardless of the value of PSTATE.A.

- If halting is allowed, an asynchronous External Debug Request debug event. For the definition of halting, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-2-Halting-the-PE-on-debug-events/-H2-2-1-Halting-allowed-and-halting-prohibited?lang=en#babiiffc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-2-Halting-the-PE-on-debug-events/-H2-2-1-Halting-allowed-and-halting-prohibited?lang=en#babiiffc">Halting allowed and halting prohibited</a> and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-5-External-Debug-Request-debug-event?lang=en#babgjjbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-5-External-Debug-Request-debug-event?lang=en#babgjjbd">External Debug Request debug event</a>.

- An event sent by an <span class="small">IMPLEMENTATION DEFINED</span> mechanism.

- When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_wfxt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_wfxt">FEAT_WFxT</a> is implemented, for `WFIT` instructions, a *local timeout event* caused by the virtual count threshold value, expressed in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0">CNTVCT_EL0</a>, being equaled or exceeded.

<!-- -->

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NLVGY</sub>  
<div id="nlvgy">

WFI wakeup events are never disabled by EDSCR.INTdis, and are never masked by the PSTATE.{A, I, F} mask bits, or by the state of AllIntMask. If wakeup is invoked by an interrupt that is disabled or masked, the interrupt is not taken.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VCDGW</sub>  
<div id="vcdgw">

Because debug events are WFI wakeup events, Arm recommends that Wait for Interrupt is used as part of an idle loop rather than waiting for a single specific interrupt event to occur and then moving forward. This ensures that the intervention of debug while waiting does not significantly change the function of the program being debugged.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FXRXC</sub>  
<div id="fxrxc">

If the PE is in WFx state when a PMU Capture event occurs, it must wake-up to service the request. Arm recommends the Capture event is not treated as an <span class="small">IMPLEMENTATION DEFINED</span> WFx wake-up event and the PE returns to standby after. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-9-PMU-snapshots?lang=en#babfdihdf2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-9-PMU-snapshots?lang=en#babfdihdf2">PMU snapshots</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZQWXZ</sub>  
<div id="zqwxz">

The architecture does not require the WFI mechanism to drain down any pending memory activity before suspending execution, and software must not rely on the WFI mechanism operating in this way.

</div>

</div>
