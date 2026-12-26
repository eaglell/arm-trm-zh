##### ​H9.3.52
TRCPIDR0, Trace Peripheral Identification Register 0

##### H9.3.52 TRCPIDR0, Trace Peripheral Identification Register 0

The TRCPIDR0 characteristics are:

Purpose  
Provides discovery information about the component.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCPIDR0 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCPIDR0 is a 32-bit register.

###### Field descriptions

<div id="ext_trcpidr0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b47?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b47" />

</div>

<span id="field_ext_trcpidr0_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcpidr0_fieldset_0_part_0">PART_0, bits \[7:0\]</span>  
Part number, which is selected by the designer of the component and stored as follows:

- For a component with a 12-bit part number:
  - <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-53-TRCPIDR1--Trace-Peripheral-Identification-Register-1?lang=en#reg_ext_trcpidr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-53-TRCPIDR1--Trace-Peripheral-Identification-Register-1?lang=en#reg_ext_trcpidr1">TRCPIDR1</a>.PART_1 contains part number bits \[11:8\].
  - <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-52-TRCPIDR0--Trace-Peripheral-Identification-Register-0?lang=en#reg_ext_trcpidr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-52-TRCPIDR0--Trace-Peripheral-Identification-Register-0?lang=en#reg_ext_trcpidr0">TRCPIDR0</a>.PART_0 contains part number bits \[7:0\].
- For a component with a 16-bit part number:
  - <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-53-TRCPIDR1--Trace-Peripheral-Identification-Register-1?lang=en#reg_ext_trcpidr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-53-TRCPIDR1--Trace-Peripheral-Identification-Register-1?lang=en#reg_ext_trcpidr1">TRCPIDR1</a>.PART_1 contains part number bits \[15:12\].
  - <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-52-TRCPIDR0--Trace-Peripheral-Identification-Register-0?lang=en#reg_ext_trcpidr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-52-TRCPIDR0--Trace-Peripheral-Identification-Register-0?lang=en#reg_ext_trcpidr0">TRCPIDR0</a>.PART_0 contains part number bits \[11:4\].
  - <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-54-TRCPIDR2--Trace-Peripheral-Identification-Register-2?lang=en#reg_ext_trcpidr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-54-TRCPIDR2--Trace-Peripheral-Identification-Register-2?lang=en#reg_ext_trcpidr2">TRCPIDR2</a>.REVISION contains part number bits \[3:0\].

When a 12-bit part number is used, <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-54-TRCPIDR2--Trace-Peripheral-Identification-Register-2?lang=en#reg_ext_trcpidr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-54-TRCPIDR2--Trace-Peripheral-Identification-Register-2?lang=en#reg_ext_trcpidr2">TRCPIDR2</a>.REVISION indicates revision information.

The choice of using a 12-bit part number or 16-bit part number is specific to the designer of the component.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

###### Accessing TRCPIDR0

External debugger accesses to this register are unaffected by the OS Lock.

TRCPIDR0 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0xFE0`    | TRCPIDR0     |

Accessible as follows:

- When !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
