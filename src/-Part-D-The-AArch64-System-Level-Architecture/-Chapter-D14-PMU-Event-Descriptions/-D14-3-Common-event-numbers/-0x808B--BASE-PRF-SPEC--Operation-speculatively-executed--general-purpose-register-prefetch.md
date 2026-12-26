##### ​0x808B, BASE_PRF_SPEC,
Operation speculatively executed, general-purpose register
prefetch

##### `0x808B`, BASE_PRF_SPEC, Operation speculatively executed, general-purpose register prefetch

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> prefetch operation counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8088--BASE-LDST-REG-SPEC--Operation-speculatively-executed--general-purpose-register-load--store--or-prefetch?lang=en#event_base_ldst_reg_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8088--BASE-LDST-REG-SPEC--Operation-speculatively-executed--general-purpose-register-load--store--or-prefetch?lang=en#event_base_ldst_reg_spec">BASE_LDST_REG_SPEC</a> due to any of the following A64 instructions:

- Scalar: PRFM, PRFUM, or RPRFM.

It is <span class="small">IMPLEMENTATION DEFINED</span> which prefetch operations are counted in AArch32 state.
