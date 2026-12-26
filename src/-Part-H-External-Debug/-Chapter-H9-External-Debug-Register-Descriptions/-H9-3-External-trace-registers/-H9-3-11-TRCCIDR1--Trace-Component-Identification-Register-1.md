##### ​H9.3.11
TRCCIDR1, Trace Component Identification Register 1

##### H9.3.11 TRCCIDR1, Trace Component Identification Register 1

The TRCCIDR1 characteristics are:

Purpose  
Provides discovery information about the component.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCCIDR1 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCCIDR1 is a 32-bit register.

###### Field descriptions

<div id="ext_trccidr1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a742?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a742" />

</div>

<span id="field_ext_trccidr1_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trccidr1_fieldset_0_class">CLASS, bits \[7:4\]</span>  
Component class.

| **CLASS** | **Meaning**          |
|-----------|----------------------|
| `'1001'`  | CoreSight component. |

Other values are defined by the CoreSight Architecture.

This field reads as `0x9`.

Access to this field is RO.

<!-- -->

<span id="field_ext_trccidr1_fieldset_0_prmbl_1">PRMBL_1, bits \[3:0\]</span>  
Preamble.

Reads as `'0000'`.

Access to this field is RO.

###### Accessing TRCCIDR1

External debugger accesses to this register are unaffected by the OS Lock.

TRCCIDR1 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0xFF4`    | TRCCIDR1     |

Accessible as follows:

- When !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
