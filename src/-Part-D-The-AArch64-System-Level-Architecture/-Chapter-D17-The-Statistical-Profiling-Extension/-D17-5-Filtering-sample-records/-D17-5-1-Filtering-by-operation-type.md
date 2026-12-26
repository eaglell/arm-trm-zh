##### ​D17.5.1
Filtering by operation type

##### D17.5.1 Filtering by operation type

<div class="documents-inline-definition-list">

I <sub>BWNKX</sub>  
<div id="bwnkx">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-12-PMSFCR-EL1--Sampling-Filter-Control-Register?lang=en#reg_aarch64_pmsfcr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-12-PMSFCR-EL1--Sampling-Filter-Control-Register?lang=en#reg_aarch64_pmsfcr_el1">PMSFCR_EL1</a>.FT enables filtering by operation type. When enabled <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-12-PMSFCR-EL1--Sampling-Filter-Control-Register?lang=en#reg_aarch64_pmsfcr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-12-PMSFCR-EL1--Sampling-Filter-Control-Register?lang=en#reg_aarch64_pmsfcr_el1">PMSFCR_EL1</a>.{ST, LD, B, FP, SIMD, STm, LDm, Bm, FPm, SIMDm} define the collected types.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZZTZL</sub>  
<div id="zztzl">

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft">FEAT_SPE_EFT</a> is implemented, the following values are defined:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-12-PMSFCR-EL1--Sampling-Filter-Control-Register?lang=en#reg_aarch64_pmsfcr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-12-PMSFCR-EL1--Sampling-Filter-Control-Register?lang=en#reg_aarch64_pmsfcr_el1">PMSFCR_EL1</a>.{SIMD, FP, ST, LD, B} are the operation type filter controls, `ctrl`.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-12-PMSFCR-EL1--Sampling-Filter-Control-Register?lang=en#reg_aarch64_pmsfcr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-12-PMSFCR-EL1--Sampling-Filter-Control-Register?lang=en#reg_aarch64_pmsfcr_el1">PMSFCR_EL1</a>.{SIMDm, FPm, STm, LDm, Bm} are the operation type filter mask, `mask`.

- `flags` is a five bit value {SIMD, FP, B, LD, ST} that defines the type of the sampled operation.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NYZKJ</sub>  
<div id="nyzkj">

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft">FEAT_SPE_EFT</a> is not implemented:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-12-PMSFCR-EL1--Sampling-Filter-Control-Register?lang=en#reg_aarch64_pmsfcr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-12-PMSFCR-EL1--Sampling-Filter-Control-Register?lang=en#reg_aarch64_pmsfcr_el1">PMSFCR_EL1</a>.{ST, LD, B} are the operation type filter controls, `ctrl`.

- The operation type filter mask, `mask`, is zero.

- `flags` is a three bit value {ST, LD, B} that defines the type of the sampled operation.

Filtering by SIMD&FP types is not supported.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>DSNMB</sub>  
<div id="dsnmb">

The operation types are defined as follows:

ST  
Means a sampled store operation, including all atomic operations. That is, an operation counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0071--ST-SPEC--Operation-speculatively-executed--store?lang=en#event_st_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0071--ST-SPEC--Operation-speculatively-executed--store?lang=en#event_st_spec">ST_SPEC</a>.

LD  
Means a sampled load operation, including atomic operations that return a value to a register. That is, an operation counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0070--LD-SPEC--Operation-speculatively-executed--load?lang=en#event_ld_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0070--LD-SPEC--Operation-speculatively-executed--load?lang=en#event_ld_spec">LD_SPEC</a>.

B  
Means a sampled branch operation, including direct and indirect branches and exception returns. That is, an operation counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0076--PC-WRITE-SPEC--Operation-speculatively-executed--Software-change-of-the-PC?lang=en#event_pc_write_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x0076--PC-WRITE-SPEC--Operation-speculatively-executed--Software-change-of-the-PC?lang=en#event_pc_write_spec">PC_WRITE_SPEC</a>, including branches which are not taken, but excluding <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-49-BRK?lang=en#isa_brk" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-49-BRK?lang=en#isa_brk"><code>BRK</code></a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-471-SVC?lang=en#isa_svc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-471-SVC?lang=en#isa_svc"><code>SVC</code></a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-175-HVC?lang=en#isa_hvc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-175-HVC?lang=en#isa_hvc"><code>HVC</code></a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-375-SMC?lang=en#isa_smc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-375-SMC?lang=en#isa_smc"><code>SMC</code></a>, and <span class="small">UNDEFINED</span> instructions which generate exceptions. It is <span class="small">IMPLEMENTATION DEFINED</span> whether <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-178-ISB?lang=en#isa_isb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-178-ISB?lang=en#isa_isb"><code>ISB</code></a> is sampled as a branch operation.

FP  
Means a sampled floating-point operations including all of the following:

- Floating-point data-processing operations, including scalar, Advanced SIMD, SVE, and SME floating-point data-processing operations. That is, operations counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8010--FP-SPEC--Floating-point-operation-speculatively-executed--including-SIMD?lang=en#event_fp_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8010--FP-SPEC--Floating-point-operation-speculatively-executed--including-SIMD?lang=en#event_fp_spec">FP_SPEC</a>.

- Scalar load/store of a SIMD&FP register or pair of SIMD&FP registers, excluding loads/stores of Q registers, load and replicate, and structure loads/stores.

Only supported when <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft">FEAT_SPE_EFT</a> is implemented.

SIMD  
Means a sampled SIMD operation, including all of the following:

- Advanced SIMD, SVE, or SME SIMD data-processing operations.

- Structure load/store of one or more SIMD&FP registers.

- Load and replicate to one or more SIMD&FP registers.

- Scalar load/store of a SIMD&FP Q register or pair of Q registers.

- SVE or SME load/store.

That is, an operation counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8004--SIMD-INST-SPEC--Operation-speculatively-executed--SIMD?lang=en#event_simd_inst_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x8004--SIMD-INST-SPEC--Operation-speculatively-executed--SIMD?lang=en#event_simd_inst_spec">SIMD_INST_SPEC</a>.

Only supported when <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft">FEAT_SPE_EFT</a> is implemented.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZWMZT</sub>  
<div id="zwmzt">

An operation might be more than one type, in which case the `flags` field has all applicable bits set. For example:

- A scalar load of a single SIMD&FP register has both the `FP` and `LD` bits set.

- An Atomic operation that returns a value to the PE has both the `LD` and `ST` bits set.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YGCFK</sub>  
<div id="ygcfk">

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft">FEAT_SPE_EFT</a> is implemented and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-12-PMSFCR-EL1--Sampling-Filter-Control-Register?lang=en#reg_aarch64_pmsfcr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-12-PMSFCR-EL1--Sampling-Filter-Control-Register?lang=en#reg_aarch64_pmsfcr_el1">PMSFCR_EL1</a>.FT is 1, all of the following apply:

- The sampled operation is discarded if the following is true:

      (!IsZero(ctrl AND NOT mask) && IsZero(flags AND (ctrl AND NOT mask)))

  That is, the SPU applies a Boolean-OR filter based on each of the operation type filter controls where the corresponding operation type filter mask bit is 0:

  - If all the operation type filter mask bits are 1, then no operations are discarded by this part of the filter.

  - Otherwise, for the operation type bits for which corresponding mask bit is 0:

    - If all these bits are 0, then no operations are discarded by this part of the filter.

    - Otherwise, operations that match any of these bits are selected, and other operations are discarded.

- The sampled operation is discarded if the following is true:

      (flags AND mask) != (ctrl AND mask)

  That is, the SPU applies a Boolean-AND filter based on the remaining operation type filter controls where the corresponding operation type filter mask bit is 1:

  - If all the operation type filter mask bits are 0, no operations are discarded by this part of the filter.

  - Otherwise, only operations that exactly match all of these bits are selected, and other operations are discarded.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LVCZH</sub>  
<div id="lvczh">

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_spe_eft">FEAT_SPE_EFT</a> is not implemented, if <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-12-PMSFCR-EL1--Sampling-Filter-Control-Register?lang=en#reg_aarch64_pmsfcr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-7-Statistical-Profiling-Extension-registers/-D24-7-12-PMSFCR-EL1--Sampling-Filter-Control-Register?lang=en#reg_aarch64_pmsfcr_el1">PMSFCR_EL1</a>.FT is 1 and the following expression is true, then the sampled operation is discarded:

    IsZero(flags AND ctrl)

That is, only operations that match any of the types selected in the operations type filter controls are selected, and other operation types are discarded.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XNXRN</sub>  
<div id="xnxrn">

When micro-op sampling is implemented, filtering is based on the micro-op type. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-2-Defining-the-sample-population?lang=en#caccihcd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-2-Defining-the-sample-population?lang=en#caccihcd">Defining the sample population</a>.

</div>

</div>
