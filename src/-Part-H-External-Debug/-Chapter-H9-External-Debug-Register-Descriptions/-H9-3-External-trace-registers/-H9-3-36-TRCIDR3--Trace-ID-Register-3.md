##### ​H9.3.36
TRCIDR3, Trace ID Register 3

##### H9.3.36 TRCIDR3, Trace ID Register 3

The TRCIDR3 characteristics are:

Purpose  
Returns the base architecture of the trace unit.

<!-- -->

Configuration  
External register TRCIDR3 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-38-TRCIDR3--Trace-ID-Register-3?lang=en#reg_aarch64_trcidr3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-38-TRCIDR3--Trace-ID-Register-3?lang=en#reg_aarch64_trcidr3">TRCIDR3[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCIDR3 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCIDR3 is a 32-bit register.

###### Field descriptions

<div id="ext_trcidr3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a560?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a560" />

</div>

<span id="field_ext_trcidr3_fieldset_0_nooverflow">NOOVERFLOW, bit \[31\]</span>  
Indicates if overflow prevention is implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **NOOVERFLOW** | **Meaning**                             |
|----------------|-----------------------------------------|
| `'0'`          | Overflow prevention is not implemented. |
| `'1'`          | Overflow prevention is implemented.     |

If TRCIDR3.STALLCTL == 0 then this field is 0.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr3_fieldset_0_numproc">NUMPROC, bits \[13:12, 30:28\]</span>  
The NUMPROC field is split as follows:

- NUMPROC\[2:0\] is bits\[30:28\].
- NUMPROC\[4:3\] is bits\[13:12\].

Indicates the number of PEs available for tracing.

| **NUMPROC** | **Meaning**                      |
|-------------|----------------------------------|
| `'00000'`   | The trace unit can trace one PE. |

When FEAT_ETE is implemented, the only permitted value is `'00000'`.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr3_fieldset_0_sysstall">SYSSTALL, bit \[27\]</span>  
Indicates if stalling of the PE is permitted.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SYSSTALL** | **Meaning**                          |
|--------------|--------------------------------------|
| `'0'`        | Stalling of the PE is not permitted. |
| `'1'`        | Stalling of the PE is permitted.     |

The value of this field might be dynamic and change based on system conditions.

If TRCIDR3.STALLCTL == 0 then this field is 0.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr3_fieldset_0_stallctl">STALLCTL, bit \[26\]</span>  
Indicates if trace unit implements stalling of the PE.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **STALLCTL** | **Meaning**                            |
|--------------|----------------------------------------|
| `'0'`        | Stalling of the PE is not implemented. |
| `'1'`        | Stalling of the PE is implemented.     |

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr3_fieldset_0_syncpr">SYNCPR, bit \[25\]</span>  
Indicates if an implementation has a fixed synchronization period.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SYNCPR** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`      | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-72-TRCSYNCPR--Trace-Synchronization-Period-Register?lang=en#reg_ext_trcsyncpr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-72-TRCSYNCPR--Trace-Synchronization-Period-Register?lang=en#reg_ext_trcsyncpr">TRCSYNCPR</a> is read/write so software can change the synchronization period. |
| `'1'`      | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-72-TRCSYNCPR--Trace-Synchronization-Period-Register?lang=en#reg_ext_trcsyncpr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-72-TRCSYNCPR--Trace-Synchronization-Period-Register?lang=en#reg_ext_trcsyncpr">TRCSYNCPR</a> is read-only so the synchronization period is fixed.             |

When FEAT_ETE is implemented, the only permitted value is 0.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr3_fieldset_0_trcerr">TRCERR, bit \[24\]</span>  
Indicates forced tracing of System Error exceptions is implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TRCERR** | **Meaning**                                                   |
|------------|---------------------------------------------------------------|
| `'0'`      | Forced tracing of System Error exceptions is not implemented. |
| `'1'`      | Forced tracing of System Error exceptions is implemented.     |

When FEAT_ETE is implemented, the only permitted value is 1.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr3_fieldset_0_reserved">Bit \[23\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcidr3_fieldset_0_exlevel_ns_el2">EXLEVEL_NS_EL2, bit \[22\]</span>  
Indicates if Non-secure EL2 is implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **EXLEVEL_NS_EL2** | **Meaning**                        |
|--------------------|------------------------------------|
| `'0'`              | Non-secure EL2 is not implemented. |
| `'1'`              | Non-secure EL2 is implemented.     |

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr3_fieldset_0_exlevel_ns_el1">EXLEVEL_NS_EL1, bit \[21\]</span>  
Indicates if Non-secure EL1 is implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **EXLEVEL_NS_EL1** | **Meaning**                        |
|--------------------|------------------------------------|
| `'0'`              | Non-secure EL1 is not implemented. |
| `'1'`              | Non-secure EL1 is implemented.     |

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr3_fieldset_0_exlevel_ns_el0">EXLEVEL_NS_EL0, bit \[20\]</span>  
Indicates if Non-secure EL0 is implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **EXLEVEL_NS_EL0** | **Meaning**                        |
|--------------------|------------------------------------|
| `'0'`              | Non-secure EL0 is not implemented. |
| `'1'`              | Non-secure EL0 is implemented.     |

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr3_fieldset_0_exlevel_s_el3">EXLEVEL_S_EL3, bit \[19\]</span>  
Indicates if EL3 is implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **EXLEVEL_S_EL3** | **Meaning**             |
|-------------------|-------------------------|
| `'0'`             | EL3 is not implemented. |
| `'1'`             | EL3 is implemented.     |

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr3_fieldset_0_exlevel_s_el2">EXLEVEL_S_EL2, bit \[18\]</span>  
Indicates if Secure EL2 is implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **EXLEVEL_S_EL2** | **Meaning**                    |
|-------------------|--------------------------------|
| `'0'`             | Secure EL2 is not implemented. |
| `'1'`             | Secure EL2 is implemented.     |

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr3_fieldset_0_exlevel_s_el1">EXLEVEL_S_EL1, bit \[17\]</span>  
Indicates if Secure EL1 is implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **EXLEVEL_S_EL1** | **Meaning**                    |
|-------------------|--------------------------------|
| `'0'`             | Secure EL1 is not implemented. |
| `'1'`             | Secure EL1 is implemented.     |

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr3_fieldset_0_exlevel_s_el0">EXLEVEL_S_EL0, bit \[16\]</span>  
Indicates if Secure EL0 is implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **EXLEVEL_S_EL0** | **Meaning**                    |
|-------------------|--------------------------------|
| `'0'`             | Secure EL0 is not implemented. |
| `'1'`             | Secure EL0 is implemented.     |

Access to this field is RO.

<!-- -->

<span id="field_ext_TRCIDR3_fieldset_0_Reserved">Bits \[15:14\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trcidr3_fieldset_0_ccitmin">CCITMIN, bits \[11:0\]</span>  
<span id="field_ext_trcidr3_fieldset_0_ccitmin_ccitmin">When TRCIDR0.TRCCCI == `'0'`:</span>  
Indicates the minimum value that can be programmed in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-6-TRCCCCTLR--Trace-Cycle-Count-Control-Register?lang=en#reg_ext_trcccctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-6-TRCCCCTLR--Trace-Cycle-Count-Control-Register?lang=en#reg_ext_trcccctlr">TRCCCCTLR</a>.THRESHOLD.

Reads as `0x000`.

Access to this field is RO.

<span id="field_ext_TRCIDR3_fieldset_0_CCITMIN_CCITMIN">When TRCIDR0.TRCCCI == `'1'`:</span>  
Indicates the minimum value that can be programmed in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-6-TRCCCCTLR--Trace-Cycle-Count-Control-Register?lang=en#reg_ext_trcccctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-6-TRCCCCTLR--Trace-Cycle-Count-Control-Register?lang=en#reg_ext_trcccctlr">TRCCCCTLR</a>.THRESHOLD.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **CCITMIN**    | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `0x001..0xFFF` | The minimum value that can be programmed in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-6-TRCCCCTLR--Trace-Cycle-Count-Control-Register?lang=en#reg_ext_trcccctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-6-TRCCCCTLR--Trace-Cycle-Count-Control-Register?lang=en#reg_ext_trcccctlr">TRCCCCTLR</a>.THRESHOLD. |

The minimum value of this field is `0x001`.

Access to this field is RO.

<span id="field_ext_trcidr3_fieldset_0_ccitmin_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing TRCIDR3

TRCIDR3 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x1EC`    | TRCIDR3      |

Accessible as follows:

- When OSLockStatus() or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
