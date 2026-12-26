##### ​0x8372, SME_FP_FMA_SPEC,
Operation speculatively executed, SME floating-point multiply-add or
multiply-subtract

##### `0x8372`, SME_FP_FMA_SPEC, Operation speculatively executed, SME floating-point multiply-add or multiply-subtract

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> floating-point multiply-add, multiply-add long, multiply-subtract, or multiply-subtract long operation counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8373--SE-FP-FMA-SPEC--Operation-speculatively-executed--Advanced-SIMD--SVE--or-SME-SIMD-floating-point-multiply-add-or-multiply-subtract?lang=en#event_se_fp_fma_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8373--SE-FP-FMA-SPEC--Operation-speculatively-executed--Advanced-SIMD--SVE--or-SME-SIMD-floating-point-multiply-add-or-multiply-subtract?lang=en#event_se_fp_fma_spec">SE_FP_FMA_SPEC</a> due to any of the following instructions:

- SME2: BFMLA, BFMLAL, BFMLS, BFMLSL, FMLA, FMLAL, FMLALL, FMLS, or FMLSL.
