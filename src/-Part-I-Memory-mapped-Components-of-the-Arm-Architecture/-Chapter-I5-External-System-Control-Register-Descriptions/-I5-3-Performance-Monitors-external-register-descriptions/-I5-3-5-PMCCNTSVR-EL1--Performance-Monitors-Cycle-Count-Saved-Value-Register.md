##### ​I5.3.5
PMCCNTSVR_EL1, Performance Monitors Cycle Count Saved Value
Register

##### I5.3.5 PMCCNTSVR_EL1, Performance Monitors Cycle Count Saved Value Register

The PMCCNTSVR_EL1 characteristics are:

Purpose  
Captures the PMU Cycle counter, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-4-PMCCNTR-EL0--Performance-Monitors-Cycle-Counter?lang=en#reg_pmu_pmccntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-4-PMCCNTR-EL0--Performance-Monitors-Cycle-Counter?lang=en#reg_pmu_pmccntr_el0">PMCCNTR_EL0</a>.

<!-- -->

Configuration  
External register PMCCNTSVR_EL1 bits \[63:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-3-PMCCNTSVR-EL1--Performance-Monitors-Cycle-Count-Saved-Value-Register?lang=en#reg_aarch64_pmccntsvr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-3-PMCCNTSVR-EL1--Performance-Monitors-Cycle-Count-Saved-Value-Register?lang=en#reg_aarch64_pmccntsvr_el1">PMCCNTSVR_EL1[63:0]</a>.

This register is present only when FEAT_PMUv3_SS is implemented and FEAT_PMUv3_EXT is implemented. Otherwise, direct accesses to PMCCNTSVR_EL1 are <span class="small">RES0</span>.

<!-- -->

Attributes  
PMCCNTSVR_EL1 is a 64-bit register.

###### Field descriptions

<div id="pmu_pmccntsvr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad64?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad64" />

</div>

<span id="field_pmu_pmccntsvr_el1_fieldset_0_ccnt">CCNT, bits \[63:0\]</span>  
Sampled Cycle Count. The value of <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-4-PMCCNTR-EL0--Performance-Monitors-Cycle-Counter?lang=en#reg_pmu_pmccntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-4-PMCCNTR-EL0--Performance-Monitors-Cycle-Counter?lang=en#reg_pmu_pmccntr_el0">PMCCNTR_EL0</a> at the last successful Capture event.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing PMCCNTSVR_EL1

Accesses to this register use the following encodings:

Accessible at offset `0x6F8` from the PMU block

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMSSAccess(addrdesc), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
