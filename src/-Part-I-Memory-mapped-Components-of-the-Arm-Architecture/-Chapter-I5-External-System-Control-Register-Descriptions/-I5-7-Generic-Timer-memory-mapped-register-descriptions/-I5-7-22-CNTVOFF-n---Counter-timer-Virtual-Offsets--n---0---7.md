##### ​I5.7.22
CNTVOFF<n>, Counter-timer Virtual Offsets, n = 0 -
7

##### I5.7.22 CNTVOFF\<n\>, Counter-timer Virtual Offsets, n = 0 - 7

The CNTVOFF\<n\> characteristics are:

Purpose  
Holds the 64-bit virtual offset for frame CNTBase\<n\>. This is the offset between real time and virtual time.

<!-- -->

Configuration  
It is <span class="small">IMPLEMENTATION DEFINED</span> whether CNTVOFF\<n\> is implemented in the Core power domain or in the Debug power domain.

Implementation of this register is <span class="small">OPTIONAL</span>.

For more information, see <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#ceghaiaf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#ceghaiaf">‘Power and reset domains for the system level implementation of the Generic Timer’</a>.

<!-- -->

Attributes  
CNTVOFF\<n\> is a 64-bit register.

###### Field descriptions

<div id="ext_cntvoffn_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89df8?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89df8" />

</div>

<span id="field_ext_cntvoffn_fieldset_0_voffset">VOffset, bits \[63:0\]</span>  
Virtual offset.

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing CNTVOFF\<n\>

In the CNTCTLBase frame a CNTVOFF\<n\> register must be implemented, as a RW register, for each CNTBaseN frame that has virtual timer capability. For more information, see <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-2-The-CNTBaseN-and-CNTEL0BaseN-frames?lang=en#cegdfjag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-2-The-CNTBaseN-and-CNTEL0BaseN-frames?lang=en#cegdfjag">‘CNTCTLBase status and control fields for the CNTBaseN and CNTEL0BaseN frames’</a>.

> #### Note
>
> The value of \<n\> in an instance of CNTVOFF\<n\> specifies the value of N for the associated CNTBaseN frame.

In a system that supports the Realm Management Extension, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-9-CNTNSAR--Counter-timer-Non-secure-Access-Register?lang=en#reg_ext_cntnsar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-9-CNTNSAR--Counter-timer-Non-secure-Access-Register?lang=en#reg_ext_cntnsar">CNTNSAR</a>.NS\<n\> describes how these registers can be accessed by Root or Realm accesses.

In a system that recognizes two Security states, for any CNTVOFF\<n\> register in the CNTCTLBase frame:

- CNTVOFF\<n\> is always accessible by Secure accesses.
- <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-9-CNTNSAR--Counter-timer-Non-secure-Access-Register?lang=en#reg_ext_cntnsar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-9-CNTNSAR--Counter-timer-Non-secure-Access-Register?lang=en#reg_ext_cntnsar">CNTNSAR</a>.NS\<n\> determines whether CNTVOFF\<n\> is accessible by Non-secure accesses.

The register location of any unimplemented CNTVOFF\<n\> register in the CNTCTLBase frame is RAZ/WI.

The CNTVOFF\<n\> register is accessible in the CNTBaseN frame using <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-21-CNTVOFF--Counter-timer-Virtual-Offset?lang=en#reg_ext_cntvoff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-21-CNTVOFF--Counter-timer-Virtual-Offset?lang=en#reg_ext_cntvoff">CNTVOFF</a>.

In an implementation that supports 64-bit atomic accesses, then the CNTVOFF\<n\> registers must be accessible as atomic 64-bit values.

CNTVOFF\<n\> can be accessed through the memory-mapped interfaces:

| **Component** | **Frame**  | **Offset**         | **Range** |
|---------------|------------|--------------------|-----------|
| Timer         | CNTCTLBase | `0x080` + (8 \* n) | 31:0      |

Accesses to this register are RW.

| **Component** | **Frame**  | **Offset**         | **Range** |
|---------------|------------|--------------------|-----------|
| Timer         | CNTCTLBase | `0x084` + (8 \* n) | 63:32     |

Accesses to this register are RW.
