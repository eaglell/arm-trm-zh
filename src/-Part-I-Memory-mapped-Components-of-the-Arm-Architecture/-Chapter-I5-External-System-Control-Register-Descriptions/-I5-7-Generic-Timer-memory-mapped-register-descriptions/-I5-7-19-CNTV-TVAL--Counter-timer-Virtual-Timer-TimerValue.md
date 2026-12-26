##### ​I5.7.19
CNTV_TVAL, Counter-timer Virtual Timer TimerValue

##### I5.7.19 CNTV_TVAL, Counter-timer Virtual Timer TimerValue

The CNTV_TVAL characteristics are:

Purpose  
Holds the timer value for the virtual timer.

<!-- -->

Configuration  
It is <span class="small">IMPLEMENTATION DEFINED</span> whether CNTV_TVAL is implemented in the Core power domain or in the Debug power domain.

For more information, see <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#ceghaiaf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#ceghaiaf">‘Power and reset domains for the system level implementation of the Generic Timer’</a>.

<!-- -->

Attributes  
CNTV_TVAL is a 32-bit register.

###### Field descriptions

<div id="ext_cntv_tval_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ac8?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ac8" />

</div>

<span id="field_ext_cntv_tval_fieldset_0_timervalue">TimerValue, bits \[31:0\]</span>  
The TimerValue view of the virtual timer.

On a read of this register:

- If <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-17-CNTV-CTL--Counter-timer-Virtual-Timer-Control?lang=en#reg_ext_cntv_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-17-CNTV-CTL--Counter-timer-Virtual-Timer-Control?lang=en#reg_ext_cntv_ctl">CNTV_CTL</a>.ENABLE is 0, the value returned is <span class="small">UNKNOWN</span>.
- If <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-17-CNTV-CTL--Counter-timer-Virtual-Timer-Control?lang=en#reg_ext_cntv_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-17-CNTV-CTL--Counter-timer-Virtual-Timer-Control?lang=en#reg_ext_cntv_ctl">CNTV_CTL</a>.ENABLE is 1, the value returned is (CompareValue - <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-20-CNTVCT--Counter-timer-Virtual-Count?lang=en#reg_ext_cntvct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-20-CNTVCT--Counter-timer-Virtual-Count?lang=en#reg_ext_cntvct">CNTVCT</a>).

On a write of this register, CompareValue is set to (<a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-20-CNTVCT--Counter-timer-Virtual-Count?lang=en#reg_ext_cntvct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-20-CNTVCT--Counter-timer-Virtual-Count?lang=en#reg_ext_cntvct">CNTVCT</a> + TimerValue), where TimerValue is treated as a signed 32-bit integer.

When <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-17-CNTV-CTL--Counter-timer-Virtual-Timer-Control?lang=en#reg_ext_cntv_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-17-CNTV-CTL--Counter-timer-Virtual-Timer-Control?lang=en#reg_ext_cntv_ctl">CNTV_CTL</a>.ENABLE is 1, the timer condition is met when (<a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-20-CNTVCT--Counter-timer-Virtual-Count?lang=en#reg_ext_cntvct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-20-CNTVCT--Counter-timer-Virtual-Count?lang=en#reg_ext_cntvct">CNTVCT</a> - CompareValue) is greater than or equal to zero. This means that TimerValue acts like a 32-bit downcounter timer. When the timer condition is met:

- <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-17-CNTV-CTL--Counter-timer-Virtual-Timer-Control?lang=en#reg_ext_cntv_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-17-CNTV-CTL--Counter-timer-Virtual-Timer-Control?lang=en#reg_ext_cntv_ctl">CNTV_CTL</a>.ISTATUS is set to 1.
- If <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-17-CNTV-CTL--Counter-timer-Virtual-Timer-Control?lang=en#reg_ext_cntv_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-17-CNTV-CTL--Counter-timer-Virtual-Timer-Control?lang=en#reg_ext_cntv_ctl">CNTV_CTL</a>.IMASK is 0, an interrupt is generated.

When <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-17-CNTV-CTL--Counter-timer-Virtual-Timer-Control?lang=en#reg_ext_cntv_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-17-CNTV-CTL--Counter-timer-Virtual-Timer-Control?lang=en#reg_ext_cntv_ctl">CNTV_CTL</a>.ENABLE is 0, the timer condition is not met, but <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-20-CNTVCT--Counter-timer-Virtual-Count?lang=en#reg_ext_cntvct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-20-CNTVCT--Counter-timer-Virtual-Count?lang=en#reg_ext_cntvct">CNTVCT</a> continues to count, so the TimerValue view appears to continue to count down.

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing CNTV_TVAL

CNTV_TVAL can be implemented in any implemented CNTBaseN frame that has virtual timer capability, and in the corresponding CNTEL0BaseN frame.

<a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-2-The-CNTBaseN-and-CNTEL0BaseN-frames?lang=en#cegdfjag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-2-The-CNTBaseN-and-CNTEL0BaseN-frames?lang=en#cegdfjag">‘CNTCTLBase status and control fields for the CNTBaseN and CNTEL0BaseN frames’</a> describes the status fields that identify whether a CNTBaseN frame is implemented, and for an implemented frame:

- Whether the CNTBaseN frame has virtual timer capability.
- Whether the corresponding CNTEL0BaseN frame is implemented.
- For an implementation that supports the Realm Management Extension, whether the CNTBaseN frame, and any corresponding CNTEL0BaseN frame, is accessible by Root and Realm accesses.
- For an implementation that recognizes two Security states, whether the CNTBaseN frame, and any corresponding CNTEL0BaseN frame, is accessible by Non-secure accesses. The CNTBaseN frame is always accessible by Secure accesses.

For an implemented CNTBaseN frame that has virtual timer capability:

- CNTV_TVAL is accessible in that frame if the value of <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-1-CNTACR-n---Counter-timer-Access-Control-Registers--n---0---7?lang=en#reg_ext_cntacrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-1-CNTACR-n---Counter-timer-Access-Control-Registers--n---0---7?lang=en#reg_ext_cntacrn">CNTACR&lt;n&gt;</a>.RWVT is 1.
- Otherwise, the CNTV_TVAL address in that frame is RAZ/WI.

For an implemented CNTEL0BaseN frame:

- CNTV_TVAL is accessible in that frame if both:
  - CNTV_TVAL is accessible in the corresponding CNTBaseN frame.
  - The value of <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-4-CNTEL0ACR--Counter-timer-EL0-Access-Control-Register?lang=en#reg_ext_cntel0acr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-4-CNTEL0ACR--Counter-timer-EL0-Access-Control-Register?lang=en#reg_ext_cntel0acr">CNTEL0ACR</a>.EL0VTEN is 1.
- Otherwise, the CNTV_TVAL address in that frame is RAZ/WI.

CNTV_TVAL can be accessed through the memory-mapped interfaces:

| **Component** | **Frame** | **Offset** | **Instance** |
|---------------|-----------|------------|--------------|
| Timer         | CNTBaseN  | `0x038`    | CNTV_TVAL    |

Accesses to this register are RW.

| **Component** | **Frame**   | **Offset** | **Instance** |
|---------------|-------------|------------|--------------|
| Timer         | CNTEL0BaseN | `0x038`    | CNTV_TVAL    |

Accesses to this register are RW.
