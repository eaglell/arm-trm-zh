##### ​0x008A, EXC_HVC, Exception taken,
Hypervisor Call

##### `0x008A`, EXC_HVC, Exception taken, Hypervisor Call

The counter counts each Hypervisor Call exception counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0009--EXC-TAKEN--Exception-taken?lang=en#event_exc_taken" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0009--EXC-TAKEN--Exception-taken?lang=en#event_exc_taken">EXC_TAKEN</a>.

The counter does not count HVC instructions that are <span class="small">UNDEFINED</span>.

When FEAT_PMUv3p8 is not implemented, this is an <span class="small">IMPLEMENTATION DEFINED</span> event.
