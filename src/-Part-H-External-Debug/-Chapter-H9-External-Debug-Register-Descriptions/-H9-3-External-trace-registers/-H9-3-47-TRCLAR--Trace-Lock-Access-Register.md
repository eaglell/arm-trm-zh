##### ​H9.3.47
TRCLAR, Trace Lock Access Register

##### H9.3.47 TRCLAR, Trace Lock Access Register

The TRCLAR characteristics are:

Purpose  
Used to lock and unlock the Software Lock.

> #### Note
>
> ETE does not implement the Software Lock.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
This register is present only when FEAT_ETE is implemented, FEAT_TRC_EXT is implemented, and ETE Software Lock is implemented. Otherwise, direct accesses to TRCLAR are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCLAR is a 32-bit register.

###### Field descriptions

<div id="ext_trclar_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89947?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89947" />

</div>

<span id="fieldset_ext_trclar_fieldset_0_key">KEY, bits \[31:0\]</span>  
<span id="field_ext_trclar_fieldset_0_key_key">When ETE Software Lock is implemented:</span>  
Software Lock Key.

A value of `0xC5ACCE55` unlocks the Software Lock.

Any other value locks the Software Lock.

<span id="field_ext_trclar_fieldset_0_key_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing TRCLAR

External debugger accesses to this register are unaffected by the OS Lock.

TRCLAR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0xFB0`    | TRCLAR       |

Accessible as follows:

- When !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are WO.
