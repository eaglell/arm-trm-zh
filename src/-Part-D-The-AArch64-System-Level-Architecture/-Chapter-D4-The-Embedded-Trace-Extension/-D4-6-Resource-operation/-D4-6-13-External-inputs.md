##### ​D4.6.13
External inputs

##### D4.6.13 External inputs

<div class="documents-inline-definition-list">

I <sub>TPPSC</sub>  
<div id="tppsc">

The trace unit uses the PMU events as External Inputs.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MTGKB</sub>  
<div id="mtgkb">

If a PMU event number that is selected is not implemented, then the External Input resource event is inactive.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YCNCR</sub>  
<div id="ycncr">

Unless otherwise specified by the PMU event, the following events are selectable by the trace unit:

- If FEAT_PMUv3 is implemented, all Common architectural and microarchitectural events implemented by the PMU.

- If FEAT_PMUv3 is not implemented, all PMU events required by the Performance Monitors Extension. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-6-Required-events?lang=en#pmu_required_events" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-6-Required-events?lang=en#pmu_required_events">Required events</a>.

  > #### Note
  >
  > This includes all events required by other implemented extensions.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x400F--PMU-HOVFS--PMU-overflow--counters-reserved-for-use-by-EL2?lang=en#event_pmu_hovfs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x400F--PMU-HOVFS--PMU-overflow--counters-reserved-for-use-by-EL2?lang=en#event_pmu_hovfs">PMU_HOVFS</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x400D--PMU-OVFS--PMU-overflow--counters-accessible-to-EL1-and-EL0?lang=en#event_pmu_ovfs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x400D--PMU-OVFS--PMU-overflow--counters-accessible-to-EL1-and-EL0?lang=en#event_pmu_ovfs">PMU_OVFS</a>.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_trbe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_trbe">FEAT_TRBE</a> is implemented, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x400E--TRB-TRIG--Trace-buffer-Trigger-Event?lang=en#event_trb_trig" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x400E--TRB-TRIG--Trace-buffer-Trigger-Event?lang=en#event_trb_trig">TRB_TRIG</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XJBHV</sub>  
<div id="xjbhv">

Additional ASIC-specific events can be selected by using a number in the <span class="small">IMPLEMENTATION DEFINED</span> region.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VWHTZ</sub>  
<div id="vwhtz">

There is no requirement that all <span class="small">IMPLEMENTATION DEFINED</span> events are visible by the trace unit, PMU counters, and the `PMUEVENT bus`.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PHDQT</sub>  
<div id="phdqt">

For ETE, export of PMU events to the trace unit is not affected by PMCR.X or PMCR_EL0.X.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RFWZB</sub>  
<div id="rfwzb">

When self-hosted trace is <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D3-AArch64-Self-hosted-Trace/-D3-1-About-self-hosted-trace/-D3-1-2-Register-controls-to-enable-self-hosted-trace?lang=en#sh_trace_enabled" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D3-AArch64-Self-hosted-Trace/-D3-1-About-self-hosted-trace/-D3-1-2-Register-controls-to-enable-self-hosted-trace?lang=en#sh_trace_enabled">enabled</a> and tracing is prohibited, only the PMU events defined by rules <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-13-External-inputs?lang=en#vbcbz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-13-External-inputs?lang=en#vbcbz">R<sub>VBCBZ</sub></a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-13-External-inputs?lang=en#krsmy" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-13-External-inputs?lang=en#krsmy">R<sub>KRSMY</sub></a> are exported to the trace unit.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WSXTC</sub>  
<div id="wsxtc">

When self-hosted trace is <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D3-AArch64-Self-hosted-Trace/-D3-1-About-self-hosted-trace/-D3-1-2-Register-controls-to-enable-self-hosted-trace?lang=en#sh_trace_disabled" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D3-AArch64-Self-hosted-Trace/-D3-1-About-self-hosted-trace/-D3-1-2-Register-controls-to-enable-self-hosted-trace?lang=en#sh_trace_disabled">disabled</a> and counting in the current Security state of the PE is prohibited, only the PMU events defined by rules <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-13-External-inputs?lang=en#vbcbz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-13-External-inputs?lang=en#vbcbz">R<sub>VBCBZ</sub></a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-13-External-inputs?lang=en#krsmy" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-13-External-inputs?lang=en#krsmy">R<sub>KRSMY</sub></a> are exported to the trace unit.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VBCBZ</sub>  
<div id="vbcbz">

The following PMU events are always exported to the trace unit:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x4018--CTI-TRIGOUT4--Cross-trigger-Interface-output-trigger-4?lang=en#event_cti_trigout4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x4018--CTI-TRIGOUT4--Cross-trigger-Interface-output-trigger-4?lang=en#event_cti_trigout4">CTI_TRIGOUT4</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x4019--CTI-TRIGOUT5--Cross-trigger-Interface-output-trigger-5?lang=en#event_cti_trigout5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x4019--CTI-TRIGOUT5--Cross-trigger-Interface-output-trigger-5?lang=en#event_cti_trigout5">CTI_TRIGOUT5</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x401A--CTI-TRIGOUT6--Cross-trigger-Interface-output-trigger-6?lang=en#event_cti_trigout6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x401A--CTI-TRIGOUT6--Cross-trigger-Interface-output-trigger-6?lang=en#event_cti_trigout6">CTI_TRIGOUT6</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x401B--CTI-TRIGOUT7--Cross-trigger-Interface-output-trigger-7?lang=en#event_cti_trigout7" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x401B--CTI-TRIGOUT7--Cross-trigger-Interface-output-trigger-7?lang=en#event_cti_trigout7">CTI_TRIGOUT7</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x400D--PMU-OVFS--PMU-overflow--counters-accessible-to-EL1-and-EL0?lang=en#event_pmu_ovfs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x400D--PMU-OVFS--PMU-overflow--counters-accessible-to-EL1-and-EL0?lang=en#event_pmu_ovfs">PMU_OVFS</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x400E--TRB-TRIG--Trace-buffer-Trigger-Event?lang=en#event_trb_trig" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x400E--TRB-TRIG--Trace-buffer-Trigger-Event?lang=en#event_trb_trig">TRB_TRIG</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x400C--TRB-WRAP--Trace-buffer-current-write-pointer-wrapped?lang=en#event_trb_wrap" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x400C--TRB-WRAP--Trace-buffer-current-write-pointer-wrapped?lang=en#event_trb_wrap">TRB_WRAP</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KRSMY</sub>  
<div id="krsmy">

The following PMU events are always exported to the trace unit, unless self-hosted trace is <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D3-AArch64-Self-hosted-Trace/-D3-1-About-self-hosted-trace/-D3-1-2-Register-controls-to-enable-self-hosted-trace?lang=en#sh_trace_enabled" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D3-AArch64-Self-hosted-Trace/-D3-1-About-self-hosted-trace/-D3-1-2-Register-controls-to-enable-self-hosted-trace?lang=en#sh_trace_enabled">enabled</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-74-TRFCR-EL2--Trace-Filter-Control-Register--EL2-?lang=en#reg_aarch64_trfcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-74-TRFCR-EL2--Trace-Filter-Control-Register--EL2-?lang=en#reg_aarch64_trfcr_el2">TRFCR_EL2</a>.E2TRE is 0:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x400F--PMU-HOVFS--PMU-overflow--counters-reserved-for-use-by-EL2?lang=en#event_pmu_hovfs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x400F--PMU-HOVFS--PMU-overflow--counters-reserved-for-use-by-EL2?lang=en#event_pmu_hovfs">PMU_HOVFS</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QPDHK</sub>  
<div id="qpdhk">

When multiple occurrences of the same PMU event occur during the same cycle, the trace unit only observes a single occurrence of the PMU event.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MHHNV</sub>  
<div id="mhhnv">

The operation of the PMU events and the generation of trace within the trace unit are not tightly coupled, and there is no guarantee that enabling ViewInst due to a PMU event will cause the instruction that caused the PMU event to be traced.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XGMPN</sub>  
<div id="xgmpn">

When the PMU event SW_INCR is selected as an External Input and PMSWINC_EL0 is written from EL2 or EL3, the External Input is asserted if any bit \[n\] written has the value 1 and the relevant PMU counter \<n\> is implemented.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BXPZK</sub>  
<div id="bxpzk">

When the PMU event SW_INCR is selected as an External Input and PMSWINC_EL0 is written from EL1 or EL0, the External Input is asserted if any bit \[n\] written has the value 1 and the relevant PMU counter \<n\> is implemented and any of the following are true:

- EL2 is implemented and enabled in the current Security state and \<n\> is less than MDCR_EL2.HPMN.

- EL2 is implemented and disabled in the current Security state.

- EL2 is not implemented.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TTPPY</sub>  
<div id="ttppy">

In a PE where the trace unit reset is independent of the PE Warm reset and the CTI reset is independent of the PE Warm reset, transmission of the CTI_TRIGOUTn events from the CTI to the trace unit is unaffected by a PE Warm reset.

</div>

</div>

###### D4.6.13.1 Operation while in Paused state

<div class="documents-inline-definition-list">

I <sub>HZLDV</sub>  
<div id="hzldv">

The External Input Selectors are guaranteed to be active while in the Paused state. This is so that while the resources are Paused any cross trigger event is not lost but will occur when the resources resume running.

TRCRSR.EXTIN provides a mechanism to capture the sticky state of the External Input Selectors while in the Paused state so that the ETE state can be saved and restored.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZQFND</sub>  
<div id="zqfnd">

When one or more selected External Inputs have been asserted, while the resources are in the Paused state, the trace unit retains the knowledge that one or more selected External Inputs have been asserted.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KCXLF</sub>  
<div id="kcxlf">

While the resources are in the Pausing or Paused states and the trace unit is not disabled and is not in the low-power state, when an External Input Selector n detects the selected External Input is asserted, the trace unit performs an indirect write to set <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-54-TRCRSR--Trace-Resources-Status-Register?lang=en#reg_aarch64_trcrsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-54-TRCRSR--Trace-Resources-Status-Register?lang=en#reg_aarch64_trcrsr">TRCRSR</a>.EXTIN\[n\] to 1.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QWYSK</sub>  
<div id="qwysk">

When the resources enter the Running state while <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-54-TRCRSR--Trace-Resources-Status-Register?lang=en#reg_aarch64_trcrsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-54-TRCRSR--Trace-Resources-Status-Register?lang=en#reg_aarch64_trcrsr">TRCRSR</a>.EXTIN\[n\] is 1, the External Input Selector resource is active for a single PE clock cycle, and the trace unit clears <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-54-TRCRSR--Trace-Resources-Status-Register?lang=en#reg_aarch64_trcrsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-54-TRCRSR--Trace-Resources-Status-Register?lang=en#reg_aarch64_trcrsr">TRCRSR</a>.EXTIN\[n\] and considers the action an indirect write to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-54-TRCRSR--Trace-Resources-Status-Register?lang=en#reg_aarch64_trcrsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-54-TRCRSR--Trace-Resources-Status-Register?lang=en#reg_aarch64_trcrsr">TRCRSR</a>.

</div>

</div>

###### D4.6.13.2 Operation while in low-power state

<div class="documents-inline-definition-list">

R <sub>KVFVS</sub>  
<div id="kvfvs">

While the trace unit is in the low-power state, the External Input Selectors are inactive.

</div>

</div>
