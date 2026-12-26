##### ​H9.3.29
TRCIDR0, Trace ID Register 0

##### H9.3.29 TRCIDR0, Trace ID Register 0

The TRCIDR0 characteristics are:

Purpose  
Returns the tracing capabilities of the trace unit.

<!-- -->

Configuration  
External register TRCIDR0 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-31-TRCIDR0--Trace-ID-Register-0?lang=en#reg_aarch64_trcidr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-31-TRCIDR0--Trace-ID-Register-0?lang=en#reg_aarch64_trcidr0">TRCIDR0[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCIDR0 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCIDR0 is a 32-bit register.

###### Field descriptions

<div id="ext_trcidr0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a505?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a505" />

</div>

<span id="field_ext_trcidr0_fieldset_0_reserved">Bits \[31:30\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcidr0_fieldset_0_commopt">COMMOPT, bit \[29\]</span>  
Indicates the contents and encodings of Cycle count packets.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **COMMOPT** | **Meaning**    |
|-------------|----------------|
| `'0'`       | Commit mode 0. |
| `'1'`       | Commit mode 1. |

The Commit mode defines the contents and encodings of Cycle Count packets, in particular how Commit elements are indicated by these packets. See the descriptions of these packets for more details.

Accessing this field has the following behavior:

- Access to this field is RAO/WI if all of the following are true:
  - TRCIDR0.TRCCCI == `'1'`.
  - UInt(TRCIDR8.MAXSPEC) == `0x0`.
- When TRCIDR0.TRCCCI == `'0'`, access to this field is RAZ/WI.
- Otherwise, access to this field is RO.

<!-- -->

<span id="field_ext_trcidr0_fieldset_0_tssize">TSSIZE, bits \[28:24\]</span>  
Indicates that the trace unit implements Global timestamping and the size of the timestamp value.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TSSIZE** | **Meaning**                                                    |
|------------|----------------------------------------------------------------|
| `'00000'`  | Global timestamping not implemented.                           |
| `'01000'`  | Global timestamping implemented with a 64-bit timestamp value. |

All other values are reserved.

When FEAT_ETE is implemented, the only permitted value is `'01000'`.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr0_fieldset_0_tsmark">TSMARK, bit \[23\]</span>  
Indicates whether Timestamp Marker elements are generated.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TSMARK** | **Meaning**                                  |
|------------|----------------------------------------------|
| `'0'`      | Timestamp Marker elements are not generated. |
| `'1'`      | Timestamp Marker elements are generated.     |

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr0_fieldset_0_ite">ITE, bit \[22\]</span>  
Indicates whether Instrumentation Trace is implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **ITE** | **Meaning**                            |
|---------|----------------------------------------|
| `'0'`   | Instrumentation Trace not implemented. |
| `'1'`   | Instrumentation Trace implemented.     |

This field has the value 1 if FEAT_ITE is implemented.

Access to this field is RO.

<!-- -->

<span id="field_ext_TRCIDR0_fieldset_0_Reserved">Bits \[21:18\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trcidr0_fieldset_0_trcexdata">TRCEXDATA, bit \[17\]</span>  
<span id="field_ext_trcidr0_fieldset_0_trcexdata_trcexdata">When TRCIDR0.TRCDATA != `'00'`:</span>  
Indicates if the trace unit implements tracing of data transfers for exceptions and exception returns. Data tracing is not implemented in ETE and this field is reserved for other trace architectures. Allocated in other trace architectures.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TRCEXDATA** | **Meaning**                                                                     |
|---------------|---------------------------------------------------------------------------------|
| `'0'`         | Tracing of data transfers for exceptions and exception returns not implemented. |
| `'1'`         | Tracing of data transfers for exceptions and exception returns implemented.     |

Access to this field is RO.

<span id="field_ext_trcidr0_fieldset_0_trcexdata_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcidr0_fieldset_0_qsupp">QSUPP, bits \[16:15\]</span>  
Indicates that the trace unit implements Q element support.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>QSUPP</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'00'</code></p></td>
<td><p>Q element support is not implemented.</p></td>
</tr>
<tr class="even">
<td><p><code>'01'</code></p></td>
<td><p>Q element support is implemented, and only supports Q elements with instruction counts.</p></td>
</tr>
<tr class="odd">
<td><p><code>'10'</code></p></td>
<td><p>Q element support is implemented, and only supports Q elements without instruction counts.</p></td>
</tr>
<tr class="even">
<td><p><code>'11'</code></p></td>
<td><p>Q element support is implemented, and supports:</p>
<ul>
<li>Q elements with instruction counts.</li>
<li>Q elements without instruction counts.</li>
</ul></td>
</tr>
</tbody>
</table>

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr0_fieldset_0_qfilt">QFILT, bit \[14\]</span>  
Indicates if the trace unit implements Q element filtering.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **QFILT** | **Meaning**                             |
|-----------|-----------------------------------------|
| `'0'`     | Q element filtering is not implemented. |
| `'1'`     | Q element filtering is implemented.     |

If TRCIDR0.QSUPP == `'00'` then this field is 0.

Access to this field is RO.

<!-- -->

<span id="fieldset_ext_trcidr0_fieldset_0_condtype">CONDTYPE, bits \[13:12\]</span>  
<span id="field_ext_trcidr0_fieldset_0_condtype_condtype">When TRCIDR0.TRCCOND == `'1'`:</span>  
Indicates how conditional instructions are traced. Conditional instruction tracing is not implemented in ETE and this field is reserved for other trace architectures. Allocated in other trace architectures.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **CONDTYPE** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|--------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'00'`       | Conditional instructions are traced with an indication of whether they pass or fail their condition code check.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `'01'`       | Conditional instructions are traced with an indication of the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-8-APSR--Application-Program-Status-Register?lang=en#reg_aarch32_apsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-8-APSR--Application-Program-Status-Register?lang=en#reg_aarch32_apsr">APSR</a> condition flags. |

All other values are reserved.

Access to this field is RO.

<span id="field_ext_trcidr0_fieldset_0_condtype_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trcidr0_fieldset_0_numevent">NUMEVENT, bits \[11:10\]</span>  
<span id="field_ext_trcidr0_fieldset_0_numevent_numevent">When TRCIDR4.NUMRSPAIR == `'0000'`:</span>  
Indicates the number of ETEEvents implemented.

| **NUMEVENT** | **Meaning**                          |
|--------------|--------------------------------------|
| `'00'`       | The trace unit supports 0 ETEEvents. |

All other values are reserved.

Access to this field is RO.

<span id="field_ext_TRCIDR0_fieldset_0_NUMEVENT_NUMEVENT">When TRCIDR4.NUMRSPAIR != `'0000'`:</span>  
Indicates the number of ETEEvents implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **NUMEVENT** | **Meaning**                          |
|--------------|--------------------------------------|
| `'00'`       | The trace unit supports 1 ETEEvent.  |
| `'01'`       | The trace unit supports 2 ETEEvents. |
| `'10'`       | The trace unit supports 3 ETEEvents. |
| `'11'`       | The trace unit supports 4 ETEEvents. |

Access to this field is RO.

<span id="field_ext_trcidr0_fieldset_0_numevent_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcidr0_fieldset_0_retstack">RETSTACK, bit \[9\]</span>  
Indicates if the trace unit supports the return stack.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **RETSTACK** | **Meaning**                   |
|--------------|-------------------------------|
| `'0'`        | Return stack not implemented. |
| `'1'`        | Return stack implemented.     |

Access to this field is RO.

<!-- -->

Bit \[8\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcidr0_fieldset_0_trccci">TRCCCI, bit \[7\]</span>  
Indicates if the trace unit implements cycle counting.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TRCCCI** | **Meaning**                     |
|------------|---------------------------------|
| `'0'`      | Cycle counting not implemented. |
| `'1'`      | Cycle counting implemented.     |

When FEAT_ETE is implemented, the only permitted value is 1.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr0_fieldset_0_trccond">TRCCOND, bit \[6\]</span>  
Indicates if the trace unit implements conditional instruction tracing. Conditional instruction tracing is not implemented in ETE and this field is reserved for other trace architectures.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TRCCOND** | **Meaning**                                      |
|-------------|--------------------------------------------------|
| `'0'`       | Conditional instruction tracing not implemented. |
| `'1'`       | Conditional instruction tracing implemented.     |

When FEAT_ETE is implemented, the only permitted value is 0.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr0_fieldset_0_trcbb">TRCBB, bit \[5\]</span>  
Indicates if the trace unit implements branch broadcasting.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TRCBB** | **Meaning**                          |
|-----------|--------------------------------------|
| `'0'`     | Branch broadcasting not implemented. |
| `'1'`     | Branch broadcasting implemented.     |

When FEAT_ETE is implemented, the only permitted value is 1.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr0_fieldset_0_trcdata">TRCDATA, bits \[4:3\]</span>  
Indicates if the trace unit implements data tracing. Data tracing is not implemented in ETE and this field is reserved for other trace architectures.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TRCDATA** | **Meaning**                   |
|-------------|-------------------------------|
| `'00'`      | Data tracing not implemented. |
| `'11'`      | Data tracing implemented.     |

All other values are reserved.

When FEAT_ETE is implemented, the only permitted value is `'00'`.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr0_fieldset_0_instp0">INSTP0, bits \[2:1\]</span>  
Indicates if load and store instructions are P0 instructions. Load and store instructions as P0 instructions is not implemented in ETE and this field is reserved for other trace architectures.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **INSTP0** | **Meaning**                                          |
|------------|------------------------------------------------------|
| `'00'`     | Load and store instructions are not P0 instructions. |
| `'11'`     | Load and store instructions are P0 instructions.     |

All other values are reserved.

When FEAT_ETE is implemented, the only permitted value is `'00'`.

Access to this field is RO.

<!-- -->

Bit \[0\]  
Reserved, <span class="small">RES1</span>.

###### Accessing TRCIDR0

TRCIDR0 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x1E0`    | TRCIDR0      |

Accessible as follows:

- When OSLockStatus() or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
