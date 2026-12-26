##### ​I5.7.15 CNTSR,
Counter Status Register

##### I5.7.15 CNTSR, Counter Status Register

The CNTSR characteristics are:

Purpose  
Provides <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#counter_resolution" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#counter_resolution">counter resolution</a> status information.

<!-- -->

Configuration  
It is <span class="small">IMPLEMENTATION DEFINED</span> whether CNTSR is implemented in the Core power domain or in the Debug power domain.

For more information, see <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#ceghaiaf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#ceghaiaf">‘Power and reset domains for the system level implementation of the Generic Timer’</a>.

<!-- -->

Attributes  
CNTSR is a 32-bit register.

###### Field descriptions

<div id="ext_cntsr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89fee?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89fee" />

</div>

<span id="field_ext_cntsr_fieldset_0_reserved">Bits \[31:18\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_cntsr_fieldset_0_fcack">FCACK, bits \[17:8\]</span>  
Frequency Change Acknowledge. Indicates the currently selected entry in the Frequency modes table, see <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-1-Control-of-counter-resolution-and-increment?lang=en#babcdibi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-1-Control-of-counter-resolution-and-increment?lang=en#babcdibi">‘The Frequency modes table’</a>.

The reset behavior of this field is:

- On a Timer reset, this field resets to the expression `0x000000`.

<!-- -->

<span id="field_ext_CNTSR_fieldset_0_Reserved">Bits \[7:2\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_cntsr_fieldset_0_dbgh">DBGH, bit \[1\]</span>  
Indicates whether the counter is halted because the Halt-on-debug signal is asserted:

| **DBGH** | **Meaning**            |
|----------|------------------------|
| `'0'`    | Counter is not halted. |
| `'1'`    | Counter is halted.     |

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

Bit \[0\]  
Reserved, <span class="small">RES0</span>.

###### Accessing CNTSR

In a system that supports the Realm Management Extension, the CNTControlBase frame, which includes this register, is implemented only in the Root physical address space.

In a system that supports Secure and Non-secure physical address spaces, the CNTControlBase frame, which includes this register, is implemented only in the Secure physical address space.

CNTSR can be accessed through the memory-mapped interfaces:

| **Component** | **Frame**      | **Offset** | **Instance** |
|---------------|----------------|------------|--------------|
| Timer         | CNTControlBase | `0x004`    | CNTSR        |

Accesses to this register are RO.
