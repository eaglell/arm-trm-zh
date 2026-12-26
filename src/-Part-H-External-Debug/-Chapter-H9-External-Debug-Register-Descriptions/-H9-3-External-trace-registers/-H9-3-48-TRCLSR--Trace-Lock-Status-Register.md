##### ​H9.3.48
TRCLSR, Trace Lock Status Register

##### H9.3.48 TRCLSR, Trace Lock Status Register

The TRCLSR characteristics are:

Purpose  
Indicates whether the Software Lock is implemented, and the current status of the Software Lock.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCLSR are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCLSR is a 32-bit register.

###### Field descriptions

<div id="ext_trclsr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f11?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f11" />

</div>

<span id="field_ext_trclsr_fieldset_0_reserved">Bits \[31:3\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trclsr_fieldset_0_ntt">nTT, bit \[2\]</span>  
Software lock size.

Reads as `'0'`.

Access to this field is RO.

<!-- -->

<span id="field_ext_trclsr_fieldset_0_slk">SLK, bit \[1\]</span>  
The current Software Lock status.

| **SLK** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Software Lock is unlocked.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `'1'`   | Software Lock is locked. Writes to the other registers in this component, except for the <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-47-TRCLAR--Trace-Lock-Access-Register?lang=en#reg_ext_trclar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-47-TRCLAR--Trace-Lock-Access-Register?lang=en#reg_ext_trclar">TRCLAR</a>, are ignored. |

When FEAT_ETE is implemented, the only permitted value is 0.

<!-- -->

<span id="field_ext_trclsr_fieldset_0_sli">SLI, bit \[0\]</span>  
Indicates whether the Software Lock is implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SLI** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Software Lock is not implemented. Writes to the <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-47-TRCLAR--Trace-Lock-Access-Register?lang=en#reg_ext_trclar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-47-TRCLAR--Trace-Lock-Access-Register?lang=en#reg_ext_trclar">TRCLAR</a> are ignored. |
| `'1'`   | Software Lock is implemented.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |

When FEAT_ETE is implemented, the only permitted value is 0.

Access to this field is RO.

###### Accessing TRCLSR

External debugger accesses to this register are unaffected by the OS Lock.

TRCLSR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0xFB4`    | TRCLSR       |

Accessible as follows:

- When !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
