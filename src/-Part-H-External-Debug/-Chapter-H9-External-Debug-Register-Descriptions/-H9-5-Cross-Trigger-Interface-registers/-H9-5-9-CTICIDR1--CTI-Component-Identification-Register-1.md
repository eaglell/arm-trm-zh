##### ​H9.5.9
CTICIDR1, CTI Component Identification Register 1

##### H9.5.9 CTICIDR1, CTI Component Identification Register 1

The CTICIDR1 characteristics are:

Purpose  
Provides information to identify a CTI component.

For more information, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-5-About-the-Component-Identification-scheme?lang=en#babbfiid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-5-About-the-Component-Identification-scheme?lang=en#babbfiid">‘About the Component Identification scheme’</a>.

<!-- -->

Configuration  
CTICIDR1 is in the Debug power domain.

<!-- -->

Attributes  
CTICIDR1 is a 32-bit register.

###### Field descriptions

<div id="ext_cticidr1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a9a2?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a9a2" />

</div>

<span id="field_ext_cticidr1_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_cticidr1_fieldset_0_class">CLASS, bits \[7:4\]</span>  
<span id="field_ext_cticidr1_fieldset_0_class_class">When FEAT_CTI_PIDR is implemented:</span>  
Component class.

| **CLASS** | **Meaning**          |
|-----------|----------------------|
| `'1001'`  | CoreSight component. |

Other values are defined by the CoreSight Architecture.

This field reads as `0x9`.

Access to this field is RO.

<span id="field_ext_cticidr1_fieldset_0_class_reserved">Otherwise:</span>  
Reserved, RAZ.

<!-- -->

<span id="fieldset_ext_cticidr1_fieldset_0_prmbl_1">PRMBL_1, bits \[3:0\]</span>  
<span id="field_ext_cticidr1_fieldset_0_prmbl_1_prmbl_1">When FEAT_CTI_PIDR is implemented:</span>  
Preamble.

Reads as `'0000'`.

Access to this field is RO.

<span id="field_ext_cticidr1_fieldset_0_prmbl_1_reserved">Otherwise:</span>  
Reserved, RAZ.

###### Accessing CTICIDR1

CTICIDR1 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| CTI           | `0xFF4`    | CTICIDR1     |

Accesses to this register are RO.
