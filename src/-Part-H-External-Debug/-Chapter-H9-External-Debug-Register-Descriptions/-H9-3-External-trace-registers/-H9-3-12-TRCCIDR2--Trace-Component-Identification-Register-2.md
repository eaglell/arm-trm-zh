##### ​H9.3.12
TRCCIDR2, Trace Component Identification Register 2

##### H9.3.12 TRCCIDR2, Trace Component Identification Register 2

The TRCCIDR2 characteristics are:

Purpose  
Provides discovery information about the component.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCCIDR2 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCCIDR2 is a 32-bit register.

###### Field descriptions

<div id="ext_trccidr2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a0bd?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a0bd" />

</div>

<span id="field_ext_trccidr2_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trccidr2_fieldset_0_prmbl_2">PRMBL_2, bits \[7:0\]</span>  
Preamble.

Reads as `0x05`.

Access to this field is RO.

###### Accessing TRCCIDR2

External debugger accesses to this register are unaffected by the OS Lock.

TRCCIDR2 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0xFF8`    | TRCCIDR2     |

Accessible as follows:

- When !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
