##### ​I5.7.7
CNTFRQ, Counter-timer Frequency

##### I5.7.7 CNTFRQ, Counter-timer Frequency

The CNTFRQ characteristics are:

Purpose  
This register is provided so that software can discover the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_frequency" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_frequency">effective frequency</a> of the system counter. The instance of the register in the CNTCTLBase frame must be programmed with this value as part of system initialization. The value of the register is not interpreted by hardware.

<!-- -->

Configuration  
It is <span class="small">IMPLEMENTATION DEFINED</span> whether CNTFRQ is implemented in the Core power domain or in the Debug power domain.

For more information see <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#ceghaiaf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#ceghaiaf">‘Power and reset domains for the system level implementation of the Generic Timer’</a>.

<!-- -->

Attributes  
CNTFRQ is a 32-bit register.

###### Field descriptions

<div id="ext_cntfrq_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad2e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad2e" />

</div>

<span id="field_ext_cntfrq_fieldset_0_clockfreq">ClockFreq, bits \[31:0\]</span>  
Clock frequency. Indicates the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_frequency" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_frequency">effective frequency</a> of the system counter, in Hz.

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing CNTFRQ

CNTFRQ must be implemented as an RW register in the CNTCTLBase frame.

In a system that supports the Realm Management Extension, the instance of the register in the CNTCTLBase frame is accessible as follows:

- For Root accesses, it is <span class="small">IMPLEMENTATION DEFINED</span> whether accesses to the register are permitted or behave as <span class="small">RES0</span>.
- For Realm accesses, this register behaves as <span class="small">RES0</span>.

In a system that recognizes two Security states, the instance of the register in the CNTCTLBase frame is only accessible by Secure accesses.

CNTFRQ can be implemented as a RO register in any implemented CNTBaseN frame, and in the corresponding CNTEL0BaseN frame.

<a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-2-The-CNTBaseN-and-CNTEL0BaseN-frames?lang=en#cegdfjag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-2-The-CNTBaseN-and-CNTEL0BaseN-frames?lang=en#cegdfjag">‘CNTCTLBase status and control fields for the CNTBaseN and CNTEL0BaseN frames’</a> describes the status fields that identify whether a CNTBaseN frame is implemented, and for an implemented frame:

- Whether the CNTBaseN frame has virtual timer capability.
- Whether the corresponding CNTEL0BaseN frame is implemented.
- For an implementation that supports the Realm Management Extension, whether the CNTBaseN frame, and any corresponding CNTEL0BaseN frame, is accessible by Root and Realm accesses.
- For an implementation that recognizes two Security states, whether the CNTBaseN frame, and any corresponding CNTEL0BaseN frame, is accessible by Non-secure accesses. The CNTBaseN frame is always accessible by Secure accesses.

For an implemented CNTBaseN frame:

- CNTFRQ is accessible in that frame, as a RO register, if the value of <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-1-CNTACR-n---Counter-timer-Access-Control-Registers--n---0---7?lang=en#reg_ext_cntacrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-1-CNTACR-n---Counter-timer-Access-Control-Registers--n---0---7?lang=en#reg_ext_cntacrn">CNTACR&lt;n&gt;</a>.RFRQ is 1.
- Otherwise, the CNTFRQ address in that frame is RAZ/WI.

For an implemented CNTEL0BaseN frame:

- CNTFRQ is accessible as a RO register in that frame if both:
  - CNTFRQ is accessible in the corresponding CNTBaseN frame.
  - Either the value of <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-4-CNTEL0ACR--Counter-timer-EL0-Access-Control-Register?lang=en#reg_ext_cntel0acr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-4-CNTEL0ACR--Counter-timer-EL0-Access-Control-Register?lang=en#reg_ext_cntel0acr">CNTEL0ACR</a>.EL0VCTEN is 1 or the value of <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-4-CNTEL0ACR--Counter-timer-EL0-Access-Control-Register?lang=en#reg_ext_cntel0acr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-4-CNTEL0ACR--Counter-timer-EL0-Access-Control-Register?lang=en#reg_ext_cntel0acr">CNTEL0ACR</a>.EL0PCTEN is 1.
- Otherwise, the CNTFRQ address in that frame is RAZ/WI.

CNTFRQ can be accessed through the memory-mapped interfaces:

| **Component** | **Frame** | **Offset** | **Instance** |
|---------------|-----------|------------|--------------|
| Timer         | CNTBaseN  | `0x010`    | CNTFRQ       |

Accesses to this register are RO.

| **Component** | **Frame**   | **Offset** | **Instance** |
|---------------|-------------|------------|--------------|
| Timer         | CNTEL0BaseN | `0x010`    | CNTFRQ       |

Accesses to this register are RO.

| **Component** | **Frame**  | **Offset** | **Instance** |
|---------------|------------|------------|--------------|
| Timer         | CNTCTLBase | `0x000`    | CNTFRQ       |

Accesses to this register are RO.
