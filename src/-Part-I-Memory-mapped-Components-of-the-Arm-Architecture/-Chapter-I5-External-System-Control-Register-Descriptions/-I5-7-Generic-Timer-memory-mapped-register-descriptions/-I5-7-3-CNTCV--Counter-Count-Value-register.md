##### ​I5.7.3 CNTCV,
Counter Count Value register

##### I5.7.3 CNTCV, Counter Count Value register

The CNTCV characteristics are:

Purpose  
Indicates the current count value.

<!-- -->

Configuration  
It is <span class="small">IMPLEMENTATION DEFINED</span> whether CNTCV is implemented in the Core power domain or in the Debug power domain.

For more information, see <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#ceghaiaf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#ceghaiaf">‘Power and reset domains for the system level implementation of the Generic Timer’</a>.

<!-- -->

Attributes  
CNTCV is a 64-bit register.

###### Field descriptions

<div id="ext_cntcv_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8abcb?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8abcb" />

</div>

<span id="field_ext_cntcv_fieldset_0_countvalue">CountValue, bits \[63:0\]</span>  
Indicates the counter value.

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing CNTCV

| Frame          | Accessibility |
|----------------|---------------|
| CNTControlBase | RW            |
| CNTReadBase    | RO            |

A write to CNTCV must be visible in the <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-13-CNTPCT--Counter-timer-Physical-Count?lang=en#reg_ext_cntpct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-13-CNTPCT--Counter-timer-Physical-Count?lang=en#reg_ext_cntpct">CNTPCT</a> register of each running processor in a finite time.

For the instance of the register in the CNTControlBase frame:

- In a system that supports the Realm Management Extension, this register is implemented only in the Root physical address space.
- In a system that supports Secure and Non-secure physical address spaces, this register is implemented only in the Secure physical address space.
- If the counter is enabled, the effect of writing to the register is <span class="small">UNKNOWN</span>.

For the instance of the register in the CNTReadBase frame, this register is accessible in all physical address spaces.

In an implementation that supports 64-bit atomic memory accesses, this register must be accessible using a 64-bit atomic access.

CNTCV can be accessed through the memory-mapped interfaces:

| **Component** | **Frame**      | **Offset** | **Instance** | **Range** |
|---------------|----------------|------------|--------------|-----------|
| Timer         | CNTControlBase | `0x008`    | CNTCV        | 63:0      |

Accesses to this register are RW.

| **Component** | **Frame**   | **Offset** | **Instance** | **Range** |
|---------------|-------------|------------|--------------|-----------|
| Timer         | CNTReadBase | `0x000`    | CNTCV        | 63:0      |

Accesses to this register are RO.
