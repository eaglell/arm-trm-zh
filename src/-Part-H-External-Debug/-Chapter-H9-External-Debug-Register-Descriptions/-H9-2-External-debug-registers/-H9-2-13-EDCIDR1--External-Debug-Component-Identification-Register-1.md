##### ​H9.2.13
EDCIDR1, External Debug Component Identification Register
1

##### H9.2.13 EDCIDR1, External Debug Component Identification Register 1

The EDCIDR1 characteristics are:

Purpose  
Provides information to identify an external debug component.

For more information, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-5-About-the-Component-Identification-scheme?lang=en#babbfiid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-5-About-the-Component-Identification-scheme?lang=en#babbfiid">‘About the Component Identification scheme’</a>.

<!-- -->

Configuration  
When FEAT_DoPD is implemented, EDCIDR1 is in the Core power domain. Otherwise, EDCIDR1 is in the Debug power domain.

<!-- -->

Attributes  
EDCIDR1 is a 32-bit register.

###### Field descriptions

<div id="ext_edcidr1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a11e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a11e" />

</div>

<span id="field_ext_edcidr1_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edcidr1_fieldset_0_class">CLASS, bits \[7:4\]</span>  
<span id="field_ext_edcidr1_fieldset_0_class_class">When FEAT_ED_PIDR is implemented:</span>  
Component class.

| **CLASS** | **Meaning**          |
|-----------|----------------------|
| `'1001'`  | CoreSight component. |

Other values are defined by the CoreSight Architecture.

This field reads as `0x9`.

Access to this field is RO.

<span id="field_ext_edcidr1_fieldset_0_class_reserved">Otherwise:</span>  
Reserved, RAZ.

<!-- -->

<span id="fieldset_ext_edcidr1_fieldset_0_prmbl_1">PRMBL_1, bits \[3:0\]</span>  
<span id="field_ext_edcidr1_fieldset_0_prmbl_1_prmbl_1">When FEAT_ED_PIDR is implemented:</span>  
Preamble.

Reads as `'0000'`.

Access to this field is RO.

<span id="field_ext_edcidr1_fieldset_0_prmbl_1_reserved">Otherwise:</span>  
Reserved, RAZ.

###### Accessing EDCIDR1

EDCIDR1 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| Debug         | `0xFF4`    | EDCIDR1      |

Accessible as follows:

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
