##### ​I5.3.31
PMEVFILT2R<n>, Performance Monitors Event Filter Registers,
n = 0 - 63

##### I5.3.31 PMEVFILT2R\<n\>, Performance Monitors Event Filter Registers, n = 0 - 63

The PMEVFILT2R\<n\> characteristics are:

Purpose  
Provides additional <span class="small">IMPLEMENTATION DEFINED</span> configuration controls for PMU counters.

Each PMEVFILT2R\<n\> register can provide additional configuration controls for a PMU counter, where:

- For values of n less than 31, if event counter n is implemented, then the controls are for PMU event counter \<n\>.
- For n equal to 31, the controls are for the cycle counter, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-4-PMCCNTR-EL0--Performance-Monitors-Cycle-Counter?lang=en#reg_pmu_pmccntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-4-PMCCNTR-EL0--Performance-Monitors-Cycle-Counter?lang=en#reg_pmu_pmccntr_el0">PMCCNTR_EL0</a>;
- For n equal to 32, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_pmuv3_icntr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_pmuv3_icntr">FEAT_PMUv3_ICNTR</a> is implemented, the controls are for the instruction counter, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-34-PMICNTR-EL0--Performance-Monitors-Instruction-Counter-Register?lang=en#reg_pmu_pmicntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-34-PMICNTR-EL0--Performance-Monitors-Instruction-Counter-Register?lang=en#reg_pmu_pmicntr_el0">PMICNTR_EL0</a>;
- For all other values of n, PMEVFILT2R\<n\> is not implemented.

Although this mapping is recommended, it is not required and the function of each register is <span class="small">IMPLEMENTATION DEFINED</span>.

<!-- -->

Configuration  
This register is present only when FEAT_PMUv3_EXT is implemented, FEAT_PMUv3 is implemented, and an implementation implements PMEVFILT2R\<n\>. Otherwise, direct accesses to PMEVFILT2R\<n\> are <span class="small">RES0</span>.

PMEVFILT2R\<n\> is in the Core power domain.

If PMEVFILT2R\<n\> is not implemented:

- When `IsCorePowered()` && !`DoubleLockStatus()` && !`OSLockStatus()` && `AllowExternalPMUAccess()`, accesses are <span class="small">RES0</span>.
- Otherwise, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether accesses to this register are <span class="small">RES0</span> or generate an error response.

<!-- -->

Attributes  
PMEVFILT2R\<n\> is a:

- 64-bit register when FEAT_PMUv3_EXT64 is implemented.
- 32-bit register otherwise.

###### Field descriptions

<span id="fieldset_pmu_pmevfilt2r_fieldset_0">When FEAT_PMUv3_EXT64 is implemented:</span>  
<div id="pmu_pmevfilt2r_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b1fd?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b1fd" />

</div>

<span id="field_pmu_pmevfilt2r_fieldset_0_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[63:0\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

<!-- -->

<span id="fieldset_pmu_pmevfilt2r_fieldset_1">Otherwise:</span>  
<div id="pmu_pmevfilt2r_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b85?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b85" />

</div>

<span id="field_pmu_pmevfilt2r_fieldset_1_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[31:0\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

###### Accessing PMEVFILT2R\<n\>

Accesses to this register use the following encodings:

**When FEAT_PMUv3_EXT32 is implemented**

\[31:0\] Accessible at offset `0x800 + (4 * n)` from the PMU block, where n = 0-63

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == `'0'`) and OSLockStatus(), accesses to this register generate an error response.
- When FEAT_PMUv3_EXTPMN is implemented, IsRange3Counter(n), and !IsMostSecureAccess(addrdesc), accesses to this register are RAZ/WI.
- When SoftwareLockStatus(addrdesc), accesses to this register are RO.
- Otherwise, accesses to this register are RW.

**When FEAT_PMUv3_EXT64 is implemented**

\[63:0\] Accessible at offset `0x800 + (8 * n)` from the PMU block, where n = 0-63

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == `'0'`) and OSLockStatus(), accesses to this register generate an error response.
- When FEAT_PMUv3_EXTPMN is implemented, IsRange3Counter(n), and !IsMostSecureAccess(addrdesc), accesses to this register are RAZ/WI.
- Otherwise, accesses to this register are RW.
