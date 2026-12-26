##### ​H9.3.37
TRCIDR4, Trace ID Register 4

##### H9.3.37 TRCIDR4, Trace ID Register 4

The TRCIDR4 characteristics are:

Purpose  
Returns the tracing capabilities of the trace unit.

<!-- -->

Configuration  
External register TRCIDR4 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-39-TRCIDR4--Trace-ID-Register-4?lang=en#reg_aarch64_trcidr4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-39-TRCIDR4--Trace-ID-Register-4?lang=en#reg_aarch64_trcidr4">TRCIDR4[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCIDR4 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCIDR4 is a 32-bit register.

###### Field descriptions

<div id="ext_trcidr4_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed897e2?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed897e2" />

</div>

<span id="field_ext_trcidr4_fieldset_0_numvmidc">NUMVMIDC, bits \[31:28\]</span>  
Indicates the number of Virtual Context Identifier Comparators that are available for tracing.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **NUMVMIDC**     | **Meaning**                                                                  |
|------------------|------------------------------------------------------------------------------|
| `'0000'..'1000'` | The number of Virtual Context Identifier Comparators in this implementation. |

All other values are reserved.

If the PE does not implement EL2 then this field is `'0000'`.

The parameter NUM_TRACE_VIRTUAL_CONTEXT_IDENTIFIER_COMPARATORS is derived from this value.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr4_fieldset_0_numcidc">NUMCIDC, bits \[27:24\]</span>  
Indicates the number of Context Identifier Comparators that are available for tracing.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **NUMCIDC**      | **Meaning**                                                          |
|------------------|----------------------------------------------------------------------|
| `'0000'..'1000'` | The number of Context Identifier Comparators in this implementation. |

All other values are reserved.

The parameter NUM_TRACE_CONTEXT_IDENTIFIER_COMPARATORS is derived from this value.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr4_fieldset_0_numsscc">NUMSSCC, bits \[23:20\]</span>  
Indicates the number of Single-shot Comparator Controls that are available for tracing.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **NUMSSCC**      | **Meaning**                                                           |
|------------------|-----------------------------------------------------------------------|
| `'0000'..'1000'` | The number of Single-shot Comparator Controls in this implementation. |

All other values are reserved.

The parameter NUM_TRACE_SINGLE_SHOT_COMPARATOR_CONTROLS is derived from this value.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr4_fieldset_0_numrspair">NUMRSPAIR, bits \[19:16\]</span>  
Indicates the number of resource selector pairs that are available for tracing.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **NUMRSPAIR**    | **Meaning**                                                              |
|------------------|--------------------------------------------------------------------------|
| `'0000'`         | This implementation has zero resource selector pairs.                    |
| `'0001'..'1111'` | The number of resource selector pairs in this implementation, minus one. |

All other values are reserved.

The parameter NUM_TRACE_RESOURCE_SELECTOR_PAIRS is derived from this value.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr4_fieldset_0_numpc">NUMPC, bits \[15:12\]</span>  
Indicates the number of PE Comparator Inputs that are available for tracing.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **NUMPC**        | **Meaning**                                                |
|------------------|------------------------------------------------------------|
| `'0000'..'1000'` | The number of PE Comparator Inputs in this implementation. |

All other values are reserved.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr4_fieldset_0_reserved">Bits \[11:9\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trcidr4_fieldset_0_suppdac">SUPPDAC, bit \[8\]</span>  
<span id="field_ext_trcidr4_fieldset_0_suppdac_suppdac">When TRCIDR4.NUMACPAIRS != `'0000'`:</span>  
Indicates whether data address comparisons are implemented. Data address comparisons are not implemented in ETE and are reserved for other trace architectures. Allocated in other trace architectures.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SUPPDAC** | **Meaning**                               |
|-------------|-------------------------------------------|
| `'0'`       | Data address comparisons not implemented. |
| `'1'`       | Data address comparisons implemented.     |

When FEAT_ETE is implemented, the only permitted value is 0.

Access to this field is RO.

<span id="field_ext_trcidr4_fieldset_0_suppdac_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcidr4_fieldset_0_numdvc">NUMDVC, bits \[7:4\]</span>  
Indicates the number of data value comparators. Data value comparators are not implemented in ETE and are reserved for other trace architectures. Allocated in other trace architectures.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **NUMDVC**       | **Meaning**                                                  |
|------------------|--------------------------------------------------------------|
| `'0000'..'1000'` | The number of data value comparators in this implementation. |

All other values are reserved.

When FEAT_ETE is implemented, the only permitted value is `'0000'`.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr4_fieldset_0_numacpairs">NUMACPAIRS, bits \[3:0\]</span>  
Indicates the number of Address Comparator pairs that are available for tracing.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **NUMACPAIRS**   | **Meaning**                                                    |
|------------------|----------------------------------------------------------------|
| `'0000'..'1000'` | The number of Address Comparator pairs in this implementation. |

All other values are reserved.

The parameter NUM_TRACE_ADDRESS_COMPARATOR_PAIRS is derived from this value.

Access to this field is RO.

###### Accessing TRCIDR4

TRCIDR4 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x1F0`    | TRCIDR4      |

Accessible as follows:

- When OSLockStatus() or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
