##### ​H9.4.10
TRBDEVID, Device Configuration Register

##### H9.4.10 TRBDEVID, Device Configuration Register

The TRBDEVID characteristics are:

Purpose  
Provides discovery information for the component.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
TRBDEVID is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBDEVID are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRBDEVID is a 32-bit register.

###### Field descriptions

<div id="ext_trbdevid_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a08f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a08f" />

</div>

<span id="field_ext_trbdevid_fieldset_0_reserved">Bits \[31:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing TRBDEVID

TRBDEVID can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| TRBE          | `0xFC8`    | TRBDEVID     |

Accessible as follows:

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
