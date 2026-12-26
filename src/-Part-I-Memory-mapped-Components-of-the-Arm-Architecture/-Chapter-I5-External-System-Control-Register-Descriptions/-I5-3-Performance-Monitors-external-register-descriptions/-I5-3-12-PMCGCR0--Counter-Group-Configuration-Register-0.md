##### ​I5.3.12
PMCGCR0, Counter Group Configuration Register 0

##### I5.3.12 PMCGCR0, Counter Group Configuration Register 0

The PMCGCR0 characteristics are:

Purpose  
Encodes the number of counters accessible.

<!-- -->

Configuration  
This register is present only when FEAT_PMUv3_ICNTR is implemented, FEAT_PMUv3_EXT is implemented, and FEAT_PMUv3 is implemented. Otherwise, direct accesses to PMCGCR0 are <span class="small">RES0</span>.

PMCGCR0 is in the Core power domain.

<!-- -->

Attributes  
PMCGCR0 is a:

- 64-bit register when FEAT_PMUv3_EXT64 is implemented.
- 32-bit register otherwise.

###### Field descriptions

<span id="fieldset_pmu_pmcgcr0_fieldset_0">When FEAT_PMUv3_EXT64 is implemented:</span>  
<div id="pmu_pmcgcr0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a2b4?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a2b4" />

</div>

<span id="field_pmu_pmcgcr0_fieldset_0_reserved">Bits \[63:16\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_pmu_pmcgcr0_fieldset_0_cg1nc">CG1NC, bits \[15:8\]</span>  
Number of counters in group 1, which comprises the instruction counter <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-34-PMICNTR-EL0--Performance-Monitors-Instruction-Counter-Register?lang=en#reg_pmu_pmicntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-34-PMICNTR-EL0--Performance-Monitors-Instruction-Counter-Register?lang=en#reg_pmu_pmicntr_el0">PMICNTR_EL0</a>.

| **CG1NC** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `0x01`    | <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-34-PMICNTR-EL0--Performance-Monitors-Instruction-Counter-Register?lang=en#reg_pmu_pmicntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-34-PMICNTR-EL0--Performance-Monitors-Instruction-Counter-Register?lang=en#reg_pmu_pmicntr_el0">PMICNTR_EL0</a> implemented. |

Other values are reserved.

Access to this field is RO.

<span id="field_pmu_pmcgcr0_fieldset_0_cg0nc">CG0NC, bits \[7:0\]</span>  
Number of counters in group 0, which comprises the event counters <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-29-PMEVCNTR-n--EL0--Performance-Monitors-Event-Count-Registers--n---0---30?lang=en#reg_pmu_pmevcntrn_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-29-PMEVCNTR-n--EL0--Performance-Monitors-Event-Count-Registers--n---0---30?lang=en#reg_pmu_pmevcntrn_el0">PMEVCNTR&lt;n&gt;_EL0</a> and the cycle counter <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-4-PMCCNTR-EL0--Performance-Monitors-Cycle-Counter?lang=en#reg_pmu_pmccntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-4-PMCCNTR-EL0--Performance-Monitors-Cycle-Counter?lang=en#reg_pmu_pmccntr_el0">PMCCNTR_EL0</a>.

When FEAT_PMUv3_EXTPMN is implemented and the external access to this register is not a Most secure access, this field reads as the Effective value of <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-6-PMCCR--PMU-Configuration-Control-Register?lang=en#reg_pmu_pmccr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-6-PMCCR--PMU-Configuration-Control-Register?lang=en#reg_pmu_pmccr">PMCCR</a>.EPMN plus one.

Otherwise, this field reads as the number of event counters implemented plus one.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="fieldset_pmu_pmcgcr0_fieldset_1">Otherwise:</span>  
<div id="pmu_pmcgcr0_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa05?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa05" />

</div>

<span id="field_pmu_pmcgcr0_fieldset_1_reserved">Bits \[31:16\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_pmu_pmcgcr0_fieldset_1_cg1nc">CG1NC, bits \[15:8\]</span>  
Number of counters in group 1, which comprises the instruction counter <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-34-PMICNTR-EL0--Performance-Monitors-Instruction-Counter-Register?lang=en#reg_pmu_pmicntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-34-PMICNTR-EL0--Performance-Monitors-Instruction-Counter-Register?lang=en#reg_pmu_pmicntr_el0">PMICNTR_EL0</a>.

| **CG1NC** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `0x01`    | <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-34-PMICNTR-EL0--Performance-Monitors-Instruction-Counter-Register?lang=en#reg_pmu_pmicntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-34-PMICNTR-EL0--Performance-Monitors-Instruction-Counter-Register?lang=en#reg_pmu_pmicntr_el0">PMICNTR_EL0</a> implemented. |

Other values are reserved.

Access to this field is RO.

<span id="field_pmu_pmcgcr0_fieldset_1_cg0nc">CG0NC, bits \[7:0\]</span>  
Number of counters in group 0, which comprises the event counters <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-29-PMEVCNTR-n--EL0--Performance-Monitors-Event-Count-Registers--n---0---30?lang=en#reg_pmu_pmevcntrn_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-29-PMEVCNTR-n--EL0--Performance-Monitors-Event-Count-Registers--n---0---30?lang=en#reg_pmu_pmevcntrn_el0">PMEVCNTR&lt;n&gt;_EL0</a> and the cycle counter <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-4-PMCCNTR-EL0--Performance-Monitors-Cycle-Counter?lang=en#reg_pmu_pmccntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-4-PMCCNTR-EL0--Performance-Monitors-Cycle-Counter?lang=en#reg_pmu_pmccntr_el0">PMCCNTR_EL0</a>.

When FEAT_PMUv3_EXTPMN is implemented and the external access to this register is not a Most secure access, this field reads as the Effective value of <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-6-PMCCR--PMU-Configuration-Control-Register?lang=en#reg_pmu_pmccr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-6-PMCCR--PMU-Configuration-Control-Register?lang=en#reg_pmu_pmccr">PMCCR</a>.EPMN plus one.

Otherwise, this field reads as the number of event counters implemented plus one.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

###### Accessing PMCGCR0

Accesses to this register use the following encodings:

**When FEAT_PMUv3_EXT32 is implemented**

\[31:0\] Accessible at offset `0xCE0` from the PMU block

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == `'0'`) and OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.

**When FEAT_PMUv3_EXT64 is implemented**

\[63:0\] Accessible at offset `0xCE0` from the PMU block

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == `'0'`) and OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
