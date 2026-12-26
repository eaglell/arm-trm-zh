##### ​0x808A, BASE_ST_REG_SPEC,
Operation speculatively executed, general-purpose register
store

##### `0x808A`, BASE_ST_REG_SPEC, Operation speculatively executed, general-purpose register store

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> operation that writes to memory counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8088--BASE-LDST-REG-SPEC--Operation-speculatively-executed--general-purpose-register-load--store--or-prefetch?lang=en#event_base_ldst_reg_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8088--BASE-LDST-REG-SPEC--Operation-speculatively-executed--general-purpose-register-load--store--or-prefetch?lang=en#event_base_ldst_reg_spec">BASE_LDST_REG_SPEC</a> due to a general-purpose register store instruction.

It is <span class="small">IMPLEMENTATION DEFINED</span> whether the counter counts operations due to `DC ZVA` instructions.

It is <span class="small">IMPLEMENTATION DEFINED</span> which store operations are counted in AArch32 state.
