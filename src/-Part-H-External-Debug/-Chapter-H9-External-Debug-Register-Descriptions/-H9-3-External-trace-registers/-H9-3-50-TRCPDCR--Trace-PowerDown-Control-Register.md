##### ​H9.3.50
TRCPDCR, Trace PowerDown Control Register

##### H9.3.50 TRCPDCR, Trace PowerDown Control Register

The TRCPDCR characteristics are:

Purpose  
Requests the system to provide power to the trace unit.

<!-- -->

Configuration  
This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCPDCR are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCPDCR is a 32-bit register.

###### Field descriptions

<div id="ext_trcpdcr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a925?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a925" />

</div>

<span id="field_ext_trcpdcr_fieldset_0_reserved">Bits \[31:4\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcpdcr_fieldset_0_pu">PU, bit \[3\]</span>  
Power Up Request.

| **PU** | **Meaning**                                                                                                                                                             |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | The system can remove power from the trace unit core power domain, or requests for power to the trace unit core power domain are implemented outside of the trace unit. |
| `'1'`  | The system must provide power to the trace unit core power domain.                                                                                                      |

This field is <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_TRCPDCR_fieldset_0_Reserved">Bits \[2:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing TRCPDCR

External debugger accesses to this register are unaffected by the OS Lock.

TRCPDCR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x310`    | TRCPDCR      |

Accessible as follows:

- When !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.
