##### ​H9.4.16
TRBLAR, Lock Access Register

##### H9.4.16 TRBLAR, Lock Access Register

The TRBLAR characteristics are:

Purpose  
For components that implement the Software Lock, used to lock and unlock the Software Lock. This component does not implement the Software Lock.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
TRBLAR is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBLAR are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRBLAR is a 32-bit register.

###### Field descriptions

<div id="ext_trblar_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b209?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b209" />

</div>

<span id="field_ext_trblar_fieldset_0_reserved">Bits \[31:0\]</span>  
Reserved, WI.

Software Lock Key. The Software Lock is not implemented.

This field ignores writes.

###### Accessing TRBLAR

TRBLAR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| TRBE          | `0xFB0`    | TRBLAR       |

Accessible as follows:

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are WO.
