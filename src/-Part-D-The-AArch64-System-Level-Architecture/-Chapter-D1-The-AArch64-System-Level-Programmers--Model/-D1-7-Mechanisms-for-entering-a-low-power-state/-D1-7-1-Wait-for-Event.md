##### ​D1.7.1 Wait for Event

##### D1.7.1 Wait for Event

<div class="documents-inline-definition-list">

I <sub>ZZQGW</sub>  
<div id="zzqgw">

The Wait for Event mechanism behavior depends on the interaction of all of the following:

- The Event Register for the PE. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state/-D1-7-1-Wait-for-Event?lang=en#mdsec__event_register" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state/-D1-7-1-Wait-for-Event?lang=en#mdsec__event_register">The Event Register</a>.

- The Wait for Event (`WFE`) or Wait for Event with Timeout (`WFET`) instruction. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state/-D1-7-1-Wait-for-Event?lang=en#mdsec__wait_event_wait_event_with_timeout_instructions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state/-D1-7-1-Wait-for-Event?lang=en#mdsec__wait_event_wait_event_with_timeout_instructions">The Wait for Event and Wait for Event with Timeout instructions</a>.

- `WFE` wakeup events. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state/-D1-7-1-Wait-for-Event?lang=en#mdsec_wfe_wake_up_events_aarch64_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state/-D1-7-1-Wait-for-Event?lang=en#mdsec_wfe_wake_up_events_aarch64_state"><code>WFE</code> wakeup events in AArch64 state</a>.

- The Send Event instructions, `SEV` and `SEVL`, that can cause `WFE` wakeup events. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state/-D1-7-1-Wait-for-Event?lang=en#mdsec__send_event_instructions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state/-D1-7-1-Wait-for-Event?lang=en#mdsec__send_event_instructions">The Send Event instructions</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TJTFC</sub>  
<div id="tjtfc">

The architecture does not define the exact nature of the low-power state entered by `WFE` or `WFET`, except that when a `WFE` or `WFET` instruction is executed, memory coherency and architectural state are not lost.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WBMQQ</sub>  
<div id="wbmqq">

The Wait for Event mechanism is associated with suspending execution on a PE for power saving, therefore Arm recommends that the Event Register is set infrequently. Software must only use the setting of the Event Register as a hint, and must not assume that any particular message is sent as a result of the setting of the Event Register.

</div>

</div>

###### D1.7.1.1 The Event Register

<div class="documents-inline-definition-list">

R <sub>PVKKP</sub>  
<div id="pvkkp">

The Event Register is a single bit register for each PE.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TZVVM</sub>  
<div id="tzvvm">

The event register is a conceptual register and cannot be explicitly accessed.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PDJMB</sub>  
<div id="pdjmb">

If the Event Register is 1, then an event has occurred since the register was last cleared and the event might require some action by the PE.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RJYVC</sub>  
<div id="rjyvc">

When the PE executes a `WFE` or `WFET` instruction, all of the following apply:

- If the Event Register is 0, then the PE can enter the low-power state.

- If the Event Register is 1, then all of the following apply:

  - The PE does not suspend operation.

  - The Event Register is cleared to 0.

  - The `WFE` or `WFET` instruction completes immediately.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DDGLZ</sub>  
<div id="ddglz">

The reset value of the Event Register is <span class="small">UNKNOWN</span>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XRZRK</sub>  
<div id="xrzrk">

The Event Register for a PE is set by any of the following:

- A Send Event instruction, `SEV`, executed by any PE in the system.

- A Send Event Local instruction, `SEVL`, executed by the PE.

- An exception return.

- The clearing of the global monitor for the PE.

- An event from a Generic Timer event stream, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D12-The-Generic-Timer-in-AArch64-state/-D12-2-The-AArch64-view-of-the-Generic-Timer/-D12-2-3-Event-streams?lang=en#cchjcdfe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D12-The-Generic-Timer-in-AArch64-state/-D12-2-The-AArch64-view-of-the-Generic-Timer/-D12-2-3-Event-streams?lang=en#cchjcdfe">Event streams</a>.

- An event sent by some <span class="small">IMPLEMENTATION DEFINED</span> mechanism.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PJZBB</sub>  
<div id="pjzbb">

The Event Register is cleared only by a Wait for Event (`WFE`) instruction or a Wait for Event with Timeout (`WFET`) instruction.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZXJPD</sub>  
<div id="zxjpd">

Software cannot read or write the value of the Event Register directly.

</div>

</div>

###### D1.7.1.2 The Wait for Event and Wait for Event with Timeout instructions

<div class="documents-inline-definition-list">

R <sub>QRXWZ</sub>  
<div id="qrxwz">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_wfxt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_wfxt">FEAT_WFxT</a> is implemented, the Wait for Event with Timeout (`WFET`) instruction is implemented.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CSKPF</sub>  
<div id="cskpf">

If the Event Register is 0, when a `WFE` or `WFET` instruction is executed, the PE can suspend execution and enter a low-power state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GZZQM</sub>  
<div id="gzzqm">

If the PE enters a low-power state, the PE remains in the lower-power state until one of the following occurs:

- The PE detects a `WFE` wakeup event.

- An <span class="small">IMPLEMENTATION DEFINED</span> wake event that is architecturally permitted to occur at any time.

- A reset is asserted.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QGHTM</sub>  
<div id="qghtm">

The architecture permits all of the following:

- The PE is permitted to leave the low-power state for any reason.

- The PE is permitted to treat `WFE` as a `NOP`, but this is not recommended for lowest power operation.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SLQVQ</sub>  
<div id="slqvq">

If the PE is in a low-power state, when the PE detects a `WFE` wakeup event, or earlier if the implementation chooses, the `WFE` or `WFET` instruction completes. If the wakeup event sets the Event Register, when execution is restarted, the state of the Event Register is <span class="small">IMPLEMENTATION DEFINED</span>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DRSJV</sub>  
<div id="drsjv">

Software using the Wait for Event mechanism must tolerate spurious wakeup events, including multiple wakeup events.

</div>

</div>

###### D1.7.1.3 Trapping of WFE and WFET

<div class="documents-inline-definition-list">

I <sub>KMHTB</sub>  
<div id="kmhtb">

The `WFE` and `WFET` instructions are available at all Exception levels. Attempts to enter a low-power state made by software executing at EL0, EL1, or EL2 can be configured to trap to a higher Exception level.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JWKTL</sub>  
<div id="jwktl">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_twed" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_twed">FEAT_TWED</a> is implemented, then all of the following apply:

- A delay before taking a `WFE` or `WFET` trap can be configured.

- If a delay before taking a `WFE` or `WFET` trap is configured, then the delay does not affect the priority of the traps.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RDYQK</sub>  
<div id="rdyqk">

For example, if execution is subject to a trap at EL1 because <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1">SCTLR_EL1</a>.nTWE is 0 and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TWE is 1, the only trap that will be taken is a trap to EL1, even if the delay at EL1 is longer than the delay at EL2.

</div>

</div>

###### D1.7.1.4 WFE wakeup events in AArch64 state

<div class="documents-inline-definition-list">

I <sub>RJRLR</sub>  
<div id="rjrlr">

In this section, AllIntMask refers to the value described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#xzpdt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#xzpdt">R<sub>XZPDT</sub></a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LRPVP</sub>  
<div id="lrpvp">

If a `WFE` or `WFET` instruction puts a PE into low-power state, a `WFE` wakeup event received by the PE causes that PE to exit low-power state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KBMFC</sub>  
<div id="kbmfc">

All of the following are `WFE` wakeup events:

- The execution of an `SEV` instruction on any PE in a multiprocessor system.

- Any physical SError exception, physical IRQ interrupt, or physical FIQ interrupt received by the PE that is not disabled by <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr">EDSCR</a>.INTdis and either of the following is true:

  - The interrupt is marked as A in the tables in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#mdsec_asynchronous_exception_masking" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#mdsec_asynchronous_exception_masking">Asynchronous exception masking</a>, regardless of the value of the corresponding PSTATE.{A, I, F} mask bit.

  - The interrupt is marked as B in the tables in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#mdsec_asynchronous_exception_masking" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#mdsec_asynchronous_exception_masking">Asynchronous exception masking</a> and any of the following are true:

    - The value of the corresponding PSTATE.{A, I, F} mask bit is 0.

    - AllIntMask is 0 and the IRQ or FIQ interrupt has Superpriority.

      See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#mhwbp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#mhwbp">R<sub>MHWBP</sub></a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#gfxky" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#gfxky">R<sub>GFXKY</sub></a>.

</div>

</div>

- If all of the following apply, any virtual SError exception, virtual IRQ interrupt, or virtual FIQ interrupt received by the PE:

  - The PE is executing at EL1 or EL0.

  - The interrupt is not disabled by <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr">EDSCR</a>.INTdis.

  - The interrupt or exception is marked as B in the table in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#mdsec_virtual_asynchronous_exception_masking" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#mdsec_virtual_asynchronous_exception_masking">Virtual asynchronous exception masking</a> and any of the following are true:

    - The value of the corresponding PSTATE.{A, I, F} mask bit is 0.

    - AllIntMask is 0 and the vIRQ or vFIQ interrupt has Superpriority.

      See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#snljh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#snljh">R<sub>SNLJH</sub></a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#xspsg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#xspsg">R<sub>XSPSG</sub></a>.

- If all the following apply, any delegated SError exception received by the PE:

  - The PE is executing at EL2, EL1, or EL0.

  - The exception is not disabled by <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr">EDSCR</a>.INTdis.

  - Either of the following is true:

    - The exception is marked as A in the table in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#mdsec_delegated_serror_exception_masking" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#mdsec_delegated_serror_exception_masking">Delegated SError exception masking</a>.

    - The exception is marked as B in the table in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#mdsec_delegated_serror_exception_masking" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#mdsec_delegated_serror_exception_masking">Delegated SError exception masking</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.A is 0.

- If halting is allowed, an asynchronous External Debug Request debug event. For the definition of halting, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-2-Halting-the-PE-on-debug-events/-H2-2-1-Halting-allowed-and-halting-prohibited?lang=en#babiiffc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-2-Halting-the-PE-on-debug-events/-H2-2-1-Halting-allowed-and-halting-prohibited?lang=en#babiiffc">Halting allowed and halting prohibited</a> and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-5-External-Debug-Request-debug-event?lang=en#babgjjbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-5-External-Debug-Request-debug-event?lang=en#babgjjbd">External Debug Request debug event</a>.

- An event sent by the timer event stream for the PE. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D12-The-Generic-Timer-in-AArch64-state/-D12-2-The-AArch64-view-of-the-Generic-Timer/-D12-2-3-Event-streams?lang=en#cchjcdfe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D12-The-Generic-Timer-in-AArch64-state/-D12-2-The-AArch64-view-of-the-Generic-Timer/-D12-2-3-Event-streams?lang=en#cchjcdfe">Event streams</a>.

- An event caused by the clearing of the global monitor for the PE.

- An event sent by some <span class="small">IMPLEMENTATION DEFINED</span> mechanism.

- When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_wfxt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_wfxt">FEAT_WFxT</a> is implemented, for `WFET` instructions, a *local timeout event* caused by the virtual count threshold value, expressed in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-28-CNTVCT-EL0--Counter-timer-Virtual-Count-Register?lang=en#reg_aarch64_cntvct_el0">CNTVCT_EL0</a>, being equaled or exceeded.

<div class="documents-inline-definition-list">

I <sub>FRZZX</sub>  
<div id="frzzx">

Not all of the wakeup events in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state/-D1-7-1-Wait-for-Event?lang=en#kbmfc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state/-D1-7-1-Wait-for-Event?lang=en#kbmfc">R<sub>KBMFC</sub></a> set the Event Register.

</div>

</div>

###### D1.7.1.5 The Send Event instructions

<div class="documents-inline-definition-list">

R <sub>DQRMZ</sub>  
<div id="dqrmz">

The Send Event instructions are:

- `SEV`, Send Event: Causes an event to be signaled to all PEs in a multiprocessor system.

- `SEVL`, Send Event Local: Causes an event to be signaled locally without requiring the event to be signaled to other PEs in a multiprocessor system.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FVQBK</sub>  
<div id="fvqbk">

An `SEVL` instruction might signal an event to other PEs by an <span class="small">IMPLEMENTATION DEFINED</span> mechanism, but it is not required to do so.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HTDFW</sub>  
<div id="htdfw">

The mechanism that signals an event to other PEs is <span class="small">IMPLEMENTATION DEFINED</span>.

</div>

</div>

<div class="documents-inline-definition-list">

S <sub>XPLLW</sub>  
<div id="xpllw">

Standard software should not rely on low latency wakeup of another PE following execution of an `SEV` instruction. The latency before another PE wakes might be significantly greater and more variable than the latency resulting from a write that clears the global monitor of that PE. The preferred approach for performance is use of the `SEVL` and `LDXR` instructions, as described in the following:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state/-D1-7-1-Wait-for-Event?lang=en#mdsec__event_register" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state/-D1-7-1-Wait-for-Event?lang=en#mdsec__event_register">The Event Register</a>.
- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K11-Barrier-Litmus-Tests/-K11-3-Load-Acquire-Exclusive--Store-Release-Exclusive-and-barriers/-K11-3-4-Use-of-WFE-and-SEVL-with-locks?lang=en#sec_use_of_wfe_and_sevl_with_locks" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K11-Barrier-Litmus-Tests/-K11-3-Load-Acquire-Exclusive--Store-Release-Exclusive-and-barriers/-K11-3-4-Use-of-WFE-and-SEVL-with-locks?lang=en#sec_use_of_wfe_and_sevl_with_locks">Use of WFE and SEVL with locks</a>

<!-- -->

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RLHHM</sub>  
<div id="rlhhm">

When an event is signaled by an `SEV` instruction, the ordering of the event with respect to the completion of memory accesses by instructions before the `SEV` instruction is not guaranteed.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DVZXD</sub>  
<div id="dvzxd">

Arm recommends that software includes a `DSB` instruction before any `SEV` instruction. The `DSB` instruction ensures that no instructions, including any `SEV` instructions, that appear in program order after the `DSB` instruction, can execute until the `DSB` instruction has completed. See <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-9-Data-Synchronization-Barrier?lang=en#beicefjh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-9-Data-Synchronization-Barrier?lang=en#beicefjh">Data Synchronization Barrier</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QJDQV</sub>  
<div id="qjdqv">

The `SEVL` instruction appears to execute in program order relative to any subsequent `WFE` or `WFET` instruction executed on the same PE.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HWHBP</sub>  
<div id="hwhbp">

The behavior in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state/-D1-7-1-Wait-for-Event?lang=en#qjdqv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state/-D1-7-1-Wait-for-Event?lang=en#qjdqv">I<sub>QJDQV</sub></a> applies without the need for any explicit insertion of barrier instructions.

</div>

</div>
