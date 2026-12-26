##### ​H9.4.12
TRBDEVID2, Device Configuration Register 2

##### H9.4.12 TRBDEVID2, Device Configuration Register 2

The TRBDEVID2 characteristics are:

Purpose  
Provides discovery information for the component.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
TRBDEVID2 is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBDEVID2 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRBDEVID2 is a 32-bit register.

###### Field descriptions

<div id="ext_trbdevid2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b217?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b217" />

</div>

<span id="field_ext_trbdevid2_fieldset_0_reserved">Bits \[31:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing TRBDEVID2

TRBDEVID2 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| TRBE          | `0xFC0`    | TRBDEVID2    |

Accessible as follows:

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
