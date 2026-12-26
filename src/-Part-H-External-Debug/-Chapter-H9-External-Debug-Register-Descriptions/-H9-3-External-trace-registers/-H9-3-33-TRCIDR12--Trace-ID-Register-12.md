##### ​H9.3.33
TRCIDR12, Trace ID Register 12

##### H9.3.33 TRCIDR12, Trace ID Register 12

The TRCIDR12 characteristics are:

Purpose  
Returns the tracing capabilities of the trace unit.

<!-- -->

Configuration  
External register TRCIDR12 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-35-TRCIDR12--Trace-ID-Register-12?lang=en#reg_aarch64_trcidr12" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-35-TRCIDR12--Trace-ID-Register-12?lang=en#reg_aarch64_trcidr12">TRCIDR12[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCIDR12 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCIDR12 is a 32-bit register.

###### Field descriptions

<div id="ext_trcidr12_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89dab?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89dab" />

</div>

<span id="fieldset_ext_trcidr12_fieldset_0_numcondkey">NUMCONDKEY, bits \[31:0\]</span>  
<span id="field_ext_trcidr12_fieldset_0_numcondkey_numcondkey">When TRCIDR0.TRCCOND == `'1'`:</span>  
Indicates the number of conditional instruction right-hand keys. Conditional instruction tracing is not implemented in ETE and this field is reserved for other trace architectures. Allocated in other trace architectures.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<span id="field_ext_trcidr12_fieldset_0_numcondkey_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing TRCIDR12

TRCIDR12 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x190`    | TRCIDR12     |

Accessible as follows:

- When OSLockStatus() or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
