##### ​H9.3.58
TRCPIDR6, Trace Peripheral Identification Register 6

##### H9.3.58 TRCPIDR6, Trace Peripheral Identification Register 6

The TRCPIDR6 characteristics are:

Purpose  
Provides discovery information about the component.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCPIDR6 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCPIDR6 is a 32-bit register.

###### Field descriptions

<div id="ext_trcpidr6_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a79?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a79" />

</div>

<span id="field_ext_trcpidr6_fieldset_0_reserved">Bits \[31:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing TRCPIDR6

External debugger accesses to this register are unaffected by the OS Lock.

TRCPIDR6 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0xFD8`    | TRCPIDR6     |

Accessible as follows:

- When !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
