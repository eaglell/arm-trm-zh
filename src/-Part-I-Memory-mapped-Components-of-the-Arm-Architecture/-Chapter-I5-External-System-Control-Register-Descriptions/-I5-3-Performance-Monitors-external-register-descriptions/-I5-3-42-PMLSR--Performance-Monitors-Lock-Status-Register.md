##### ​I5.3.42 PMLSR,
Performance Monitors Lock Status Register

##### I5.3.42 PMLSR, Performance Monitors Lock Status Register

The PMLSR characteristics are:

Purpose  
Indicates the current status of the software lock for Performance Monitors registers.

The optional Software Lock provides a lock to prevent memory-mapped writes to the Performance Monitors registers. Use of this lock mechanism reduces the risk of accidental damage to the contents of the Performance Monitors registers. It does not, and cannot, prevent all accidental or malicious damage.

<!-- -->

Configuration  
This register is present only when FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented. Otherwise, direct accesses to PMLSR are <span class="small">RES0</span>.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd">FEAT_DoPD</a> is implemented, Software Lock is not implemented by the architecturally-defined debug components of the PE in the Core power domain.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd">FEAT_DoPD</a> is not implemented, this register is in the Debug power domain.

Software uses <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-41-PMLAR--Performance-Monitors-Lock-Access-Register?lang=en#reg_pmu_pmlar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-41-PMLAR--Performance-Monitors-Lock-Access-Register?lang=en#reg_pmu_pmlar">PMLAR</a> to set or clear the lock, and PMLSR to check the current status of the lock.

<!-- -->

Attributes  
PMLSR is a 32-bit register.

###### Field descriptions

<div id="pmu_pmlsr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a6cf?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a6cf" />

</div>

<span id="field_pmu_pmlsr_fieldset_0_reserved">Bits \[31:3\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_pmu_pmlsr_fieldset_0_ntt">nTT, bit \[2\]</span>  
Not thirty-two bit access required.

Reads as `'0'`.

Access to this field is RO.

<!-- -->

<span id="fieldset_pmu_pmlsr_fieldset_0_slk">SLK, bit \[1\]</span>  
<span id="field_pmu_pmlsr_fieldset_0_slk_slk">When PMU Software Lock is implemented and FEAT_DoPD is not implemented:</span>  
Software Lock status for this component. For an access to LSR that is not a memory-mapped access, or when Software Lock is not implemented, this field is <span class="small">RES0</span>.

For memory-mapped accesses when Software Lock is implemented, possible values of this field are:

| **SLK** | **Meaning**                                                                                 |
|---------|---------------------------------------------------------------------------------------------|
| `'0'`   | Lock clear. Writes are permitted to this component’s registers.                             |
| `'1'`   | Lock set. Writes to this component’s registers are ignored, and reads have no side effects. |

The reset behavior of this field is:

- On an External debug reset, this field resets to `'1'`.

<span id="field_pmu_pmlsr_fieldset_0_slk_reserved">Otherwise:</span>  
Reserved, RAZ.

<!-- -->

<span id="field_pmu_pmlsr_fieldset_0_sli">SLI, bit \[0\]</span>  
Software Lock implemented. For an access to LSR that is not a memory-mapped access, this field is RAZ.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SLI** | **Meaning**                                                |
|---------|------------------------------------------------------------|
| `'0'`   | Software Lock not implemented or not memory-mapped access. |
| `'1'`   | Software Lock implemented and memory-mapped access.        |

Access to this field is RO.

###### Accessing PMLSR

Accesses to this register use the following encodings:

Accessible at offset `0xFB4` from the PMU block

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
