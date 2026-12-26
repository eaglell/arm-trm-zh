##### ​H9.3.38
TRCIDR5, Trace ID Register 5

##### H9.3.38 TRCIDR5, Trace ID Register 5

The TRCIDR5 characteristics are:

Purpose  
Returns the tracing capabilities of the trace unit.

<!-- -->

Configuration  
External register TRCIDR5 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-40-TRCIDR5--Trace-ID-Register-5?lang=en#reg_aarch64_trcidr5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-40-TRCIDR5--Trace-ID-Register-5?lang=en#reg_aarch64_trcidr5">TRCIDR5[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCIDR5 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCIDR5 is a 32-bit register.

###### Field descriptions

<div id="ext_trcidr5_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aae7?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aae7" />

</div>

<span id="field_ext_trcidr5_fieldset_0_oe">OE, bit \[31\]</span>  
Indicates support for the ETE Trace Output Enable.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **OE** | **Meaning**                                 |
|--------|---------------------------------------------|
| `'0'`  | ETE Trace Output Enable is not implemented. |
| `'1'`  | ETE Trace Output Enable is implemented.     |

When FEAT_ETEv1p3 is implemented and when any <span class="small">IMPLEMENTATION DEFINED</span> trace output interface is implemented, this field is 1.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr5_fieldset_0_numcntr">NUMCNTR, bits \[30:28\]</span>  
Indicates the number of Counters that are available for tracing.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **NUMCNTR**    | **Meaning**                         |
|----------------|-------------------------------------|
| `'000'..'100'` | The number of Counters implemented. |

All other values are reserved.

If <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-37-TRCIDR4--Trace-ID-Register-4?lang=en#reg_ext_trcidr4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-37-TRCIDR4--Trace-ID-Register-4?lang=en#reg_ext_trcidr4">TRCIDR4</a>.NUMRSPAIR == `'0000'` then this field is `'000'`.

The parameter NUM_TRACE_COUNTERS is derived from this value.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr5_fieldset_0_numseqstate">NUMSEQSTATE, bits \[27:25\]</span>  
Indicates if the Sequencer is implemented and the number of Sequencer states that are implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **NUMSEQSTATE** | **Meaning**                            |
|-----------------|----------------------------------------|
| `'000'`         | The Sequencer is not implemented.      |
| `'100'`         | Four Sequencer states are implemented. |

All other values are reserved.

If <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-37-TRCIDR4--Trace-ID-Register-4?lang=en#reg_ext_trcidr4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-37-TRCIDR4--Trace-ID-Register-4?lang=en#reg_ext_trcidr4">TRCIDR4</a>.NUMRSPAIR == `'0000'` then this field is `'000'`.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr5_fieldset_0_reserved">Bit \[24\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcidr5_fieldset_0_lpoverride">LPOVERRIDE, bit \[23\]</span>  
Indicates support for Low-power Override Mode.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **LPOVERRIDE** | **Meaning**                                              |
|----------------|----------------------------------------------------------|
| `'0'`          | The trace unit does not support Low-power Override Mode. |
| `'1'`          | The trace unit supports Low-power Override Mode.         |

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr5_fieldset_0_atbtrig">ATBTRIG, bit \[22\]</span>  
Indicates if the implementation can support ATB triggers.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **ATBTRIG** | **Meaning**                                       |
|-------------|---------------------------------------------------|
| `'0'`       | The implementation does not support ATB triggers. |
| `'1'`       | The implementation supports ATB triggers.         |

If <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-37-TRCIDR4--Trace-ID-Register-4?lang=en#reg_ext_trcidr4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-37-TRCIDR4--Trace-ID-Register-4?lang=en#reg_ext_trcidr4">TRCIDR4</a>.NUMRSPAIR == `'0000'` then this field is 0.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr5_fieldset_0_traceidsize">TRACEIDSIZE, bits \[21:16\]</span>  
Indicates the trace ID width.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TRACEIDSIZE** | **Meaning**                                      |
|-----------------|--------------------------------------------------|
| `'000000'`      | The external trace interface is not implemented. |
| `'000111'`      | The implementation supports a 7-bit trace ID.    |

All other values are reserved.

> #### Note
>
> AMBA ATB requires a 7-bit trace ID width.

Access to this field is RO.

<!-- -->

<span id="field_ext_TRCIDR5_fieldset_0_Reserved">Bits \[15:12\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcidr5_fieldset_0_numextinsel">NUMEXTINSEL, bits \[11:9\]</span>  
Indicates how many External Input Selector resources are implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **NUMEXTINSEL** | **Meaning**                                                  |
|-----------------|--------------------------------------------------------------|
| `'000'..'100'`  | The number of External Input Selector resources implemented. |

All other values are reserved.

The parameter NUM_TRACE_EXTERNAL_INPUT_SELECTOR_RESOURCES is derived from this value.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr5_fieldset_0_numextin">NUMEXTIN, bits \[8:0\]</span>  
Indicates how many External Inputs are implemented.

| **NUMEXTIN**  | **Meaning**                  |
|---------------|------------------------------|
| `'111111111'` | Unified PMU event selection. |

All other values are reserved.

Access to this field is RO.

###### Accessing TRCIDR5

TRCIDR5 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x1F4`    | TRCIDR5      |

Accessible as follows:

- When OSLockStatus() or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
