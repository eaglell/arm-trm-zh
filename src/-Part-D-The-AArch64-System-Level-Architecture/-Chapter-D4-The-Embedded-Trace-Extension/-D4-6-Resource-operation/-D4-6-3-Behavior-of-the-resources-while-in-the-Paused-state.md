##### ​D4.6.3
Behavior of the resources while in the Paused state

##### D4.6.3 Behavior of the resources while in the Paused state

<div class="documents-inline-definition-list">

I <sub>YXKSQ</sub>  
<div id="yxksq">

The behavior of the resources when the PE enters the low-power state or a Trace Prohibited region differs from other trace architectures defined by Arm.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FHYQW</sub>  
<div id="fhyqw">

While the resources are in the Paused state and the trace unit is not disabled, the resources do not lose resource events that are in transition, except those permitted when moving through the Pausing state of the resources. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-2-Behavior-of-the-resources-while-in-the-Pausing-state?lang=en#mdsec_disabling_resources" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-2-Behavior-of-the-resources-while-in-the-Pausing-state?lang=en#mdsec_disabling_resources">Behavior of the resources while in the Pausing state</a> for details on the resource events that are permitted to be lost when in the Pausing state.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HZRSS</sub>  
<div id="hzrss">

While the resources are in the Paused state, the resources might not observe resource events that are in transition until after the resources leave the Paused state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YWQNQ</sub>  
<div id="ywqnq">

While the resources are in the Paused state, the resources remain in the state they are in.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BQSMN</sub>  
<div id="bqsmn">

While the resources are in the Paused state, the trace unit drives all External Outputs low.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MVZYP</sub>  
<div id="mvzyp">

When the trace unit becomes disabled and the resources enter the Paused state, and not before, the trace unit might set <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-62-TRCSTATR--Trace-Status-Register?lang=en#reg_aarch64_trcstatr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-62-TRCSTATR--Trace-Status-Register?lang=en#reg_aarch64_trcstatr">TRCSTATR</a>.PMSTABLE to 1.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RWNTS</sub>  
<div id="rwnts">

While <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-62-TRCSTATR--Trace-Status-Register?lang=en#reg_aarch64_trcstatr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-62-TRCSTATR--Trace-Status-Register?lang=en#reg_aarch64_trcstatr">TRCSTATR</a>.PMSTABLE is set to 1, all resources and resource events remain in a quiescent state.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZSHWT</sub>  
<div id="zshwt">

The behavior of the External Input Selectors is detailed in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-13-External-inputs?lang=en#mdsec_pausing_exting_selector_event" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-6-Resource-operation/-D4-6-13-External-inputs?lang=en#mdsec_pausing_exting_selector_event">Operation while in Paused state</a>.

</div>

</div>
