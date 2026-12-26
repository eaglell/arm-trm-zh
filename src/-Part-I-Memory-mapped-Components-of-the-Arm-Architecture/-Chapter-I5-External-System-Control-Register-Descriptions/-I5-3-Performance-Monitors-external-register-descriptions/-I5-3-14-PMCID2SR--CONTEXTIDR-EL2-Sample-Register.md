##### ​I5.3.14
PMCID2SR, CONTEXTIDR_EL2 Sample Register

##### I5.3.14 PMCID2SR, CONTEXTIDR_EL2 Sample Register

The PMCID2SR characteristics are:

Purpose  
PC Sample-based Profiling Extension register that contains the sampled value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2">CONTEXTIDR_EL2</a>, captured on reading <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-48-PMPCSR--Program-Counter-Sample-Register?lang=en#reg_pmu_pmpcsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-48-PMPCSR--Program-Counter-Sample-Register?lang=en#reg_pmu_pmpcsr">PMPCSR</a>\[31:0\].

<!-- -->

Configuration  
This register is present only when FEAT_PMUv3_EXT32 is implemented and FEAT_PCSRv8p2 is implemented.

PMCID2SR is in the Core power domain.

<!-- -->

Attributes  
PMCID2SR is a 32-bit register.

###### Field descriptions

<div id="pmu_pmcid2sr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac97?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac97" />

</div>

<span id="field_pmu_pmcid2sr_fieldset_0_contextidr_el2">CONTEXTIDR_EL2, bits \[31:0\]</span>  
Context ID. The value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2">CONTEXTIDR_EL2</a> that is associated with the most recent <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-48-PMPCSR--Program-Counter-Sample-Register?lang=en#reg_pmu_pmpcsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-48-PMPCSR--Program-Counter-Sample-Register?lang=en#reg_pmu_pmpcsr">PMPCSR</a> sample. When the most recent <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-48-PMPCSR--Program-Counter-Sample-Register?lang=en#reg_pmu_pmpcsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-48-PMPCSR--Program-Counter-Sample-Register?lang=en#reg_pmu_pmpcsr">PMPCSR</a> sample is generated:

- If the PE is not executing at EL3, EL2 is using AArch64, and EL2 is enabled in the current Security state, then this field is set to the Context ID sampled from <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2">CONTEXTIDR_EL2</a>.
- Otherwise, this field is set to an <span class="small">UNKNOWN</span> value.

Because the value written to this field is an indirect read of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2">CONTEXTIDR_EL2</a>, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether this field is set to the original or new value if <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-48-PMPCSR--Program-Counter-Sample-Register?lang=en#reg_pmu_pmpcsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-48-PMPCSR--Program-Counter-Sample-Register?lang=en#reg_pmu_pmpcsr">PMPCSR</a> samples:

- An instruction that writes to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-34-CONTEXTIDR-EL2--Context-ID-Register--EL2-?lang=en#reg_aarch64_contextidr_el2">CONTEXTIDR_EL2</a>.
- The next Context synchronization event.
- Any instruction executed between these two instructions.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing PMCID2SR

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3_ext64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3_ext64">FEAT_PMUv3_EXT64</a> is implemented, then the same content is present in the same location, and can be accessed using PMCCIDSR\[63:32\].

<span class="small">IMPLEMENTATION DEFINED</span> extensions to external debug might make the value of this register <span class="small">UNKNOWN</span>, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H7-The-PC-Sample-based-Profiling-Extension/-H7-1-About-the-PC-Sample-based-Profiling-Extension/-H7-1-3-Permitted-behavior-that-might-make-the-PC-Sample-based-profiling-registers-UNKNOWN?lang=en#babcbgef" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H7-The-PC-Sample-based-Profiling-Extension/-H7-1-About-the-PC-Sample-based-Profiling-Extension/-H7-1-3-Permitted-behavior-that-might-make-the-PC-Sample-based-profiling-registers-UNKNOWN?lang=en#babcbgef">‘Permitted behavior that might make the PC Sample-based profiling registers <span class="small">UNKNOWN</span>’</a>.

Accesses to this register use the following encodings:

Accessible at offset `0x22C` from the PMU block

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == `'0'`) and OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
