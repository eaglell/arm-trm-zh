##### ​H9.2.51 EDWAR,
External Debug Watchpoint Address Register

##### H9.2.51 EDWAR, External Debug Watchpoint Address Register

The EDWAR characteristics are:

Purpose  
Returns the virtual data address being accessed when a Watchpoint Debug Event was triggered.

<!-- -->

Configuration  
EDWAR is in the Core power domain.

The value of this register is <span class="small">UNKNOWN</span> if the PE is in Non-debug state, or if <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr">EDSCR</a>.STATUS is not `'101011'`.

<!-- -->

Attributes  
EDWAR is a 64-bit register.

###### Field descriptions

<div id="ext_edwar_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed899c2?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed899c2" />

</div>

<span id="field_ext_edwar_fieldset_0_addr">ADDR, bits \[63:0\]</span>  
Watchpoint address. The data virtual address being accessed when a Watchpoint Debug Event was triggered and caused entry to Debug state. This address must be within a naturally-aligned block of memory of power-of-two size no larger than the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-40-DC-ZVA--Data-Cache-Zero-by-VA?lang=en#reg_aarch64_dc_zva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-40-DC-ZVA--Data-Cache-Zero-by-VA?lang=en#reg_aarch64_dc_zva">DC ZVA</a> block size.

The value of this register is <span class="small">UNKNOWN</span> if the PE is in Non-debug state, or if Debug state was entered other than for a Watchpoint debug event.

The value of EDWAR\[63:32\] is <span class="small">UNKNOWN</span> if Debug state was entered for a Watchpoint debug event taken from AArch32 state.

The EDWAR is subject to the same alignment rules as the reporting of a watchpointed address in the FAR. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-9-Watchpoint-exceptions/-D2-9-8-Exception-syndrome-information--fault-address-information--and-preferred-return-address?lang=en#bcgcfdcg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-9-Watchpoint-exceptions/-D2-9-8-Exception-syndrome-information--fault-address-information--and-preferred-return-address?lang=en#bcgcfdcg">‘Exception syndrome information and preferred return address’</a>.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing EDWAR

EDWAR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| Debug         | `0x030`    | EDWAR        |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
