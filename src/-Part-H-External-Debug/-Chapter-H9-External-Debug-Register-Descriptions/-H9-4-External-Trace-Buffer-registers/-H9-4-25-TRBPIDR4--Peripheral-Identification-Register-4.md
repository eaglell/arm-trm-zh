##### ​H9.4.25
TRBPIDR4, Peripheral Identification Register 4

##### H9.4.25 TRBPIDR4, Peripheral Identification Register 4

The TRBPIDR4 characteristics are:

Purpose  
Provides discovery information about the component.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
TRBPIDR4 is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBPIDR4 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRBPIDR4 is a 32-bit register.

###### Field descriptions

<div id="ext_trbpidr4_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8acdc?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8acdc" />

</div>

<span id="field_ext_trbpidr4_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trbpidr4_fieldset_0_size">SIZE, bits \[7:4\]</span>  
Size of the component.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>SIZE</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0000'</code></p></td>
<td><p>One of the following is true:</p>
<ul>
<li>The component uses a single 4KB block.</li>
<li>The component uses an <span class="small">IMPLEMENTATION DEFINED</span> number of 4KB blocks.</li>
</ul></td>
</tr>
<tr class="even">
<td><p><code>'0001'..'1111'</code></p></td>
<td><p>The component occupies 2<sup><a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-25-TRBPIDR4--Peripheral-Identification-Register-4?lang=en#reg_ext_trbpidr4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-25-TRBPIDR4--Peripheral-Identification-Register-4?lang=en#reg_ext_trbpidr4">TRBPIDR4</a>.SIZE</sup> 4KB blocks.</p></td>
</tr>
</tbody>
</table>

Using this field to indicate the size of the component is deprecated. This field might not correctly indicate the size of the component. Arm recommends that software determine the size of the component from the Unique Component Identifier fields, and other <span class="small">IMPLEMENTATION DEFINED</span> registers in the component.

Access to this field is RO.

<!-- -->

<span id="field_ext_trbpidr4_fieldset_0_des_2">DES_2, bits \[3:0\]</span>  
Designer, JEP106 continuation code.

The JEP106 identification and continuation codes are stored as follows:

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-22-TRBPIDR1--Peripheral-Identification-Register-1?lang=en#reg_ext_trbpidr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-22-TRBPIDR1--Peripheral-Identification-Register-1?lang=en#reg_ext_trbpidr1">TRBPIDR1</a>.DES_0: JEP106 identification code bits\[3:0\].
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-23-TRBPIDR2--Peripheral-Identification-Register-2?lang=en#reg_ext_trbpidr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-23-TRBPIDR2--Peripheral-Identification-Register-2?lang=en#reg_ext_trbpidr2">TRBPIDR2</a>.DES_1: JEP106 identification code bits\[6:4\].
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-25-TRBPIDR4--Peripheral-Identification-Register-4?lang=en#reg_ext_trbpidr4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-25-TRBPIDR4--Peripheral-Identification-Register-4?lang=en#reg_ext_trbpidr4">TRBPIDR4</a>.DES_2: JEP106 continuation code.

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

###### Accessing TRBPIDR4

TRBPIDR4 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| TRBE          | `0xFD0`    | TRBPIDR4     |

Accessible as follows:

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
