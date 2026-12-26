#### ​D16.1 About the Activity Monitors
Extension

#### D16.1 About the Activity Monitors Extension

The Activity Monitors Extension is an <span class="small">OPTIONAL</span> extension to the Armv8.4 architecture.

The Activity Monitors Extension implements version 1 of the Activity Monitors architecture, AMUv1, and interfaces to the registers defined by AMUv1, the Activity Monitors registers.

Version 1 of the Activity Monitors architecture implements:

- A counter group of four architected 64-bit event counters. The events counted by the architected event counter are fixed and architecturally defined.

  > #### Note
  >
  > The Activity Monitors architecture provides space for up to 16 architected event counters. Future versions of the Activity Monitors architecture might use this space to implement additional architected event counters.

- A counter group of up to 16 auxiliary 64-bit event counters. The event counted for each auxiliary event counter can be fixed or programmable, and whether it is fixed or programmable is <span class="small">IMPLEMENTATION DEFINED</span>. When the event counted by an auxiliary event counter is fixed, this event is <span class="small">IMPLEMENTATION DEFINED</span>.

- Controls for enabling and disabling counters.

- When the event counted by an auxiliary event counter is programmable, controls for assigning an event to the counter.

- Controls that determine whether the activity monitor counters continue to count while the PE is halted in Debug state.

The read-only registers <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#babfdjja" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#babfdjja">AMCFGR</a> and <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#babhdjcj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#babhdjcj">AMCGCR</a> provide information about features supported by the Activity Monitors Extension, the number of counter groups implemented, the total number of counters implemented, the number of counters implemented within each group, and the size of the counters.

The Activity Monitors Extension provides:

- A mandatory System register interface to the Activity Monitors System registers, for both AArch64 and AArch32 states.

  <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-3-Functional-index-of-AArch64-registers-and-System-instructions/-K14-3-5-Activity-monitors-System-registers?lang=en#register_functional_index_aarch64_activity_monitors_system" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-3-Functional-index-of-AArch64-registers-and-System-instructions/-K14-3-5-Activity-monitors-System-registers?lang=en#register_functional_index_aarch64_activity_monitors_system">AArch64 Activity Monitors System registers</a> lists the AArch64 Activity Monitors System registers, and <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-5-Functional-index-of-AArch32-registers-and-System-instructions/-K14-5-5-Activity-Monitors-System-registers?lang=en#register_functional_index_aarch32_activity_monitors_system" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-5-Functional-index-of-AArch32-registers-and-System-instructions/-K14-5-5-Activity-Monitors-System-registers?lang=en#register_functional_index_aarch32_activity_monitors_system">AArch32 Activity Monitors System registers</a> lists the AArch32 Activity Monitors System registers. <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#tbl_babbbehc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#tbl_babbbehc">Table K14-3</a> shows the relationship between the AArch64 and the AArch32 Activity Monitors System registers.

- Controls that allow software to enable or disable access by software running at lower Exception levels to the Activity Monitors registers.

- When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_amuv1p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_amuv1p1">FEAT_AMUv1p1</a> is implemented, and the hypervisor is using AArch64, offset registers that support virtualization of the Activity Monitor event counters.

- An optional external interface providing read-only memory-mapped access to the Activity Monitors registers.

  <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-6-Alphabetical-index-of-memory-mapped-registers?lang=en#register_alphabetic_index_ext" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-6-Alphabetical-index-of-memory-mapped-registers?lang=en#register_alphabetic_index_ext">Alphabetical index of memory-mapped registers</a> lists the Activity Monitors memory-mapped registers. For more information on the recommended external interface, see <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I4-Recommended-External-Interface-to-the-Activity-Monitors?lang=en#recextiact" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I4-Recommended-External-Interface-to-the-Activity-Monitors?lang=en#recextiact">Recommended External Interface to the Activity Monitors</a>.
