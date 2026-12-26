##### ​H9.3.13
TRCCIDR3, Trace Component Identification Register 3

##### H9.3.13 TRCCIDR3, Trace Component Identification Register 3

The TRCCIDR3 characteristics are:

Purpose  
Provides discovery information about the component.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCCIDR3 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCCIDR3 is a 32-bit register.

###### Field descriptions

<div id="ext_trccidr3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed898cc?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed898cc" />

</div>

<span id="field_ext_trccidr3_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trccidr3_fieldset_0_prmbl_3">PRMBL_3, bits \[7:0\]</span>  
Preamble.

Reads as `0xB1`.

Access to this field is RO.

###### Accessing TRCCIDR3

External debugger accesses to this register are unaffected by the OS Lock.

TRCCIDR3 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0xFFC`    | TRCCIDR3     |

Accessible as follows:

- When !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
