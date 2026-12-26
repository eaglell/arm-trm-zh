##### ​H9.3.31
TRCIDR10, Trace ID Register 10

##### H9.3.31 TRCIDR10, Trace ID Register 10

The TRCIDR10 characteristics are:

Purpose  
Returns the tracing capabilities of the trace unit.

<!-- -->

Configuration  
External register TRCIDR10 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-33-TRCIDR10--Trace-ID-Register-10?lang=en#reg_aarch64_trcidr10" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-33-TRCIDR10--Trace-ID-Register-10?lang=en#reg_aarch64_trcidr10">TRCIDR10[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCIDR10 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCIDR10 is a 32-bit register.

###### Field descriptions

<div id="ext_trcidr10_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89968?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89968" />

</div>

<span id="fieldset_ext_trcidr10_fieldset_0_nump1key">NUMP1KEY, bits \[31:0\]</span>  
<span id="field_ext_trcidr10_fieldset_0_nump1key_nump1key">When TRCIDR0.TRCDATA != `'00'`:</span>  
Indicates the number of P1 right-hand keys. Data tracing is not implemented in ETE and this field is reserved for other trace architectures. Allocated in other trace architectures.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<span id="field_ext_trcidr10_fieldset_0_nump1key_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing TRCIDR10

TRCIDR10 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x188`    | TRCIDR10     |

Accessible as follows:

- When OSLockStatus() or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
