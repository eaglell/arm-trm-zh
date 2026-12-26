##### ​I5.7.14
CNTSCR, Counter Scale Register

##### I5.7.14 CNTSCR, Counter Scale Register

The CNTSCR characteristics are:

Purpose  
Enables the counter, controls the counter <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_frequency" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_frequency">effective frequency</a> setting, and controls counter behavior during debug.

<!-- -->

Configuration  
It is <span class="small">IMPLEMENTATION DEFINED</span> whether CNTSCR is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_CNTSC is implemented. Otherwise, direct accesses to CNTSCR are <span class="small">RES0</span>.

For more information, see <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#ceghaiaf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#ceghaiaf">‘Power and reset domains for the system level implementation of the Generic Timer’</a>.

<!-- -->

Attributes  
CNTSCR is a 32-bit register.

###### Field descriptions

<div id="ext_cntscr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed897d3?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed897d3" />

</div>

<span id="field_ext_cntscr_fieldset_0_scaleval">ScaleVal, bits \[31:0\]</span>  
Scale Value

When counter scaling is disabled, there is an average amount added to the counter value at each increment of the counter.

When counter scaling is enabled, ScaleVal is a multiplier of that average amount added to the counter value at each increment of the counter, resulting in a modified effective frequency.

The actual rate of update of the counter value is determined by the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#counter_resolution" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#counter_resolution">counter resolution</a>.

As an example of counter scaling, the counter might have a counter resolution of 125MHz and can be configured to give an effective frequency in the following ways:

- When counter scaling is disabled, the counter increments by 2 at each update at that counter resolution, giving an effective frequency of 250MHz.
- When counter scaling is enabled with a scaling factor of 4.0, the counter increments by 8.0 at each update at that counter resolution, giving a desired effective frequency of 1GHz.

ScaleVal is expressed as an unsigned fixed point number with an 8-bit integer value and a 24-bit fractional value.

CNTSCR.ScaleVal can only be changed when <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-2-CNTCR--Counter-Control-Register?lang=en#reg_ext_cntcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-2-CNTCR--Counter-Control-Register?lang=en#reg_ext_cntcr">CNTCR</a>.EN == 0. If the value of this field is changed when <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-2-CNTCR--Counter-Control-Register?lang=en#reg_ext_cntcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-2-CNTCR--Counter-Control-Register?lang=en#reg_ext_cntcr">CNTCR</a>.EN == 1:

- The counter value becomes <span class="small">UNKNOWN</span>.
- The counter value remains <span class="small">UNKNOWN</span> on future ticks of the clock.

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing CNTSCR

In a system that supports the Realm Management Extension, the CNTControlBase frame, which includes this register, is implemented only in the Root physical address space.

In a system that supports Secure and Non-secure physical address spaces, the CNTControlBase frame, which includes this register, is implemented only in the Secure physical address space.

CNTSCR can be accessed through the memory-mapped interfaces:

| **Component** | **Frame**      | **Offset** | **Instance** |
|---------------|----------------|------------|--------------|
| Timer         | CNTControlBase | `0x10`     | CNTSCR       |

Accesses to this register are RW.
