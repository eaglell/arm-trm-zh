##### ​D1.7.3
Pending Profiling exceptions

##### D1.7.3 Pending Profiling exceptions

<div class="documents-inline-definition-list">

I <sub>WNMSV</sub>  
<div id="wnmsv">

A <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state/-D1-7-3-Pending-Profiling-exceptions?lang=en#mdterm_pmu_exception_wfx_pending" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state/-D1-7-3-Pending-Profiling-exceptions?lang=en#mdterm_pmu_exception_wfx_pending">pending</a> asynchronous Profiling exception is not required to be a WFE wakeup event or WFI wakeup event.

Arm recommends that a pending unmasked asynchronous Profiling exception is treated as an <span class="small">IMPLEMENTATION DEFINED</span> wakeup event, to allow timely processing of the profiling event. For example, if other telemetry data needs to be collected by software from the system. However, if a Profiling exception becomes pending as the PE enters a low-power WFx state, then the PE might not have registered the pending Profiling exception before entering the WFx state.

A similar condition applies when using PMU, SPE, or TRBE interrupts, because the PE has to have asserted the interrupt request to the interrupt controller before entering the WFx state for it to be a wakeup event. This is due to <span class="small">IMPLEMENTATION SPECIFIC</span> timings that determine whether a profiling event causes a WFx wakeup or prevents the PE from entering the WFx state.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VPTQY</sub>  
<div id="vptqy">

In <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state/-D1-7-3-Pending-Profiling-exceptions?lang=en#wnmsv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state/-D1-7-3-Pending-Profiling-exceptions?lang=en#wnmsv">I<sub>WNMSV</sub></a>, <span id="mdterm_pmu_exception_wfx_pending">pending</span> means that, if the Profiling exception were unmasked, a Profiling exception would be taken by a simple sequential execution of the program before the execution of the next instruction.

</div>

</div>
