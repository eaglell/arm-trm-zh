##### ​I5.3.47
PMPCSCTL, PC Sample-based Profiling Control Register

##### I5.3.47 PMPCSCTL, PC Sample-based Profiling Control Register

The PMPCSCTL characteristics are:

Purpose  
Controls the PC Sample-based Profiling feature.

<!-- -->

Configuration  
This register is present only when FEAT_PCSRv8p9 is implemented and FEAT_PMUv3_EXT is implemented. Otherwise, direct accesses to PMPCSCTL are <span class="small">RES0</span>.

PMPCSCTL is in the Core power domain.

<!-- -->

Attributes  
PMPCSCTL is a 64-bit register.

###### Field descriptions

<div id="pmu_pmpcsctl_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89be1?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89be1" />

</div>

<span id="field_pmu_pmpcsctl_fieldset_0_reserved">Bits \[63:5\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_pmu_pmpcsctl_fieldset_0_ss">SS, bit \[4\]</span>  
<span id="field_pmu_pmpcsctl_fieldset_0_ss_ss">When FEAT_PMUv3_SS is implemented:</span>  
Sample on Snapshot.

Controls whether the following registers are sampled on a PMU snapshot Capture event:

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3_ext32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3_ext32">FEAT_PMUv3_EXT32</a> is implemented: <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-13-PMCID1SR--CONTEXTIDR-EL1-Sample-Register?lang=en#reg_pmu_pmcid1sr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-13-PMCID1SR--CONTEXTIDR-EL1-Sample-Register?lang=en#reg_pmu_pmcid1sr">PMCID1SR</a>, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-14-PMCID2SR--CONTEXTIDR-EL2-Sample-Register?lang=en#reg_pmu_pmcid2sr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-14-PMCID2SR--CONTEXTIDR-EL2-Sample-Register?lang=en#reg_pmu_pmcid2sr">PMCID2SR</a>, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-48-PMPCSR--Program-Counter-Sample-Register?lang=en#reg_pmu_pmpcsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-48-PMPCSR--Program-Counter-Sample-Register?lang=en#reg_pmu_pmpcsr">PMPCSR</a>, and <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-60-PMVIDSR--VMID-Sample-Register?lang=en#reg_pmu_pmvidsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-60-PMVIDSR--VMID-Sample-Register?lang=en#reg_pmu_pmvidsr">PMVIDSR</a>.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3_ext64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3_ext64">FEAT_PMUv3_EXT64</a> is implemented: <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-3-PMCCIDSR--CONTEXTIDR-ELx-Sample-Register?lang=en#reg_pmu_pmccidsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-3-PMCCIDSR--CONTEXTIDR-ELx-Sample-Register?lang=en#reg_pmu_pmccidsr">PMCCIDSR</a>, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-48-PMPCSR--Program-Counter-Sample-Register?lang=en#reg_pmu_pmpcsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-48-PMPCSR--Program-Counter-Sample-Register?lang=en#reg_pmu_pmpcsr">PMPCSR</a>, and <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-59-PMVCIDSR--CONTEXTIDR-EL1-and-VMID-Sample-Register?lang=en#reg_pmu_pmvcidsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-59-PMVCIDSR--CONTEXTIDR-EL1-and-VMID-Sample-Register?lang=en#reg_pmu_pmvcidsr">PMVCIDSR</a>.

| **SS** | **Meaning**         |
|--------|---------------------|
| `'0'`  | Sample on Read.     |
| `'1'`  | Sample on Snapshot. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<span id="field_pmu_pmpcsctl_fieldset_0_ss_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_PMU_PMPCSCTL_fieldset_0_Reserved">Bits \[3:2\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_pmu_pmpcsctl_fieldset_0_imp">IMP, bit \[1\]</span>  
Profiling enable implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **IMP** | **Meaning**                                   |
|---------|-----------------------------------------------|
| `'0'`   | PMPCSCTL.EN reads-as-zero and ignores writes. |
| `'1'`   | PMPCSCTL.EN is a read-write control bit.      |

Access to this field is RO.

<!-- -->

<span id="fieldset_pmu_pmpcsctl_fieldset_0_en">EN, bit \[0\]</span>  
<span id="field_pmu_pmpcsctl_fieldset_0_en_en">When PMU.PMPCSCTL.IMP == `'1'`:</span>  
PC Sample-based Profiling Enable.

| **EN** | **Meaning**                             |
|--------|-----------------------------------------|
| `'0'`  | PC Sample-based Profiling is suspended. |
| `'1'`  | PC Sample-based Profiling is active.    |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<span id="field_pmu_pmpcsctl_fieldset_0_en_reserved">Otherwise:</span>  
Reserved, RAZ/WI.

###### Accessing PMPCSCTL

Accesses to this register use the following encodings:

Accessible at offset `0xE50` from the PMU block

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == `'0'`) and OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.
