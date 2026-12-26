##### ​H9.3.23
TRCDEVID1, Trace Device Configuration Register 1

##### H9.3.23 TRCDEVID1, Trace Device Configuration Register 1

The TRCDEVID1 characteristics are:

Purpose  
Provides discovery information for the component.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCDEVID1 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCDEVID1 is a 32-bit register.

###### Field descriptions

<div id="ext_trcdevid1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c97?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c97" />

</div>

<span id="field_ext_trcdevid1_fieldset_0_reserved">Bits \[31:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing TRCDEVID1

External debugger accesses to this register are unaffected by the OS Lock.

TRCDEVID1 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0xFC4`    | TRCDEVID1    |

Accessible as follows:

- When !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
