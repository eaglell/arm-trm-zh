##### ​H9.2.14
EDCIDR2, External Debug Component Identification Register
2

##### H9.2.14 EDCIDR2, External Debug Component Identification Register 2

The EDCIDR2 characteristics are:

Purpose  
Provides information to identify an external debug component.

For more information, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-5-About-the-Component-Identification-scheme?lang=en#babbfiid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-5-About-the-Component-Identification-scheme?lang=en#babbfiid">‘About the Component Identification scheme’</a>.

<!-- -->

Configuration  
When FEAT_DoPD is implemented, EDCIDR2 is in the Core power domain. Otherwise, EDCIDR2 is in the Debug power domain.

<!-- -->

Attributes  
EDCIDR2 is a 32-bit register.

###### Field descriptions

<div id="ext_edcidr2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a950?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a950" />

</div>

<span id="field_ext_edcidr2_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edcidr2_fieldset_0_prmbl_2">PRMBL_2, bits \[7:0\]</span>  
<span id="field_ext_edcidr2_fieldset_0_prmbl_2_prmbl_2">When FEAT_ED_PIDR is implemented:</span>  
Preamble.

Reads as `0x05`.

Access to this field is RO.

<span id="field_ext_edcidr2_fieldset_0_prmbl_2_reserved">Otherwise:</span>  
Reserved, RAZ.

###### Accessing EDCIDR2

EDCIDR2 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| Debug         | `0xFF8`    | EDCIDR2      |

Accessible as follows:

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
