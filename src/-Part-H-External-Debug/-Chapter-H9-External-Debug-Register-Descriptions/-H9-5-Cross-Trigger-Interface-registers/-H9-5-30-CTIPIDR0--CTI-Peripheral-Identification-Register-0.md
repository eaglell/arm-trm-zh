##### ​H9.5.30
CTIPIDR0, CTI Peripheral Identification Register 0

##### H9.5.30 CTIPIDR0, CTI Peripheral Identification Register 0

The CTIPIDR0 characteristics are:

Purpose  
Provides information to identify a CTI component.

For more information, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-4-About-the-Peripheral-identification-scheme?lang=en#babdfhah" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-4-About-the-Peripheral-identification-scheme?lang=en#babdfhah">‘About the Peripheral identification scheme’</a>.

<!-- -->

Configuration  
CTIPIDR0 is in the Debug power domain.

This register is present only when FEAT_CTI_PIDR is implemented. Otherwise, direct accesses to CTIPIDR0 are <span class="small">RES0</span>.

<!-- -->

Attributes  
CTIPIDR0 is a 32-bit register.

###### Field descriptions

<div id="ext_ctipidr0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aee1?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aee1" />

</div>

<span id="field_ext_ctipidr0_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_ctipidr0_fieldset_0_part_0">PART_0, bits \[7:0\]</span>  
Part number, which is selected by the designer of the component and stored as follows:

- For a component with a 12-bit part number:
  - <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-31-CTIPIDR1--CTI-Peripheral-Identification-Register-1?lang=en#reg_ext_ctipidr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-31-CTIPIDR1--CTI-Peripheral-Identification-Register-1?lang=en#reg_ext_ctipidr1">CTIPIDR1</a>.PART_1 contains part number bits \[11:8\].
  - <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-30-CTIPIDR0--CTI-Peripheral-Identification-Register-0?lang=en#reg_ext_ctipidr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-30-CTIPIDR0--CTI-Peripheral-Identification-Register-0?lang=en#reg_ext_ctipidr0">CTIPIDR0</a>.PART_0 contains part number bits \[7:0\].
- For a component with a 16-bit part number:
  - <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-31-CTIPIDR1--CTI-Peripheral-Identification-Register-1?lang=en#reg_ext_ctipidr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-31-CTIPIDR1--CTI-Peripheral-Identification-Register-1?lang=en#reg_ext_ctipidr1">CTIPIDR1</a>.PART_1 contains part number bits \[15:12\].
  - <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-30-CTIPIDR0--CTI-Peripheral-Identification-Register-0?lang=en#reg_ext_ctipidr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-30-CTIPIDR0--CTI-Peripheral-Identification-Register-0?lang=en#reg_ext_ctipidr0">CTIPIDR0</a>.PART_0 contains part number bits \[11:4\].
  - <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-32-CTIPIDR2--CTI-Peripheral-Identification-Register-2?lang=en#reg_ext_ctipidr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-32-CTIPIDR2--CTI-Peripheral-Identification-Register-2?lang=en#reg_ext_ctipidr2">CTIPIDR2</a>.REVISION contains part number bits \[3:0\].

When a 12-bit part number is used, <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-32-CTIPIDR2--CTI-Peripheral-Identification-Register-2?lang=en#reg_ext_ctipidr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-32-CTIPIDR2--CTI-Peripheral-Identification-Register-2?lang=en#reg_ext_ctipidr2">CTIPIDR2</a>.REVISION indicates revision information.

The choice of using a 12-bit part number or 16-bit part number is specific to the designer of the component.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

###### Accessing CTIPIDR0

CTIPIDR0 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| CTI           | `0xFE0`    | CTIPIDR0     |

Accesses to this register are RO.
