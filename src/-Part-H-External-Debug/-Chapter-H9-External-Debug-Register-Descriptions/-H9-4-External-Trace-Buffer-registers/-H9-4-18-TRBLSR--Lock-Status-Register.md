##### ​H9.4.18
TRBLSR, Lock Status Register

##### H9.4.18 TRBLSR, Lock Status Register

The TRBLSR characteristics are:

Purpose  
Indicates the Software Lock is not implemented.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
TRBLSR is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBLSR are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRBLSR is a 32-bit register.

###### Field descriptions

<div id="ext_trblsr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a9b9?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a9b9" />

</div>

<span id="field_ext_trblsr_fieldset_0_reserved">Bits \[31:3\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_TRBLSR_fieldset_0_Reserved">Bit \[2\]</span>  
Reserved, RAZ.

Not thirty-two bit. Describes the size of the <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-16-TRBLAR--Lock-Access-Register?lang=en#reg_ext_trblar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-16-TRBLAR--Lock-Access-Register?lang=en#reg_ext_trblar">TRBLAR</a> register.

This field reads-as-zero.

<!-- -->

Bit \[1\]  
Reserved, RAZ.

<!-- -->

<span id="field_ext_trblsr_fieldset_0_sli">SLI, bit \[0\]</span>  
Indicates the Software Lock is not implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SLI** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Software Lock is not implemented. Writes to the <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-16-TRBLAR--Lock-Access-Register?lang=en#reg_ext_trblar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-16-TRBLAR--Lock-Access-Register?lang=en#reg_ext_trblar">TRBLAR</a> are ignored. |
| `'1'`   | Software Lock is implemented.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |

Access to this field is RAZ/WI.

###### Accessing TRBLSR

TRBLSR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| TRBE          | `0xFB4`    | TRBLSR       |

Accessible as follows:

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
