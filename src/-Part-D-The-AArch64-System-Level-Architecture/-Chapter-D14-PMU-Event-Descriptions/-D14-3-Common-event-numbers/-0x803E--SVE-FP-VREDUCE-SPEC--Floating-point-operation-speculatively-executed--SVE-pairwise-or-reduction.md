##### ​0x803E,
SVE_FP_VREDUCE_SPEC, Floating-point operation speculatively executed,
SVE pairwise or reduction

##### `0x803E`, SVE_FP_VREDUCE_SPEC, Floating-point operation speculatively executed, SVE pairwise or reduction

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> floating-point treewise reduction or pairwise operations counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x803F--ASE-SVE-FP-VREDUCE-SPEC--Floating-point-operation-speculatively-executed--Advanced-SIMD-or-SVE-vector-reduction?lang=en#event_ase_sve_fp_vreduce_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x803F--ASE-SVE-FP-VREDUCE-SPEC--Floating-point-operation-speculatively-executed--Advanced-SIMD-or-SVE-vector-reduction?lang=en#event_ase_sve_fp_vreduce_spec">ASE_SVE_FP_VREDUCE_SPEC</a> due to any of the following instructions:

- SVE: FADDV, FMAXNMV, FMAXV, FMINNMV, or FMINV.
- SVE2: FADDP, FADDQV, FMAXNMP, FMAXNMQV, FMAXP, FMAXQV, FMINNMP, FMINNMQV, FMINP, or FMINQV.

> #### Note
>
> Treewise reduction instructions might be executed and counted as multiple pairwise operations.
