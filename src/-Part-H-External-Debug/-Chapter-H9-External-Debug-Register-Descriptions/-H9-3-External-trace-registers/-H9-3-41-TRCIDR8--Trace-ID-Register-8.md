##### ​H9.3.41
TRCIDR8, Trace ID Register 8

##### H9.3.41 TRCIDR8, Trace ID Register 8

The TRCIDR8 characteristics are:

Purpose  
Returns the maximum speculation depth of the instruction trace element stream.

<!-- -->

Configuration  
External register TRCIDR8 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-43-TRCIDR8--Trace-ID-Register-8?lang=en#reg_aarch64_trcidr8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-43-TRCIDR8--Trace-ID-Register-8?lang=en#reg_aarch64_trcidr8">TRCIDR8[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCIDR8 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCIDR8 is a 32-bit register.

###### Field descriptions

<div id="ext_trcidr8_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89cb5?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89cb5" />

</div>

<span id="field_ext_trcidr8_fieldset_0_maxspec">MAXSPEC, bits \[31:0\]</span>  
Indicates the maximum speculation depth of the instruction trace element stream. This is the maximum number of P0 elements in the trace element stream that can be speculative at any time.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

###### Accessing TRCIDR8

TRCIDR8 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x180`    | TRCIDR8      |

Accessible as follows:

- When OSLockStatus() or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
