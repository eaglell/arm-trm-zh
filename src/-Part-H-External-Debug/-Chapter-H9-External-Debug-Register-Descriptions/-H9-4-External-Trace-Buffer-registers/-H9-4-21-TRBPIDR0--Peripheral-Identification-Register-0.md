##### ​H9.4.21
TRBPIDR0, Peripheral Identification Register 0

##### H9.4.21 TRBPIDR0, Peripheral Identification Register 0

The TRBPIDR0 characteristics are:

Purpose  
Provides discovery information about the component.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
TRBPIDR0 is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBPIDR0 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRBPIDR0 is a 32-bit register.

###### Field descriptions

<div id="ext_trbpidr0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b0dc?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b0dc" />

</div>

<span id="field_ext_trbpidr0_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trbpidr0_fieldset_0_part_0">PART_0, bits \[7:0\]</span>  
Part number, which is selected by the designer of the component and stored as follows:

- For a component with a 12-bit part number:
  - <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-22-TRBPIDR1--Peripheral-Identification-Register-1?lang=en#reg_ext_trbpidr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-22-TRBPIDR1--Peripheral-Identification-Register-1?lang=en#reg_ext_trbpidr1">TRBPIDR1</a>.PART_1 contains part number bits \[11:8\].
  - <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-21-TRBPIDR0--Peripheral-Identification-Register-0?lang=en#reg_ext_trbpidr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-21-TRBPIDR0--Peripheral-Identification-Register-0?lang=en#reg_ext_trbpidr0">TRBPIDR0</a>.PART_0 contains part number bits \[7:0\].
- For a component with a 16-bit part number:
  - <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-22-TRBPIDR1--Peripheral-Identification-Register-1?lang=en#reg_ext_trbpidr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-22-TRBPIDR1--Peripheral-Identification-Register-1?lang=en#reg_ext_trbpidr1">TRBPIDR1</a>.PART_1 contains part number bits \[15:12\].
  - <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-21-TRBPIDR0--Peripheral-Identification-Register-0?lang=en#reg_ext_trbpidr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-21-TRBPIDR0--Peripheral-Identification-Register-0?lang=en#reg_ext_trbpidr0">TRBPIDR0</a>.PART_0 contains part number bits \[11:4\].
  - <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-23-TRBPIDR2--Peripheral-Identification-Register-2?lang=en#reg_ext_trbpidr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-23-TRBPIDR2--Peripheral-Identification-Register-2?lang=en#reg_ext_trbpidr2">TRBPIDR2</a>.REVISION contains part number bits \[3:0\].

When a 12-bit part number is used, <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-23-TRBPIDR2--Peripheral-Identification-Register-2?lang=en#reg_ext_trbpidr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-23-TRBPIDR2--Peripheral-Identification-Register-2?lang=en#reg_ext_trbpidr2">TRBPIDR2</a>.REVISION indicates revision information.

The choice of using a 12-bit part number or 16-bit part number is specific to the designer of the component.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

###### Accessing TRBPIDR0

TRBPIDR0 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| TRBE          | `0xFE0`    | TRBPIDR0     |

Accessible as follows:

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
