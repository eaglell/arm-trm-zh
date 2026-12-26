##### ​H9.2.12
EDCIDR0, External Debug Component Identification Register
0

##### H9.2.12 EDCIDR0, External Debug Component Identification Register 0

The EDCIDR0 characteristics are:

Purpose  
Provides information to identify an external debug component.

For more information, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-5-About-the-Component-Identification-scheme?lang=en#babbfiid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-5-About-the-Component-Identification-scheme?lang=en#babbfiid">‘About the Component Identification scheme’</a>.

<!-- -->

Configuration  
When FEAT_DoPD is implemented, EDCIDR0 is in the Core power domain. Otherwise, EDCIDR0 is in the Debug power domain.

<!-- -->

Attributes  
EDCIDR0 is a 32-bit register.

###### Field descriptions

<div id="ext_edcidr0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad0c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad0c" />

</div>

<span id="field_ext_edcidr0_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edcidr0_fieldset_0_prmbl_0">PRMBL_0, bits \[7:0\]</span>  
<span id="field_ext_edcidr0_fieldset_0_prmbl_0_prmbl_0">When FEAT_ED_PIDR is implemented:</span>  
Preamble.

Reads as `0x0D`.

Access to this field is RO.

<span id="field_ext_edcidr0_fieldset_0_prmbl_0_reserved">Otherwise:</span>  
Reserved, RAZ.

###### Accessing EDCIDR0

EDCIDR0 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| Debug         | `0xFF0`    | EDCIDR0      |

Accessible as follows:

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
