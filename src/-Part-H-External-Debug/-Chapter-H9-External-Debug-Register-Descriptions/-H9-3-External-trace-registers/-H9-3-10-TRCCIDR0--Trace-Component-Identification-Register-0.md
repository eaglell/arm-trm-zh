##### ​H9.3.10
TRCCIDR0, Trace Component Identification Register 0

##### H9.3.10 TRCCIDR0, Trace Component Identification Register 0

The TRCCIDR0 characteristics are:

Purpose  
Provides discovery information about the component.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCCIDR0 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCCIDR0 is a 32-bit register.

###### Field descriptions

<div id="ext_trccidr0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a57c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a57c" />

</div>

<span id="field_ext_trccidr0_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trccidr0_fieldset_0_prmbl_0">PRMBL_0, bits \[7:0\]</span>  
Preamble.

Reads as `0x0D`.

Access to this field is RO.

###### Accessing TRCCIDR0

External debugger accesses to this register are unaffected by the OS Lock.

TRCCIDR0 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0xFF0`    | TRCCIDR0     |

Accessible as follows:

- When !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
