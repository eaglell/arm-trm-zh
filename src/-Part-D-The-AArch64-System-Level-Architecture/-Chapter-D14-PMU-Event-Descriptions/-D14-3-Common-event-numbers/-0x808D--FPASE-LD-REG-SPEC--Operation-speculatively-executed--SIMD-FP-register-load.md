##### ​0x808D, FPASE_LD_REG_SPEC,
Operation speculatively executed, SIMD&FP register load

##### `0x808D`, FPASE_LD_REG_SPEC, Operation speculatively executed, SIMD&FP register load

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> operation that reads from memory counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x808C--FPASE-LDST-REG-SPEC--Operation-speculatively-executed--SIMD-FP-register-load-or-store?lang=en#event_fpase_ldst_reg_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x808C--FPASE-LDST-REG-SPEC--Operation-speculatively-executed--SIMD-FP-register-load-or-store?lang=en#event_fpase_ldst_reg_spec">FPASE_LDST_REG_SPEC</a> due to any of the following A64 instructions:

- Scalar: LDP (SIMD&FP) or LDR (SIMD&FP).
- Advanced SIMD: LD1, LD1R, LDNP, LDP, LDR, or LDUR.
- When FEAT_LRCPC3 is implemented, Advanced SIMD: LDAP1 or LDAPUR.

It is <span class="small">IMPLEMENTATION DEFINED</span> which load operations are counted in AArch32 state.
