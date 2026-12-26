##### ​H9.4.7 TRBCR,
Trace Buffer Control Register

##### H9.4.7 TRBCR, Trace Buffer Control Register

The TRBCR characteristics are:

Purpose  
Provides trace buffer controls for an external debugger.

<!-- -->

Configuration  
TRBCR is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBCR are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRBCR is a 64-bit register.

###### Field descriptions

<div id="ext_trbcr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a74b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a74b" />

</div>

<span id="field_ext_trbcr_fieldset_0_reserved">Bits \[63:1\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trbcr_fieldset_0_manstop">ManStop, bit \[0\]</span>  
Flush and Stop collection. A write of 1 to this field causes a trace buffer flush, and on completion of the flush, Collection is stopped and the Trace Buffer Unit writes all trace data it has Accepted from the trace unit to memory, adding padding data if necessary.

Access to this field is WO/RAZ.

###### Accessing TRBCR

TRBCR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| TRBE          | `0x038`    | TRBCR        |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), or !AllowExternalTraceBufferAccess(addrdesc), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.
