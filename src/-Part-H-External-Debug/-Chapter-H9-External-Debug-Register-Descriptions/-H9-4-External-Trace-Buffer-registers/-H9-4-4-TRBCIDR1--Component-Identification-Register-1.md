##### ​H9.4.4
TRBCIDR1, Component Identification Register 1

##### H9.4.4 TRBCIDR1, Component Identification Register 1

The TRBCIDR1 characteristics are:

Purpose  
Provides discovery information about the component.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
TRBCIDR1 is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBCIDR1 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRBCIDR1 is a 32-bit register.

###### Field descriptions

<div id="ext_trbcidr1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ec1?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ec1" />

</div>

<span id="field_ext_trbcidr1_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trbcidr1_fieldset_0_class">CLASS, bits \[7:4\]</span>  
Component class.

| **CLASS** | **Meaning**          |
|-----------|----------------------|
| `'1001'`  | CoreSight component. |

Other values are defined by the CoreSight Architecture.

This field reads as `0x9`.

Access to this field is RO.

<!-- -->

<span id="field_ext_trbcidr1_fieldset_0_prmbl_1">PRMBL_1, bits \[3:0\]</span>  
Preamble.

Reads as `'0000'`.

Access to this field is RO.

###### Accessing TRBCIDR1

TRBCIDR1 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| TRBE          | `0xFF4`    | TRBCIDR1     |

Accessible as follows:

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
