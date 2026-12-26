##### ​H9.2.37
EDPIDR0, External Debug Peripheral Identification Register
0

##### H9.2.37 EDPIDR0, External Debug Peripheral Identification Register 0

The EDPIDR0 characteristics are:

Purpose  
Provides information to identify an external debug component.

For more information, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-4-About-the-Peripheral-identification-scheme?lang=en#babdfhah" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-4-About-the-Peripheral-identification-scheme?lang=en#babdfhah">‘About the Peripheral identification scheme’</a>.

<!-- -->

Configuration  
When FEAT_DoPD is implemented, EDPIDR0 is in the Core power domain. Otherwise, EDPIDR0 is in the Debug power domain.

This register is present only when FEAT_ED_PIDR is implemented. Otherwise, direct accesses to EDPIDR0 are <span class="small">RES0</span>.

<!-- -->

Attributes  
EDPIDR0 is a 32-bit register.

###### Field descriptions

<div id="ext_edpidr0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ce6?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ce6" />

</div>

<span id="field_ext_edpidr0_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_edpidr0_fieldset_0_part_0">PART_0, bits \[7:0\]</span>  
Part number, which is selected by the designer of the component and stored as follows:

- For a component with a 12-bit part number:
  - <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-38-EDPIDR1--External-Debug-Peripheral-Identification-Register-1?lang=en#reg_ext_edpidr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-38-EDPIDR1--External-Debug-Peripheral-Identification-Register-1?lang=en#reg_ext_edpidr1">EDPIDR1</a>.PART_1 contains part number bits \[11:8\].
  - <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-37-EDPIDR0--External-Debug-Peripheral-Identification-Register-0?lang=en#reg_ext_edpidr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-37-EDPIDR0--External-Debug-Peripheral-Identification-Register-0?lang=en#reg_ext_edpidr0">EDPIDR0</a>.PART_0 contains part number bits \[7:0\].
- For a component with a 16-bit part number:
  - <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-38-EDPIDR1--External-Debug-Peripheral-Identification-Register-1?lang=en#reg_ext_edpidr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-38-EDPIDR1--External-Debug-Peripheral-Identification-Register-1?lang=en#reg_ext_edpidr1">EDPIDR1</a>.PART_1 contains part number bits \[15:12\].
  - <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-37-EDPIDR0--External-Debug-Peripheral-Identification-Register-0?lang=en#reg_ext_edpidr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-37-EDPIDR0--External-Debug-Peripheral-Identification-Register-0?lang=en#reg_ext_edpidr0">EDPIDR0</a>.PART_0 contains part number bits \[11:4\].
  - <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-39-EDPIDR2--External-Debug-Peripheral-Identification-Register-2?lang=en#reg_ext_edpidr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-39-EDPIDR2--External-Debug-Peripheral-Identification-Register-2?lang=en#reg_ext_edpidr2">EDPIDR2</a>.REVISION contains part number bits \[3:0\].

When a 12-bit part number is used, <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-39-EDPIDR2--External-Debug-Peripheral-Identification-Register-2?lang=en#reg_ext_edpidr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-39-EDPIDR2--External-Debug-Peripheral-Identification-Register-2?lang=en#reg_ext_edpidr2">EDPIDR2</a>.REVISION indicates revision information.

The choice of using a 12-bit part number or 16-bit part number is specific to the designer of the component.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

###### Accessing EDPIDR0

EDPIDR0 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| Debug         | `0xFE0`    | EDPIDR0      |

Accessible as follows:

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
