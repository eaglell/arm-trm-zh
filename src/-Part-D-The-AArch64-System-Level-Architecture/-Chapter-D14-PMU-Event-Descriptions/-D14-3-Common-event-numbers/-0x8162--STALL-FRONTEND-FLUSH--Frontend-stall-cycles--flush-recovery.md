##### ​0x8162,
STALL_FRONTEND_FLUSH, Frontend stall cycles, flush recovery

##### `0x8162`, STALL_FRONTEND_FLUSH, Frontend stall cycles, flush recovery

The counter counts each cycle counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8160--STALL-FRONTEND-CPUBOUND--Frontend-stall-cycles--processor-bound?lang=en#event_stall_frontend_cpubound" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8160--STALL-FRONTEND-CPUBOUND--Frontend-stall-cycles--processor-bound?lang=en#event_stall_frontend_cpubound">STALL_FRONTEND_CPUBOUND</a> when the frontend is recovering from a pipeline flush.

The situations where the frontend is flushed are <span class="small">IMPLEMENTATION DEFINED</span>. For example, the frontend might be flushed on a branch misprediction or on a Context synchronization event.

For a multithreaded processor implementation, if the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-12-PMEVTYPER-n--EL0--Performance-Monitors-Event-Type-Registers--n---0---30?lang=en#reg_aarch64_pmevtypern_el0">PMEVTYPER&lt;n&gt;_EL0</a>.MT is 1, then the counter counts when the frontend is recovering from a pipeline flush for any PE in the multithreaded processor.
