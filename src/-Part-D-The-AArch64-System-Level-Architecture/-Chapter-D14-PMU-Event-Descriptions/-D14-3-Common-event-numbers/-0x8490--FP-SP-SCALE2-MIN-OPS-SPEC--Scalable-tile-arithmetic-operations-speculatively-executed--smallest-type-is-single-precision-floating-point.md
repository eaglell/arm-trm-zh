##### ​0x8490,
FP_SP_SCALE2_MIN_OPS_SPEC, Scalable tile arithmetic operations
speculatively executed, smallest type is single-precision
floating-point

##### `0x8490`, FP_SP_SCALE2_MIN_OPS_SPEC, Scalable tile arithmetic operations speculatively executed, smallest type is single-precision floating-point

The counter increments by *v* for each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> scalable tile arithmetic operation, due to an instruction where the smallest type was single-precision floating-point.

Where *v* is a value such that (*v*×(VL÷128)²) is the number of arithmetic operations carried out by the operation or instruction which causes the counter to increment.

The counter does not count operations that are counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x80C1--FP-FIXED-OPS-SPEC--Non-scalable-element-arithmetic-operations-speculatively-executed--floating-point?lang=en#event_fp_fixed_ops_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x80C1--FP-FIXED-OPS-SPEC--Non-scalable-element-arithmetic-operations-speculatively-executed--floating-point?lang=en#event_fp_fixed_ops_spec">FP_FIXED_OPS_SPEC</a> or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x80C0--FP-SCALE-OPS-SPEC--Scalable-element-arithmetic-operations-speculatively-executed--floating-point?lang=en#event_fp_scale_ops_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x80C0--FP-SCALE-OPS-SPEC--Scalable-element-arithmetic-operations-speculatively-executed--floating-point?lang=en#event_fp_scale_ops_spec">FP_SCALE_OPS_SPEC</a>.
