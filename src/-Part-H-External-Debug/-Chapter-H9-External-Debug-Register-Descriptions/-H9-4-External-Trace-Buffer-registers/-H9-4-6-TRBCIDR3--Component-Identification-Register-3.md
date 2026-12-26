##### ​H9.4.6
TRBCIDR3, Component Identification Register 3

##### H9.4.6 TRBCIDR3, Component Identification Register 3

The TRBCIDR3 characteristics are:

Purpose  
Provides discovery information about the component.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
TRBCIDR3 is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBCIDR3 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRBCIDR3 is a 32-bit register.

###### Field descriptions

<div id="ext_trbcidr3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aaa1?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aaa1" />

</div>

<span id="field_ext_trbcidr3_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trbcidr3_fieldset_0_prmbl_3">PRMBL_3, bits \[7:0\]</span>  
Preamble.

Reads as `0xB1`.

Access to this field is RO.

###### Accessing TRBCIDR3

TRBCIDR3 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| TRBE          | `0xFFC`    | TRBCIDR3     |

Accessible as follows:

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
