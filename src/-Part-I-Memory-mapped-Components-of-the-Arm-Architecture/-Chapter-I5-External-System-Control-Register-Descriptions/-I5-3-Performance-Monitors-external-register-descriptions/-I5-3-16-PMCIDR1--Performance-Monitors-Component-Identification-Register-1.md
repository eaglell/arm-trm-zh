##### ​I5.3.16
PMCIDR1, Performance Monitors Component Identification Register
1

##### I5.3.16 PMCIDR1, Performance Monitors Component Identification Register 1

The PMCIDR1 characteristics are:

Purpose  
Provides information to identify a Performance Monitor component.

For more information, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-5-About-the-Component-Identification-scheme?lang=en#babbfiid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-5-About-the-Component-Identification-scheme?lang=en#babbfiid">‘About the Component Identification scheme’</a>.

<!-- -->

Configuration  
This register is present only when FEAT_PMUv3_EXT is implemented. Otherwise, direct accesses to PMCIDR1 are <span class="small">RES0</span>.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd">FEAT_DoPD</a> is implemented, this register is in the Core power domain. If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd">FEAT_DoPD</a> is not implemented, this register is in the Debug power domain.

<!-- -->

Attributes  
PMCIDR1 is a 32-bit register.

###### Field descriptions

<div id="pmu_pmcidr1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aed1?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aed1" />

</div>

<span id="field_pmu_pmcidr1_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_pmu_pmcidr1_fieldset_0_class">CLASS, bits \[7:4\]</span>  
<span id="field_pmu_pmcidr1_fieldset_0_class_class">When FEAT_PMU_PIDR is implemented:</span>  
Component class.

| **CLASS** | **Meaning**          |
|-----------|----------------------|
| `'1001'`  | CoreSight component. |

Other values are defined by the CoreSight Architecture.

This field reads as `0x9`.

Access to this field is RO.

<span id="field_pmu_pmcidr1_fieldset_0_class_reserved">Otherwise:</span>  
Reserved, RAZ.

<!-- -->

<span id="fieldset_pmu_pmcidr1_fieldset_0_prmbl_1">PRMBL_1, bits \[3:0\]</span>  
<span id="field_pmu_pmcidr1_fieldset_0_prmbl_1_prmbl_1">When FEAT_PMU_PIDR is implemented:</span>  
Preamble.

Reads as `'0000'`.

Access to this field is RO.

<span id="field_pmu_pmcidr1_fieldset_0_prmbl_1_reserved">Otherwise:</span>  
Reserved, RAZ.

###### Accessing PMCIDR1

Accesses to this register use the following encodings:

Accessible at offset `0xFF4` from the PMU block

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
