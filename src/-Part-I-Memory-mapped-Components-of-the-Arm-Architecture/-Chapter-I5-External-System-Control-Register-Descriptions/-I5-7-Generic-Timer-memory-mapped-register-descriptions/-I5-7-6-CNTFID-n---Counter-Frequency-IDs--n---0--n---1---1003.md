##### ​I5.7.6
CNTFID<n>, Counter Frequency IDs, n > 0, n = 1 -
1003

##### I5.7.6 CNTFID\<n\>, Counter Frequency IDs, n \> 0, n = 1 - 1003

The CNTFID\<n\> characteristics are:

Purpose  
Indicates alternative system counter frequencies.

<!-- -->

Configuration  
It is <span class="small">IMPLEMENTATION DEFINED</span> whether CNTFID\<n\> is implemented in the Core power domain or in the Debug power domain.

For more information, see <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#ceghaiaf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#ceghaiaf">‘Power and reset domains for the system level implementation of the Generic Timer’</a>.

The possible frequencies for the system counter are stored in the Frequency modes table as 32-bit words starting with the base frequency, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-5-CNTFID0--Counter-Frequency-ID?lang=en#reg_ext_cntfid0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-5-CNTFID0--Counter-Frequency-ID?lang=en#reg_ext_cntfid0">CNTFID0</a>, see <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-1-Control-of-counter-resolution-and-increment?lang=en#babcdibi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-1-Control-of-counter-resolution-and-increment?lang=en#babcdibi">‘The Frequency modes table’</a>.

The number of CNTFID\<n\> registers is <span class="small">IMPLEMENTATION DEFINED</span>, and the only required CNTFID\<n\> register is <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-5-CNTFID0--Counter-Frequency-ID?lang=en#reg_ext_cntfid0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-5-CNTFID0--Counter-Frequency-ID?lang=en#reg_ext_cntfid0">CNTFID0</a>.

The final entry in the Frequency modes table must be followed by a 32-bit word of zero value, to mark the end of the table.

The architecture can support up to 1004 entries in the Frequency modes table, including the zero-word end marker, and the number of entries is <span class="small">IMPLEMENTATION DEFINED</span> up to this limit. For an implementation that includes registers in the <span class="small">IMPLEMENTATION DEFINED</span> register space `0x0C0`-`0x0FC`, the maximum number of entries in the Frequency modes table is 40, including the zero-word end marker.

Typically, the Frequency modes table will be in read-only memory. However, a system implementation might use read/write memory for the table, and initialize the table entries as part of its start-up sequence.

If the Frequency modes table is in read/write memory, Arm strongly recommends that the table is not updated once the system is running.

<!-- -->

Attributes  
CNTFID\<n\> is a 32-bit register.

###### Field descriptions

<div id="ext_cntfidn_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aad9?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aad9" />

</div>

<span id="field_ext_cntfidn_fieldset_0_frequency">Frequency, bits \[31:0\]</span>  
A system counter frequency, in Hz. Must be an exact divisor of the base frequency. Arm strongly recommends that all frequency values in the Frequency modes table are integer power-of-two divisors of the base frequency.

When the system timer is operating at a lower frequency than the base frequency, the increment applied at each counter update is increased by the ratio of the base frequency and the selected frequency.

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing CNTFID\<n\>

It is <span class="small">IMPLEMENTATION DEFINED</span> whether this register is RO or RW

In a system that supports the Realm Management Extension, the CNTControlBase frame, which includes these registers, is implemented only in the Root physical address space.

In a system that supports Secure and Non-secure physical address spaces, the CNTControlBase frame, which includes these registers, is implemented only in the Secure physical address space.

CNTFID\<n\> can be accessed through the memory-mapped interfaces:

| **Component** | **Frame**      | **Offset**         | **Instance** |
|---------------|----------------|--------------------|--------------|
| Timer         | CNTControlBase | `0x020` + (4 \* n) | CNTFID\<n\>  |

Accesses to this register are <span class="small">IMPLEMENTATION DEFINED</span>.
