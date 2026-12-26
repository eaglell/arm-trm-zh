##### ​H9.4.26
TRBPIDR5, Peripheral Identification Register 5

##### H9.4.26 TRBPIDR5, Peripheral Identification Register 5

The TRBPIDR5 characteristics are:

Purpose  
Provides discovery information about the component.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
TRBPIDR5 is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBPIDR5 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRBPIDR5 is a 32-bit register.

###### Field descriptions

<div id="ext_trbpidr5_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a9b1?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a9b1" />

</div>

<span id="field_ext_trbpidr5_fieldset_0_reserved">Bits \[31:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing TRBPIDR5

TRBPIDR5 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| TRBE          | `0xFD4`    | TRBPIDR5     |

Accessible as follows:

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
