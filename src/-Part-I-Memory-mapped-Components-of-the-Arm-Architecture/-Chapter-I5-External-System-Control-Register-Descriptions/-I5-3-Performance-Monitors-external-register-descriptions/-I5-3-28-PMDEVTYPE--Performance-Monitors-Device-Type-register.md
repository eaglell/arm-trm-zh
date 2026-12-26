##### ​I5.3.28
PMDEVTYPE, Performance Monitors Device Type register

##### I5.3.28 PMDEVTYPE, Performance Monitors Device Type register

The PMDEVTYPE characteristics are:

Purpose  
Indicates to a debugger that this component is part of a PE’s performance monitor interface.

<!-- -->

Configuration  
This register is present only when FEAT_PMUv3_EXT is implemented and FEAT_PMU_PIDR is implemented. Otherwise, direct accesses to PMDEVTYPE are <span class="small">RES0</span>.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd">FEAT_DoPD</a> is implemented, this register is in the Core power domain. If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd">FEAT_DoPD</a> is not implemented, this register is in the Debug power domain.

<!-- -->

Attributes  
PMDEVTYPE is a 32-bit register.

###### Field descriptions

<div id="pmu_pmdevtype_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a547?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a547" />

</div>

<span id="field_pmu_pmdevtype_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_pmu_pmdevtype_fieldset_0_sub">SUB, bits \[7:4\]</span>  
Subtype. Indicates this is a component within a PE.

Reads as `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_pmu_pmdevtype_fieldset_0_major">MAJOR, bits \[3:0\]</span>  
Major type.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **MAJOR** | **Meaning**                    |
|-----------|--------------------------------|
| `'0000'`  | Unspecified.                   |
| `'0110'`  | Performance monitor component. |

FEAT_PMUv3 implements the functionality described by the value `'0110'`.

Access to this field is RO.

###### Accessing PMDEVTYPE

Accesses to this register use the following encodings:

Accessible at offset `0xFCC` from the PMU block

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
