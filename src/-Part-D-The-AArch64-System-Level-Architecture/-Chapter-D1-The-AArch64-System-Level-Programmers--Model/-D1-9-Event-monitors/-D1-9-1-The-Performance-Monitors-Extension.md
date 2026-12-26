##### ​D1.9.1 The Performance Monitors
Extension

##### D1.9.1 The Performance Monitors Extension

<div class="documents-inline-definition-list">

I <sub>ZSPVV</sub>  
<div id="zspvv">

The System registers provide access to a Performance Monitoring Unit (PMU), defined as the <span class="small">OPTIONAL</span> Performance Monitors Extension to the architecture, a non-invasive debug resource that provides information about the operation of the PE.

The PMU provides:

- A 64-bit cycle counter.

- An <span class="small">IMPLEMENTATION DEFINED</span> number of event counters. If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_pmuv3p5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_pmuv3p5">FEAT_PMUv3p5</a> is implemented, the event counters are 64-bit unsigned counters, otherwise the event counters are 32-bit event counters.Each event counter can be configured to count occurrences of a specified event. The events that can be counted are:

  - Architectural and microarchitectural events that are likely to be consistent across many microarchitectures. The PMU architecture uses event numbers to identify an event, and the PMU specification defines which event number must be used for each of these architectural and microarchitectural events.

  - <span class="small">IMPLEMENTATION SPECIFIC</span> events. The PMU specification reserves event numbers for <span class="small">IMPLEMENTATION SPECIFIC</span> events.

- An <span class="small">OPTIONAL</span> 64-bit instructions counter.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension?lang=en#babgefcf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension?lang=en#babgefcf">The Performance Monitors Extension</a>.

</div>

</div>
