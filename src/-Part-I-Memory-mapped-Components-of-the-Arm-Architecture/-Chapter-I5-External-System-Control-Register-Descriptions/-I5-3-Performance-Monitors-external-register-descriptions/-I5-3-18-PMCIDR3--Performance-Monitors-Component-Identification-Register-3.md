##### ​I5.3.18
PMCIDR3, Performance Monitors Component Identification Register
3

##### I5.3.18 PMCIDR3, Performance Monitors Component Identification Register 3

The PMCIDR3 characteristics are:

Purpose  
Provides information to identify a Performance Monitor component.

For more information, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-5-About-the-Component-Identification-scheme?lang=en#babbfiid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-5-About-the-Component-Identification-scheme?lang=en#babbfiid">‘About the Component Identification scheme’</a>.

<!-- -->

Configuration  
This register is present only when FEAT_PMUv3_EXT is implemented. Otherwise, direct accesses to PMCIDR3 are <span class="small">RES0</span>.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd">FEAT_DoPD</a> is implemented, this register is in the Core power domain. If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd">FEAT_DoPD</a> is not implemented, this register is in the Debug power domain.

<!-- -->

Attributes  
PMCIDR3 is a 32-bit register.

###### Field descriptions

<div id="pmu_pmcidr3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a570?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a570" />

</div>

<span id="field_pmu_pmcidr3_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_pmu_pmcidr3_fieldset_0_prmbl_3">PRMBL_3, bits \[7:0\]</span>  
<span id="field_pmu_pmcidr3_fieldset_0_prmbl_3_prmbl_3">When FEAT_PMU_PIDR is implemented:</span>  
Preamble.

Reads as `0xB1`.

Access to this field is RO.

<span id="field_pmu_pmcidr3_fieldset_0_prmbl_3_reserved">Otherwise:</span>  
Reserved, RAZ.

###### Accessing PMCIDR3

Accesses to this register use the following encodings:

Accessible at offset `0xFFC` from the PMU block

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
