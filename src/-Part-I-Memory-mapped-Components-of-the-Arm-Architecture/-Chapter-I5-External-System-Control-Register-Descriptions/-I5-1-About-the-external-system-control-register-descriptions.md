#### ​I5.1 About the external system control
register descriptions

#### I5.1 About the external system control register descriptions

This chapter describes the external system control registers other than the external debug registers. That is, it describes:

An external view of the Performance Monitors registers  
Arm recommends that implementations provide access to the Performance Monitors registers through the <span class="small">OPTIONAL</span> External debug interface, and provide the <span class="small">OPTIONAL</span> memory-mapped interface to this interface:

- <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-2-External-Performance-Monitors-registers-summary?lang=en#cihgadbi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-2-External-Performance-Monitors-registers-summary?lang=en#cihgadbi">External Performance Monitors registers summary</a> lists the registers that are accessible in this view of the Performance Monitors, and describes their memory map.

- <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions?lang=en#external_pmu_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions?lang=en#external_pmu_registers">Performance Monitors external register descriptions</a> describes each of the memory-mapped registers.

<a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I3-Recommended-External-Interface-to-the-Performance-Monitors?lang=en#cegdjdjd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I3-Recommended-External-Interface-to-the-Performance-Monitors?lang=en#cegdjdjd">Recommended External Interface to the Performance Monitors</a> describes the recommended interface to these registers.

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension?lang=en#babgefcf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension?lang=en#babgefcf">The Performance Monitors Extension</a> describes the Performance Monitors. The following sections describe the System register interfaces to the Performance Monitors:
>
> - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers?lang=en#aarch64_performance_monitors_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers?lang=en#aarch64_performance_monitors_registers">Performance Monitors registers</a>, for accesses from an Exception level that is using AArch64.
>
> - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-4-Performance-Monitors-registers?lang=en#aarch32_performance_monitors_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-4-Performance-Monitors-registers?lang=en#aarch32_performance_monitors_registers">Performance Monitors registers</a>, for accesses from an Exception level that is using AArch32.

<!-- -->

An external view of the Activity Monitors Extension registers  
An implementation which supports the Activity Monitors Extension may support an optional external memory-mapped interface to the Activity Monitors Extension registers.

- <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-4-External-Activity-Monitors-Extension-registers-summary?lang=en#cjaedcgj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-4-External-Activity-Monitors-Extension-registers-summary?lang=en#cjaedcgj">External Activity Monitors Extension registers summary</a> lists the registers that are accessible in this view of the Activity Monitors, and describes their memory map.

- <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions?lang=en#external_amu_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-5-Activity-Monitors-external-register-descriptions?lang=en#external_amu_registers">Activity Monitors external register descriptions</a> describes each of the memory-mapped registers.

<a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I4-Recommended-External-Interface-to-the-Activity-Monitors?lang=en#recextiact" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I4-Recommended-External-Interface-to-the-Activity-Monitors?lang=en#recextiact">Recommended External Interface to the Activity Monitors</a> describes the recommended interface to these registers.

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D16-The-Activity-Monitors-Extension?lang=en#babhbbif" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D16-The-Activity-Monitors-Extension?lang=en#babhbbif">The Activity Monitors Extension</a> describes the Activity Monitors. The following sections describe the System register interfaces to the Activity Monitors:
>
> - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers?lang=en#aarch64_activity_monitors_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers?lang=en#aarch64_activity_monitors_registers">Activity Monitors registers</a>, for accesses from an Exception level that is using AArch64.
>
> - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers?lang=en#aarch32_activity_monitors_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-5-Activity-Monitors-registers?lang=en#aarch32_activity_monitors_registers">Activity Monitors registers</a>, for accesses from an Exception level that is using AArch32.

<!-- -->

The registers for the system level Generic Timer component  
Any implementation that includes the Generic Timer must include the memory-mapped system level component described in <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer?lang=en#cegiiegb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer?lang=en#cegiiegb">System Level Implementation of the Generic Timer</a>. In this chapter:

- <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-6-Generic-Timer-memory-mapped-registers-overview?lang=en#cihgjhhh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-6-Generic-Timer-memory-mapped-registers-overview?lang=en#cihgjhhh">Generic Timer memory-mapped registers overview</a> gives an overview of the registers, referring to <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer?lang=en#cegiiegb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer?lang=en#cegiiegb">System Level Implementation of the Generic Timer</a> for more information.

- <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions?lang=en#ext_generic_timer_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions?lang=en#ext_generic_timer_registers">Generic Timer memory-mapped register descriptions</a> describes each of the memory-mapped registers.

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D12-The-Generic-Timer-in-AArch64-state?lang=en#cchggdgb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D12-The-Generic-Timer-in-AArch64-state?lang=en#cchggdgb">The Generic Timer in AArch64 state</a> describes the Generic Timer component that is accessible using the System registers. The following sections describe the System register interfaces to that component:
>
> - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers?lang=en#aarch64_generic_timer_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers?lang=en#aarch64_generic_timer_registers">Generic Timer registers</a>, for accesses from an Exception level that is using AArch64.
>
> - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers?lang=en#aarch32_generic_timer_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers?lang=en#aarch32_generic_timer_registers">Generic Timer registers</a>, for accesses from an Exception level that is using AArch32.

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions?lang=en#autogen_registers_debug" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions?lang=en#autogen_registers_debug">External Debug Register Descriptions</a> describes the external debug registers.
>
> *Arm<sup>®</sup> Memory System Resource Partitioning and Monitoring* (MPAM) System Component Specification\* (ARM IHI 0099)\* describes the MPAM memory-mapped registers.
>
> *Arm<sup>®</sup> Reliability, Availability, and Serviceability (RAS) System Architecture, for A-profile architecture* (ARM IHI 0100) describes the RAS memory-mapped registers.
