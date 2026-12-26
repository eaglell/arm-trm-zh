##### ​0x808E, FPASE_ST_REG_SPEC,
Operation speculatively executed, SIMD&FP register store

##### `0x808E`, FPASE_ST_REG_SPEC, Operation speculatively executed, SIMD&FP register store

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> operation that writes to memory counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x808C--FPASE-LDST-REG-SPEC--Operation-speculatively-executed--SIMD-FP-register-load-or-store?lang=en#event_fpase_ldst_reg_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x808C--FPASE-LDST-REG-SPEC--Operation-speculatively-executed--SIMD-FP-register-load-or-store?lang=en#event_fpase_ldst_reg_spec">FPASE_LDST_REG_SPEC</a> due to any of the following A64 instructions:

- Scalar: STP (SIMD&FP) or STR (SIMD&FP).
- Advanced SIMD: ST1, STNP, STP, STR, or STUR.
- When FEAT_LRCPC3 is implemented, Advanced SIMD: STL1 or STLUR.

It is <span class="small">IMPLEMENTATION DEFINED</span> which store operations are counted in AArch32 state.
