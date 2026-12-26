##### ​0x8033,
ASE_SVE_FP_ADDSUB_SPEC, Floating-point operation speculatively executed,
Advanced SIMD or SVE add or subtract

##### `0x8033`, ASE_SVE_FP_ADDSUB_SPEC, Floating-point operation speculatively executed, Advanced SIMD or SVE add or subtract

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> floating-point add or subtract operation counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8030--FP-ADDSUB-SPEC--Floating-point-operation-speculatively-executed--add-or-subtract?lang=en#event_fp_addsub_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8030--FP-ADDSUB-SPEC--Floating-point-operation-speculatively-executed--add-or-subtract?lang=en#event_fp_addsub_spec">FP_ADDSUB_SPEC</a> due to any of the following A64 instructions:

- Advanced SIMD: FABD, FADD, or FSUB.
- SVE: FABD, FADD, FSUB, or FSUBR.
- SVE2: BFADD or BFSUB.

It is <span class="small">IMPLEMENTATION DEFINED</span> which floating-point add or subtract operations are counted in AArch32 state.
