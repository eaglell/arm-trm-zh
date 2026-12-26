##### ​H9.3.35
TRCIDR2, Trace ID Register 2

##### H9.3.35 TRCIDR2, Trace ID Register 2

The TRCIDR2 characteristics are:

Purpose  
Returns the tracing capabilities of the trace unit.

<!-- -->

Configuration  
External register TRCIDR2 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-37-TRCIDR2--Trace-ID-Register-2?lang=en#reg_aarch64_trcidr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-37-TRCIDR2--Trace-ID-Register-2?lang=en#reg_aarch64_trcidr2">TRCIDR2[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCIDR2 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCIDR2 is a 32-bit register.

###### Field descriptions

<div id="ext_trcidr2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a329?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a329" />

</div>

<span id="field_ext_trcidr2_fieldset_0_wfxmode">WFXMODE, bit \[31\]</span>  
Indicates whether `WFI`, `WFIT`, `WFE`, and `WFET` instructions are classified as P0 instructions:

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **WFXMODE** | **Meaning**                                                                          |
|-------------|--------------------------------------------------------------------------------------|
| `'0'`       | `WFI`, `WFIT`, `WFE`, and `WFET` instructions are not classified as P0 instructions. |
| `'1'`       | `WFI`, `WFIT`, `WFE`, and `WFET` instructions are classified as P0 instructions.     |

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr2_fieldset_0_vmidopt">VMIDOPT, bits \[30:29\]</span>  
Indicates the options for Virtual context identifier selection.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **VMIDOPT** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
|-------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'00'`      | Virtual context identifier selection not supported. <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-19-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_ext_trcconfigr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-19-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_ext_trcconfigr">TRCCONFIGR</a>.VMIDOPT is <span class="small">RES0</span>. |
| `'01'`      | Virtual context identifier selection supported. <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-19-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_ext_trcconfigr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-19-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_ext_trcconfigr">TRCCONFIGR</a>.VMIDOPT is implemented.                         |
| `'10'`      | Virtual context identifier selection not supported. <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-19-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_ext_trcconfigr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-19-TRCCONFIGR--Trace-Configuration-Register?lang=en#reg_ext_trcconfigr">TRCCONFIGR</a>.VMIDOPT is <span class="small">RES1</span>. |

All other values are reserved.

If TRCIDR2.VMIDSIZE == `'00000'` then this field is `'00'`.

If TRCIDR2.VMIDSIZE != `'00000'` then this field is `'10'`.

Access to this field is RO.

<!-- -->

<span id="fieldset_ext_trcidr2_fieldset_0_ccsize">CCSIZE, bits \[28:25\]</span>  
<span id="field_ext_trcidr2_fieldset_0_ccsize_ccsize">When TRCIDR0.TRCCCI == `'1'`:</span>  
Indicates the size of the cycle counter.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **CCSIZE** | **Meaning**                             |
|------------|-----------------------------------------|
| `'0000'`   | The cycle counter is 12 bits in length. |
| `'0001'`   | The cycle counter is 13 bits in length. |
| `'0010'`   | The cycle counter is 14 bits in length. |
| `'0011'`   | The cycle counter is 15 bits in length. |
| `'0100'`   | The cycle counter is 16 bits in length. |
| `'0101'`   | The cycle counter is 17 bits in length. |
| `'0110'`   | The cycle counter is 18 bits in length. |
| `'0111'`   | The cycle counter is 19 bits in length. |
| `'1000'`   | The cycle counter is 20 bits in length. |

All other values are reserved.

Access to this field is RO.

<span id="field_ext_trcidr2_fieldset_0_ccsize_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trcidr2_fieldset_0_dvsize">DVSIZE, bits \[24:20\]</span>  
<span id="field_ext_trcidr2_fieldset_0_dvsize_dvsize">When TRCIDR0.TRCDATA != `'00'`:</span>  
Indicates the data value size in bytes. Data tracing is not implemented in ETE and this field is reserved for other trace architectures. Allocated in other trace architectures.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **DVSIZE** | **Meaning**                                             |
|------------|---------------------------------------------------------|
| `'00000'`  | Data value tracing not implemented.                     |
| `'00100'`  | Data value tracing has a maximum of 32-bit data values. |
| `'01000'`  | Data value tracing has a maximum of 64-bit data values. |

All other values are reserved.

Access to this field is RO.

<span id="field_ext_trcidr2_fieldset_0_dvsize_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trcidr2_fieldset_0_dasize">DASIZE, bits \[19:15\]</span>  
<span id="field_ext_trcidr2_fieldset_0_dasize_dasize">When TRCIDR0.TRCDATA != `'00'`:</span>  
Indicates the data address size in bytes. Data tracing is not implemented in ETE and this field is reserved for other trace architectures. Allocated in other trace architectures.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **DASIZE** | **Meaning**                                                  |
|------------|--------------------------------------------------------------|
| `'00000'`  | Data address tracing not implemented.                        |
| `'00100'`  | Data address tracing has a maximum of 32-bit data addresses. |
| `'01000'`  | Data address tracing has a maximum of 64-bit data addresses. |

All other values are reserved.

Access to this field is RO.

<span id="field_ext_trcidr2_fieldset_0_dasize_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcidr2_fieldset_0_vmidsize">VMIDSIZE, bits \[14:10\]</span>  
Indicates the trace unit Virtual context identifier size.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **VMIDSIZE** | **Meaning**                                          |
|--------------|------------------------------------------------------|
| `'00000'`    | Virtual context identifier tracing is not supported. |
| `'00001'`    | 8-bit Virtual context identifier size.               |
| `'00010'`    | 16-bit Virtual context identifier size.              |
| `'00100'`    | 32-bit Virtual context identifier size.              |

All other values are reserved.

If the PE does not implement EL2 then this field is `'00000'`.

If the PE implements EL2 then this field is `'00100'`.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr2_fieldset_0_cidsize">CIDSIZE, bits \[9:5\]</span>  
Indicates the Context identifier size.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **CIDSIZE** | **Meaning**                                  |
|-------------|----------------------------------------------|
| `'00000'`   | Context identifier tracing is not supported. |
| `'00100'`   | 32-bit Context identifier size.              |

All other values are reserved.

When FEAT_ETE is implemented, the only permitted value is `'00100'`.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr2_fieldset_0_iasize">IASIZE, bits \[4:0\]</span>  
Virtual instruction address size.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **IASIZE** | **Meaning**                                 |
|------------|---------------------------------------------|
| `'00100'`  | Maximum of 32-bit instruction address size. |
| `'01000'`  | Maximum of 64-bit instruction address size. |

All other values are reserved.

When FEAT_ETE is implemented, the only permitted value is `'01000'`.

Access to this field is RO.

###### Accessing TRCIDR2

TRCIDR2 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x1E8`    | TRCIDR2      |

Accessible as follows:

- When OSLockStatus() or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
