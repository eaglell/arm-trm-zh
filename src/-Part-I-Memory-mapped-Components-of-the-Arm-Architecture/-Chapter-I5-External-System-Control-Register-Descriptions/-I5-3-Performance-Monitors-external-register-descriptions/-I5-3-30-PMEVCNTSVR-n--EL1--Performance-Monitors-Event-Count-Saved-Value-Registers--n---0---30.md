##### ​I5.3.30
PMEVCNTSVR<n>_EL1, Performance Monitors Event Count Saved
Value Registers, n = 0 - 30

##### I5.3.30 PMEVCNTSVR\<n\>\_EL1, Performance Monitors Event Count Saved Value Registers, n = 0 - 30

The PMEVCNTSVR\<n\>\_EL1 characteristics are:

Purpose  
Captures the PMU Event counter \<n\>, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-29-PMEVCNTR-n--EL0--Performance-Monitors-Event-Count-Registers--n---0---30?lang=en#reg_pmu_pmevcntrn_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-29-PMEVCNTR-n--EL0--Performance-Monitors-Event-Count-Registers--n---0---30?lang=en#reg_pmu_pmevcntrn_el0">PMEVCNTR&lt;n&gt;_EL0</a>.

<!-- -->

Configuration  
External register PMEVCNTSVR\<n\>\_EL1 bits \[63:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-11-PMEVCNTSVR-n--EL1--Performance-Monitors-Event-Count-Saved-Value-Registers--n---0---30?lang=en#reg_aarch64_pmevcntsvrn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-11-PMEVCNTSVR-n--EL1--Performance-Monitors-Event-Count-Saved-Value-Registers--n---0---30?lang=en#reg_aarch64_pmevcntsvrn_el1">PMEVCNTSVR&lt;n&gt;_EL1[63:0]</a>.

This register is present only when FEAT_PMUv3_SS is implemented and FEAT_PMUv3_EXT is implemented. Otherwise, direct accesses to PMEVCNTSVR\<n\>\_EL1 are <span class="small">RES0</span>.

PMEVCNTSVR\<n\>\_EL1 is in the Core power domain.

If event counter n is not implemented:

- When `IsCorePowered()` && !`DoubleLockStatus()` && !`OSLockStatus()` && `AllowExternalPMUAccess(addrdesc)`, accesses are <span class="small">RES0</span>.
- Otherwise, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether accesses to this register are <span class="small">RES0</span> or generate an error response.

<!-- -->

Attributes  
PMEVCNTSVR\<n\>\_EL1 is a 64-bit register.

###### Field descriptions

<div id="pmu_pmevcntsvr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f1b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f1b" />

</div>

<span id="field_pmu_pmevcntsvr_el1_fieldset_0_evcnt">EVCNT, bits \[63:0\]</span>  
Sampled Event Count. The value of <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-29-PMEVCNTR-n--EL0--Performance-Monitors-Event-Count-Registers--n---0---30?lang=en#reg_pmu_pmevcntrn_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-29-PMEVCNTR-n--EL0--Performance-Monitors-Event-Count-Registers--n---0---30?lang=en#reg_pmu_pmevcntrn_el0">PMEVCNTR&lt;n&gt;_EL0</a> at the last successful Capture event.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing PMEVCNTSVR\<n\>\_EL1

Accesses to this register use the following encodings:

Accessible at offset `0x600 + (8 * n)` from the PMU block, where n = 0-30

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMSSAccess(addrdesc), accesses to this register generate an error response.
- When FEAT_PMUv3_EXTPMN is implemented, IsRange3Counter(n), and !IsMostSecureAccess(addrdesc), accesses to this register are RAZ/WI.
- Otherwise, accesses to this register are RO.
