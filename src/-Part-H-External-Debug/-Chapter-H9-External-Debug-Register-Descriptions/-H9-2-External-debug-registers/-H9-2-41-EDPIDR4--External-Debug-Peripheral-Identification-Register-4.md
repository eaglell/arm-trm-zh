##### ​H9.2.41
EDPIDR4, External Debug Peripheral Identification Register
4

##### H9.2.41 EDPIDR4, External Debug Peripheral Identification Register 4

The EDPIDR4 characteristics are:

Purpose  
Provides information to identify an external debug component.

For more information, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-4-About-the-Peripheral-identification-scheme?lang=en#babdfhah" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K5-Recommended-External-Debug-Interface/-K5-4-Management-registers-and-CoreSight-compliance/-K5-4-4-About-the-Peripheral-identification-scheme?lang=en#babdfhah">‘About the Peripheral identification scheme’</a>.

<!-- -->

Configuration  
When FEAT_DoPD is implemented, EDPIDR4 is in the Core power domain. Otherwise, EDPIDR4 is in the Debug power domain.

This register is present only when FEAT_ED_PIDR is implemented. Otherwise, direct accesses to EDPIDR4 are <span class="small">RES0</span>.

<!-- -->

Attributes  
EDPIDR4 is a 32-bit register.

###### Field descriptions

<div id="ext_edpidr4_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac83?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac83" />

</div>

<span id="field_ext_edpidr4_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_edpidr4_fieldset_0_size">SIZE, bits \[7:4\]</span>  
Size of the component. Log<sub>2</sub> of the number of 4KB pages from the start of the component to the end of the component ID registers.

Reads as `'0000'`.

Access to this field is RO.

<!-- -->

<span id="field_ext_edpidr4_fieldset_0_des_2">DES_2, bits \[3:0\]</span>  
Designer, JEP106 continuation code.

The JEP106 identification and continuation codes are stored as follows:

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-38-EDPIDR1--External-Debug-Peripheral-Identification-Register-1?lang=en#reg_ext_edpidr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-38-EDPIDR1--External-Debug-Peripheral-Identification-Register-1?lang=en#reg_ext_edpidr1">EDPIDR1</a>.DES_0: JEP106 identification code bits\[3:0\].
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-39-EDPIDR2--External-Debug-Peripheral-Identification-Register-2?lang=en#reg_ext_edpidr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-39-EDPIDR2--External-Debug-Peripheral-Identification-Register-2?lang=en#reg_ext_edpidr2">EDPIDR2</a>.DES_1: JEP106 identification code bits\[6:4\].
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-41-EDPIDR4--External-Debug-Peripheral-Identification-Register-4?lang=en#reg_ext_edpidr4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-41-EDPIDR4--External-Debug-Peripheral-Identification-Register-4?lang=en#reg_ext_edpidr4">EDPIDR4</a>.DES_2: JEP106 continuation code.

These codes indicate the designer of the component and not the implementer, except where the two are the same. To obtain a number, or to see the assignment of these codes, contact JEDEC http://www.jedec.org.

A JEP106 identification and continuation code takes the following form:

- A sequence of zero or more numbers, all having the value `0x7F`.
- A following 8-bit number, that is not `0x7F`, and where bit\[7\] is an odd parity bit.

The parity bit in the JEP106 identification code is not included.

> #### Note
>
> For example, Arm Limited is assigned the code `0x7F` `0x7F` `0x7F` `0x7F` `0x3B`.
>
> - The continuation code is the number of times `0x7F` appears before the final number. For example, a component designed by Arm Limited has the code `0x4`.
> - The identification code is bits\[6:0\] of the final number. For example, a component designed by Arm Limited has the code `0x3B`.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

###### Accessing EDPIDR4

EDPIDR4 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| Debug         | `0xFD0`    | EDPIDR4      |

Accessible as follows:

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
