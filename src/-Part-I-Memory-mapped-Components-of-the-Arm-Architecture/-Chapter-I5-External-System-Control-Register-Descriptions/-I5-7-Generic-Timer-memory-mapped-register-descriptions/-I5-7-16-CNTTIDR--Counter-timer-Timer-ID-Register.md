##### ​I5.7.16
CNTTIDR, Counter-timer Timer ID Register

##### I5.7.16 CNTTIDR, Counter-timer Timer ID Register

The CNTTIDR characteristics are:

Purpose  
Indicates the implemented timers in the physical address space, and their features. For each value of N from 0 to 7 it indicates whether:

- Frame CNTBaseN is a view of an implemented timer.
- Frame CNTBaseN has a second view, CNTEL0BaseN.
- Frame CNTBaseN has a virtual timer capability.

<!-- -->

Configuration  
It is <span class="small">IMPLEMENTATION DEFINED</span> whether CNTTIDR is implemented in the Core power domain or in the Debug power domain.

For more information, see <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#ceghaiaf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#ceghaiaf">‘Power and reset domains for the system level implementation of the Generic Timer’</a>.

<!-- -->

Attributes  
CNTTIDR is a 32-bit register.

###### Field descriptions

<div id="ext_cnttidr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f28?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f28" />

</div>

<span id="field_ext_cnttidr_fieldset_0_framen">Frame\<n\>, bits \[4n+3:4n\], for n = 7 to 0</span>  
A 4-bit field indicating the features of frame CNTBase\<n\>.

Bit\[3\] of the field is <span class="small"><span class="small">RES0</span></span>.

Bit\[2\], the FEL0 subfield, indicates whether frame CNTBase\<n\> has a second view, CNTEL0Base\<n\>. The possible values of this bit are:

| Bit\[2\] | Meaning                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | Frame\<n\> does not have a second view. The <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-4-CNTEL0ACR--Counter-timer-EL0-Access-Control-Register?lang=en#reg_ext_cntel0acr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-4-CNTEL0ACR--Counter-timer-EL0-Access-Control-Register?lang=en#reg_ext_cntel0acr">CNTEL0ACR</a> register in the first view of the frame is RES0. |
| `'1'`    | Frame\<n\> has a second view, CNTEL0Base\<n\>.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |

If bit\[0\] is 0, bit\[2\] is <span class="small">RES0</span>.

Bit\[1\], the FVI subfield, indicates whether both:

- Frame CNTBase\<n\> implements the virtual timer registers <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-18-CNTV-CVAL--Counter-timer-Virtual-Timer-CompareValue?lang=en#reg_ext_cntv_cval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-18-CNTV-CVAL--Counter-timer-Virtual-Timer-CompareValue?lang=en#reg_ext_cntv_cval">CNTV_CVAL</a>, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-19-CNTV-TVAL--Counter-timer-Virtual-Timer-TimerValue?lang=en#reg_ext_cntv_tval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-19-CNTV-TVAL--Counter-timer-Virtual-Timer-TimerValue?lang=en#reg_ext_cntv_tval">CNTV_TVAL</a>, and <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-17-CNTV-CTL--Counter-timer-Virtual-Timer-Control?lang=en#reg_ext_cntv_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-17-CNTV-CTL--Counter-timer-Virtual-Timer-Control?lang=en#reg_ext_cntv_ctl">CNTV_CTL</a>.
- This CNTCTLBase frame implements the virtual timer offset register <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-22-CNTVOFF-n---Counter-timer-Virtual-Offsets--n---0---7?lang=en#reg_ext_cntvoffn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-22-CNTVOFF-n---Counter-timer-Virtual-Offsets--n---0---7?lang=en#reg_ext_cntvoffn">CNTVOFF&lt;n&gt;</a>.

The possible values of bit\[1\] are:

| Bit\[1\] | Meaning                                                                                      |
|----------|----------------------------------------------------------------------------------------------|
| `'0'`    | Frame\<n\> does not have virtual capability. The virtual time and offset registers are RES0. |
| `'1'`    | Frame\<n\> has virtual capability. The virtual time and offset registers are implemented.    |

If bit\[0\] is 0, bit\[1\] is <span class="small">RES0</span>.

Bit\[0\], the FI subfield, indicates whether frame CNTBase\<n\> is implemented. The possible values of this bit are:

| Bit\[0\] | Meaning                                                                          |
|----------|----------------------------------------------------------------------------------|
| `'0'`    | Frame\<n\> is not implemented. All registers associated with the frame are RES0. |
| `'1'`    | Frame\<n\> is implemented.                                                       |

###### Accessing CNTTIDR

In a system that supports the Realm Management Extension, it is <span class="small">IMPLEMENTATION DEFINED</span> whether Root and Realm accesses to this register are permitted. If not permitted, this register behaves as <span class="small">RES0</span> for Root and Realm accesses.

In a system that recognizes two Security states, this register is accessible by both Secure and Non-secure accesses.

CNTTIDR can be accessed through the memory-mapped interfaces:

| **Component** | **Frame**  | **Offset** | **Instance** |
|---------------|------------|------------|--------------|
| Timer         | CNTCTLBase | `0x008`    | CNTTIDR      |

Accesses to this register are RO.
