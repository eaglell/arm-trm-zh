##### ​I5.3.26
PMDEVARCH, Performance Monitors Device Architecture
register

##### I5.3.26 PMDEVARCH, Performance Monitors Device Architecture register

The PMDEVARCH characteristics are:

Purpose  
Identifies the programmers’ model architecture of the Performance Monitor component.

<!-- -->

Configuration  
This register is present only when FEAT_PMUv3_EXT is implemented. Otherwise, direct accesses to PMDEVARCH are <span class="small">RES0</span>.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd">FEAT_DoPD</a> is implemented, this register is in the Core power domain. If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd">FEAT_DoPD</a> is not implemented, this register is in the Debug power domain.

<!-- -->

Attributes  
PMDEVARCH is a 32-bit register.

###### Field descriptions

<div id="pmu_pmdevarch_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a833?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a833" />

</div>

<span id="field_pmu_pmdevarch_fieldset_0_architect">ARCHITECT, bits \[31:21\]</span>  
Defines the architect of the component. For Performance Monitors, this is Arm Limited.

Bits \[31:28\] are the JEP106 continuation code, `'0100'`.

Bits \[27:21\] are the JEP106 identification code, `'0111011'`.

Reads as `'01000111011'`.

Access to this field is RO.

<!-- -->

<span id="field_pmu_pmdevarch_fieldset_0_present">PRESENT, bit \[20\]</span>  
DEVARCH presence. Indicates that the PMDEVARCH register provides architecture information.

Reads as `'1'`.

Access to this field is RO.

<!-- -->

<span id="field_pmu_pmdevarch_fieldset_0_revision">REVISION, bits \[19:16\]</span>  
Defines the architecture revision. For architectures defined by Arm this is the minor revision.

For Performance Monitors, the revision defined by Armv8 is `0x0`.

All other values are reserved.

Reads as `'0000'`.

Access to this field is RO.

<!-- -->

<span id="fieldset_pmu_pmdevarch_fieldset_0_archver">ARCHVER, bits \[15:12\]</span>  
<span id="field_pmu_pmdevarch_fieldset_0_archver_archver">When UInt(PMU.PMDEVARCH.ARCHPART) == `0xA16` or UInt(PMU.PMDEVARCH.ARCHPART) == `0xA26`:</span>  
Architecture Version. Defines the architecture version of the component.

| **ARCHVER** | **Meaning**                                      |
|-------------|--------------------------------------------------|
| `'0010'`    | Performance Monitors Extension version 3, PMUv3. |

All other values are reserved.

PMDEVARCH.ARCHVER and PMDEVARCH.ARCHPART are also defined as a single field, PMDEVARCH.ARCHID, so that PMDEVARCH.ARCHVER is PMDEVARCH.ARCHID\[15:12\].

Access to this field is RO.

<span id="field_PMU_PMDEVARCH_fieldset_0_ARCHVER_ARCHVER">Otherwise:</span>  
Architecture Version. Defines the architecture version of the component.

| **ARCHVER** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|-------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`    | PC Sample-based Profiling version 2, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_pcsrv8p2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_pcsrv8p2">FEAT_PCSRv8p2</a>. |

All other values are reserved.

PMDEVARCH.ARCHVER and PMDEVARCH.ARCHPART are also defined as a single field, PMDEVARCH.ARCHID, so that PMDEVARCH.ARCHVER is PMDEVARCH.ARCHID\[15:12\].

<!-- -->

<span id="field_pmu_pmdevarch_fieldset_0_archpart">ARCHPART, bits \[11:0\]</span>  
Architecture Part. Defines the architecture of the component.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **ARCHPART** | **Meaning**                                                                         |
|--------------|-------------------------------------------------------------------------------------|
| `0xA10`      | PC Sample-based Profiling, including the 32-bit programmers’ model extension.       |
| `0xA16`      | Armv8-A PE performance monitors, including the 32-bit programmers’ model extension. |
| `0xA20`      | PC Sample-based Profiling, including the 64-bit programmers’ model extension.       |
| `0xA26`      | Armv8-A PE performance monitors, including the 64-bit programmers’ model extension. |

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3_ext32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3_ext32">FEAT_PMUv3_EXT32</a> implements the functionality described by the values `0xA10` and `0xA16`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3_ext64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_pmuv3_ext64">FEAT_PMUv3_EXT64</a> implements the functionality described by the values `0xA20` and `0xA26`.

The values `0xA10` and `0xA20` indicate that FEAT_PCSRv8p2 is implemented but the Performance Monitors Extension is not implemented.

PMDEVARCH.ARCHVER and PMDEVARCH.ARCHPART are also defined as a single field, PMDEVARCH.ARCHID, so that PMDEVARCH.ARCHPART is PMDEVARCH.ARCHID\[11:0\].

Access to this field is RO.

###### Accessing PMDEVARCH

Accesses to this register use the following encodings:

Accessible at offset `0xFBC` from the PMU block

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
