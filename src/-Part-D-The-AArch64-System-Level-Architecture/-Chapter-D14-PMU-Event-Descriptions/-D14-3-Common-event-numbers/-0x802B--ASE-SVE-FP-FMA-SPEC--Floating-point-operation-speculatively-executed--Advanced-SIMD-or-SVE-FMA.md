##### ​0x802B,
ASE_SVE_FP_FMA_SPEC, Floating-point operation speculatively executed,
Advanced SIMD or SVE FMA

##### `0x802B`, ASE_SVE_FP_FMA_SPEC, Floating-point operation speculatively executed, Advanced SIMD or SVE FMA

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> floating-point fused multiply-add or multiply-subtract operation counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8028--FP-FMA-SPEC--Floating-point-operation-speculatively-executed--FMA?lang=en#event_fp_fma_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8028--FP-FMA-SPEC--Floating-point-operation-speculatively-executed--FMA?lang=en#event_fp_fma_spec">FP_FMA_SPEC</a> due to any of the following A64 instructions:

- Advanced SIMD: FMLA or FMLS.
- When FEAT_BF16 is implemented, Advanced SIMD: BFMLALB or BFMLALT.
- When FEAT_FCMA is implemented, Advanced SIMD: FCMLA.
- When FEAT_FP8FMA is implemented, Advanced SIMD: FMLALB, FMLALLBB, FMLALLBT, FMLALLTB, FMLALLTT, or FMLALT.
- When FEAT_FHM is implemented, Advanced SIMD: FMLAL, FMLAL2, FMLSL, or FMLSL2.
- SVE: BFMLALB, BFMLALT, FCMLA, FMAD, FMLA, FMLS, FMSB, FNMAD, FNMLA, FNMLS, FNMSB, or FTMAD.
- SVE2: BFMLA, BFMLS, BFMLSLB, BFMLSLT, FMLALB, FMLALLBB, FMLALLBT, FMLALLTB, FMLALLTT, FMLALT, FMLSLB, or FMLSLT.

It is <span class="small">IMPLEMENTATION DEFINED</span> which floating-point fused multiply-add or multiply-subtract operations are counted in AArch32 state.
