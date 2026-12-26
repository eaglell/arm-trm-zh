##### ​I5.3.4
PMCCNTR_EL0, Performance Monitors Cycle Counter

##### I5.3.4 PMCCNTR_EL0, Performance Monitors Cycle Counter

The PMCCNTR_EL0 characteristics are:

Purpose  
Holds the value of the processor Cycle Counter, CCNT, that counts processor clock cycles. For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-4-Cycle-event-counting/-D14-4-2-Time-as-measured-by-the-Performance-Monitors-cycle-counter?lang=en#cachdejh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-4-Cycle-event-counting/-D14-4-2-Time-as-measured-by-the-Performance-Monitors-cycle-counter?lang=en#cachdejh">‘Time as measured by the Performance Monitors cycle counter’</a>.

<a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-2-PMCCFILTR-EL0--Performance-Monitors-Cycle-Counter-Filter-Register?lang=en#reg_pmu_pmccfiltr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-2-PMCCFILTR-EL0--Performance-Monitors-Cycle-Counter-Filter-Register?lang=en#reg_pmu_pmccfiltr_el0">PMCCFILTR_EL0</a> determines the modes and states in which the PMCCNTR_EL0 can increment.

<!-- -->

Configuration  
External register PMCCNTR_EL0 bits \[63:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-2-PMCCNTR-EL0--Performance-Monitors-Cycle-Count-Register?lang=en#reg_aarch64_pmccntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-2-PMCCNTR-EL0--Performance-Monitors-Cycle-Count-Register?lang=en#reg_aarch64_pmccntr_el0">PMCCNTR_EL0[63:0]</a>.

External register PMCCNTR_EL0 bits \[63:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-4-Performance-Monitors-registers/-G8-4-2-PMCCNTR--Performance-Monitors-Cycle-Count-Register?lang=en#reg_aarch32_pmccntr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-4-Performance-Monitors-registers/-G8-4-2-PMCCNTR--Performance-Monitors-Cycle-Count-Register?lang=en#reg_aarch32_pmccntr">PMCCNTR[63:0]</a>.

This register is present only when FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented. Otherwise, direct accesses to PMCCNTR_EL0 are <span class="small">RES0</span>.

PMCCNTR_EL0 is in the Core power domain.

<!-- -->

Attributes  
PMCCNTR_EL0 is a 64-bit register.

###### Field descriptions

<div id="pmu_pmccntr_el0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab8f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab8f" />

</div>

<span id="field_pmu_pmccntr_el0_fieldset_0_ccnt">CCNT, bits \[63:0\]</span>  
Cycle count. Depending on the values of <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-22-PMCR-EL0--Performance-Monitors-Control-Register?lang=en#reg_pmu_pmcr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-22-PMCR-EL0--Performance-Monitors-Control-Register?lang=en#reg_pmu_pmcr_el0">PMCR_EL0</a>.{LC,D}, the cycle count increments in one of the following ways:

- Every processor clock cycle.
- Every 64th processor clock cycle.

Writing 1 to <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-22-PMCR-EL0--Performance-Monitors-Control-Register?lang=en#reg_pmu_pmcr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-22-PMCR-EL0--Performance-Monitors-Control-Register?lang=en#reg_pmu_pmcr_el0">PMCR_EL0</a>.C sets this field to 0.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing PMCCNTR_EL0

Accesses to this register use the following encodings:

**When FEAT_PMUv3_EXT64 is implemented**

\[63:0\] Accessible at offset `0x0F8` from the PMU block

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == `'0'`) and OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.

**When FEAT_PMUv3_EXT32 is implemented**

\[63:0\] Accessible at offset `0x0F8` from the PMU block

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == `'0'`) and OSLockStatus(), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are RO.
- Otherwise, accesses to this register are RW.
