##### ​H9.4.5
TRBCIDR2, Component Identification Register 2

##### H9.4.5 TRBCIDR2, Component Identification Register 2

The TRBCIDR2 characteristics are:

Purpose  
Provides discovery information about the component.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
TRBCIDR2 is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBCIDR2 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRBCIDR2 is a 32-bit register.

###### Field descriptions

<div id="ext_trbcidr2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad16?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad16" />

</div>

<span id="field_ext_trbcidr2_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trbcidr2_fieldset_0_prmbl_2">PRMBL_2, bits \[7:0\]</span>  
Preamble.

Reads as `0x05`.

Access to this field is RO.

###### Accessing TRBCIDR2

TRBCIDR2 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| TRBE          | `0xFF8`    | TRBCIDR2     |

Accessible as follows:

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
