##### ​I5.5.4
AMCIDR1, Activity Monitors Component Identification Register
1

##### I5.5.4 AMCIDR1, Activity Monitors Component Identification Register 1

The AMCIDR1 characteristics are:

Purpose  
Provides information to identify an activity monitors component.

For more information, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-5-About-the-Component-Identification-scheme?lang=en#babbfiid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-5-About-the-Component-Identification-scheme?lang=en#babbfiid">About the Component identification scheme</a>.

<!-- -->

Configuration  
It is <span class="small">IMPLEMENTATION DEFINED</span> whether AMCIDR1 is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented. Otherwise, direct accesses to AMCIDR1 are <span class="small">RES0</span>.

<!-- -->

Attributes  
AMCIDR1 is a 32-bit register.

###### Field descriptions

<div id="amu_amcidr1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa9c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa9c" />

</div>

<span id="field_amu_amcidr1_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_amu_amcidr1_fieldset_0_class">CLASS, bits \[7:4\]</span>  
<span id="field_amu_amcidr1_fieldset_0_class_class">When FEAT_AMU_PIDR is implemented:</span>  
Component class.

| **CLASS** | **Meaning**          |
|-----------|----------------------|
| `'1001'`  | CoreSight component. |

Other values are defined by the CoreSight Architecture.

This field reads as `0x9`.

Access to this field is RO.

<span id="field_amu_amcidr1_fieldset_0_class_reserved">Otherwise:</span>  
Reserved, RAZ.

<!-- -->

<span id="fieldset_amu_amcidr1_fieldset_0_prmbl_1">PRMBL_1, bits \[3:0\]</span>  
<span id="field_amu_amcidr1_fieldset_0_prmbl_1_prmbl_1">When FEAT_AMU_PIDR is implemented:</span>  
Preamble.

Reads as `'0000'`.

Access to this field is RO.

<span id="field_amu_amcidr1_fieldset_0_prmbl_1_reserved">Otherwise:</span>  
Reserved, RAZ.

###### Accessing AMCIDR1

Accesses to this register use the following encodings:

Accessible at offset `0xFF4` from the AMU block

- When ImpDefBool(“AMU CoreSight management registers ignore access controls”), accesses to this register are RO.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {`'001'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {`'010'`, `'000'`}, accesses to this register are RAZ/WI.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != `'011'`, accesses to this register are RAZ/WI.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == `'0'`, accesses to this register are RAZ/WI.
- Otherwise, accesses to this register are RO.
