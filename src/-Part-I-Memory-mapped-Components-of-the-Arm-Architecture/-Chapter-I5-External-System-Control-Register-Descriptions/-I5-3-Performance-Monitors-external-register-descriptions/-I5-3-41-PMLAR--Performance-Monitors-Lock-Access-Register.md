##### ​I5.3.41 PMLAR,
Performance Monitors Lock Access Register

##### I5.3.41 PMLAR, Performance Monitors Lock Access Register

The PMLAR characteristics are:

Purpose  
Allows or disallows access to the Performance Monitors registers through a memory-mapped interface.

The optional Software Lock provides a lock to prevent memory-mapped writes to the Performance Monitors registers. Use of this lock mechanism reduces the risk of accidental damage to the contents of the Performance Monitors registers. It does not, and cannot, prevent all accidental or malicious damage.

<!-- -->

Configuration  
This register is present only when FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented. Otherwise, direct accesses to PMLAR are <span class="small">RES0</span>.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd">FEAT_DoPD</a> is implemented, Software Lock is not implemented by the architecturally-defined debug components of the PE in the Core power domain.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd">FEAT_DoPD</a> is not implemented, this register is in the Debug power domain.

Software uses PMLAR to set or clear the lock, and <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-42-PMLSR--Performance-Monitors-Lock-Status-Register?lang=en#reg_pmu_pmlsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-42-PMLSR--Performance-Monitors-Lock-Status-Register?lang=en#reg_pmu_pmlsr">PMLSR</a> to check the current status of the lock.

<!-- -->

Attributes  
PMLAR is a 32-bit register.

###### Field descriptions

<span id="fieldset_pmu_pmlar_fieldset_0">When PMU Software Lock is implemented:</span>  
<div id="pmu_pmlar_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae4b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae4b" />

</div>

<span id="field_pmu_pmlar_fieldset_0_key">KEY, bits \[31:0\]</span>  
Lock Access control. Writing the key value `0xC5ACCE55` to this field unlocks the lock, enabling write accesses to this component’s registers through a memory-mapped interface.

Writing any other value to this register locks the lock, disabling write accesses to this component’s registers through a memory mapped interface.

<!-- -->

<span id="fieldset_pmu_pmlar_fieldset_1">Otherwise:</span>  
<div id="pmu_pmlar_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a35e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a35e" />

</div>

Otherwise

<span id="field_pmu_pmlar_fieldset_1_reserved">Bits \[31:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing PMLAR

Accesses to this register use the following encodings:

Accessible at offset `0xFB0` from the PMU block

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are WO.
