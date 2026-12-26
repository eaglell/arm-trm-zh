##### ​H9.3.30
TRCIDR1, Trace ID Register 1

##### H9.3.30 TRCIDR1, Trace ID Register 1

The TRCIDR1 characteristics are:

Purpose  
Returns the tracing capabilities of the trace unit.

<!-- -->

Configuration  
External register TRCIDR1 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-32-TRCIDR1--Trace-ID-Register-1?lang=en#reg_aarch64_trcidr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-32-TRCIDR1--Trace-ID-Register-1?lang=en#reg_aarch64_trcidr1">TRCIDR1[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCIDR1 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCIDR1 is a 32-bit register.

###### Field descriptions

<div id="ext_trcidr1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a0e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a0e" />

</div>

<span id="field_ext_trcidr1_fieldset_0_designer">DESIGNER, bits \[31:24\]</span>  
Indicates which company designed the trace unit. The permitted values of this field are the same as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-137-MIDR-EL1--Main-ID-Register?lang=en#reg_aarch64_midr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-137-MIDR-EL1--Main-ID-Register?lang=en#reg_aarch64_midr_el1">MIDR_EL1</a>.Implementer.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr1_fieldset_0_reserved">Bits \[23:16\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_TRCIDR1_fieldset_0_Reserved">Bits \[15:12\]</span>  
Reserved, <span class="small">RES1</span>.

<!-- -->

<span id="field_ext_trcidr1_fieldset_0_trcarchmaj">TRCARCHMAJ, bits \[11:8\]</span>  
Major architecture version.

| **TRCARCHMAJ** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'1111'`       | If both TRCIDR1.TRCARCHMAJ and TRCIDR1.TRCARCHMIN == `0xF` then refer to <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-21-TRCDEVARCH--Trace-Device-Architecture-Register?lang=en#reg_ext_trcdevarch" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-21-TRCDEVARCH--Trace-Device-Architecture-Register?lang=en#reg_ext_trcdevarch">TRCDEVARCH</a>. |

All other values are reserved.

This field reads as `'1111'`.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr1_fieldset_0_trcarchmin">TRCARCHMIN, bits \[7:4\]</span>  
Minor architecture version.

| **TRCARCHMIN** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'1111'`       | If both TRCIDR1.TRCARCHMAJ and TRCIDR1.TRCARCHMIN == `0xF` then refer to <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-21-TRCDEVARCH--Trace-Device-Architecture-Register?lang=en#reg_ext_trcdevarch" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-21-TRCDEVARCH--Trace-Device-Architecture-Register?lang=en#reg_ext_trcdevarch">TRCDEVARCH</a>. |

All other values are reserved.

This field reads as `'1111'`.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr1_fieldset_0_revision">REVISION, bits \[3:0\]</span>  
Implementation revision.

Returns an <span class="small">IMPLEMENTATION DEFINED</span> value that identifies the revision of the trace unit.

Arm deprecates any use of this field and recommends that implementations set this field to zero.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

###### Accessing TRCIDR1

TRCIDR1 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x1E4`    | TRCIDR1      |

Accessible as follows:

- When OSLockStatus() or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
