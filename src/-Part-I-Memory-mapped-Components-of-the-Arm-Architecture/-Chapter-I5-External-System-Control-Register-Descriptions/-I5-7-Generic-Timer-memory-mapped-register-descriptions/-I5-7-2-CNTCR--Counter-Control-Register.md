##### ​I5.7.2 CNTCR,
Counter Control Register

##### I5.7.2 CNTCR, Counter Control Register

The CNTCR characteristics are:

Purpose  
Enables the counter, controls the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#counter_resolution" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#counter_resolution">counter resolution</a>, and controls counter behavior during debug.

<!-- -->

Configuration  
It is <span class="small">IMPLEMENTATION DEFINED</span> whether CNTCR is implemented in the Core power domain or in the Debug power domain.

For more information, see <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#ceghaiaf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#ceghaiaf">‘Power and reset domains for the system level implementation of the Generic Timer’</a>.

<!-- -->

Attributes  
CNTCR is a 32-bit register.

###### Field descriptions

<div id="ext_cntcr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a32?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a32" />

</div>

<span id="field_ext_cntcr_fieldset_0_reserved">Bits \[31:18\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_cntcr_fieldset_0_fcreq">FCREQ, bits \[17:8\]</span>  
Frequency change request. Indicates the number of the entry in the Frequency modes table to select.

Selecting an unimplemented entry, or an entry that contains 0, has no effect on the counter.

The maximum number of entries in the Frequency modes table is <span class="small">IMPLEMENTATION DEFINED</span> up to a maximum of 1004 entries, see <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-1-Control-of-counter-resolution-and-increment?lang=en#babcdibi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-1-Control-of-counter-resolution-and-increment?lang=en#babcdibi">‘The Frequency modes table’</a>. An implementation is only required to implement an FCREQ field that can hold values from 0 to the highest supported Frequency modes table entry. Any unrequired most-significant bits of FCREQ can be implemented as <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Timer reset, this field resets to the expression `0x0`.

<!-- -->

<span id="field_ext_CNTCR_fieldset_0_Reserved">Bits \[7:3\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_cntcr_fieldset_0_scen">SCEN, bit \[2\]</span>  
<span id="field_ext_cntcr_fieldset_0_scen_scen">When FEAT_CNTSC is implemented:</span>  
Scale Enable.

| **SCEN** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | Scaling is not enabled. The counter value is incremented by `0x1`.0000000 for each counter tick.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `'1'`    | Scaling is enabled. The counter is incremented by <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-14-CNTSCR--Counter-Scale-Register?lang=en#reg_ext_cntscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-14-CNTSCR--Counter-Scale-Register?lang=en#reg_ext_cntscr">CNTSCR</a>.ScaleVal for each counter tick. |

The SCEN bit can only be changed when the counter is disabled, when CNTCR.EN == 0.

If the value of CNTCR.SCEN changes when CNTCR.EN == 1, then:

- The counter value becomes <span class="small">UNKNOWN</span>.
- The counter value remains <span class="small">UNKNOWN</span> on future ticks of the clock.

When the <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-3-CNTCV--Counter-Count-Value-register?lang=en#reg_ext_cntcv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-3-CNTCV--Counter-Count-Value-register?lang=en#reg_ext_cntcv">CNTCV</a> register in the CNTControlBase frame of the memory mapped counter module is written to, the accumulated fraction information is reset to zero.

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_cntcr_fieldset_0_scen_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_cntcr_fieldset_0_hdbg">HDBG, bit \[1\]</span>  
Halt-on-debug. Controls whether a Halt-on-debug signal halts the system counter:

| **HDBG** | **Meaning**                                                |
|----------|------------------------------------------------------------|
| `'0'`    | System counter ignores Halt-on-debug.                      |
| `'1'`    | Asserted Halt-on-debug signal halts system counter update. |

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_ext_cntcr_fieldset_0_en">EN, bit \[0\]</span>  
Enables the counter:

| **EN** | **Meaning**              |
|--------|--------------------------|
| `'0'`  | System counter disabled. |
| `'1'`  | System counter enabled.  |

The reset behavior of this field is:

- On a Timer reset, this field resets to `'0'`.

###### Accessing CNTCR

In a system that supports the Realm Management Extension, the CNTControlBase frame, which includes this register, is implemented only in the Root physical address space.

In a system that supports Secure and Non-secure physical address spaces, the CNTControlBase frame, which includes this register, is implemented only in the Secure physical address space.

CNTCR can be accessed through the memory-mapped interfaces:

| **Component** | **Frame**      | **Offset** | **Instance** |
|---------------|----------------|------------|--------------|
| Timer         | CNTControlBase | `0x000`    | CNTCR        |

Accesses to this register are RW.
