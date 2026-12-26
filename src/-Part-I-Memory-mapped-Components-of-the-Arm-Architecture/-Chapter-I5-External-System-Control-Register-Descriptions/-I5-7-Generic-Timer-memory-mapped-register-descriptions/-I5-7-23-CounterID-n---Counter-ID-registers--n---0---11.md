##### ​I5.7.23
CounterID<n>, Counter ID registers, n = 0 - 11

##### I5.7.23 CounterID\<n\>, Counter ID registers, n = 0 - 11

The CounterID\<n\> characteristics are:

Purpose  
<span class="small">IMPLEMENTATION DEFINED</span> identification registers 0 to 11 for the memory-mapped Generic Timer.

<!-- -->

Configuration  
It is <span class="small">IMPLEMENTATION DEFINED</span> whether CounterID\<n\> is implemented in the Core power domain or in the Debug power domain.

For more information, see <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#ceghaiaf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#ceghaiaf">‘Power and reset domains for the system level implementation of the Generic Timer’</a>.

These registers are implemented independently in each of the implemented Generic Timer memory-mapped frames.

If the implementation of the Counter ID registers requires an architecture version, the value for this version of the Arm Generic Timer is version 0.

The Counter ID registers can be implemented as a set of CoreSight ID registers, comprising Peripheral ID Registers and Component ID Registers. An implementation of these registers for the Generic Timer must use a Component class value of `0xF`.

<!-- -->

Attributes  
CounterID\<n\> is a 32-bit register.

###### Field descriptions

<div id="ext_counterid_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b257?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b257" />

</div>

<span id="field_ext_counterid_fieldset_0_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[31:0\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

###### Accessing CounterID\<n\>

These registers must be implemented, as RO registers, in every implemented Generic Timer memory-mapped frame.

For the CNTCTLBase frame, in a system that supports the Realm Management Extension, it is <span class="small">IMPLEMENTATION DEFINED</span> whether Root and Realm accesses to these registers are permitted. If not permitted, these registers behave as <span class="small">RES0</span> for Root and Realm accesses.

For the CNTCTLBase frame, in a system that recognizes two Security states these registers are accessible by both Secure and Non-secure accesses.

For the CNTControlBase frame, in a system that supports the Realm Management Extension, the frame is implemented only in the Root physical address space, meaning these registers are implemented only in the Root physical address space.

For the CNTControlBase frame, in a system that supports Secure and Non-secure physical address spaces, the frame is implemented only in the Secure physical address space, meaning these registers are implemented only in the Secure physical address space.

For the CNTReadBase frame, these registers are accessible in all physical address spaces.

For the CNTBaseN frames, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-2-The-CNTBaseN-and-CNTEL0BaseN-frames?lang=en#cegdfjag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-3-Memory-mapped-timer-components/-I2-3-2-The-CNTBaseN-and-CNTEL0BaseN-frames?lang=en#cegdfjag">‘CNTCTLBase status and control fields for the CNTBaseN and CNTEL0BaseN frames’</a> describes the status fields that identify whether a frame is implemented, and for an implemented frame:

- Whether the CNTBaseN frame has virtual timer capability.
- Whether the corresponding CNTEL0BaseN frame is implemented.
- For an implementation that supports the Realm Management Extension, whether the CNTBaseN frame, and any corresponding CNTEL0BaseN frame, is accessible by Root and Realm accesses.
- For an implementation that recognizes two Security states, whether the CNTBaseN frame, and any corresponding CNTEL0BaseN frame, is accessible by Non-secure accesses. The CNTBaseN frame is always accessible by Secure accesses.

CounterID\<n\> can be accessed through the memory-mapped interfaces:

| **Component** | **Frame**      | **Offset**         | **Instance**   |
|---------------|----------------|--------------------|----------------|
| Timer         | CNTControlBase | `0xFD0` + (4 \* n) | CounterID\<n\> |

Accesses to this register are RO.

| **Component** | **Frame**   | **Offset**         | **Instance**   |
|---------------|-------------|--------------------|----------------|
| Timer         | CNTReadBase | `0xFD0` + (4 \* n) | CounterID\<n\> |

Accesses to this register are RO.

| **Component** | **Frame** | **Offset**         | **Instance**   |
|---------------|-----------|--------------------|----------------|
| Timer         | CNTBaseN  | `0xFD0` + (4 \* n) | CounterID\<n\> |

Accesses to this register are RO.

| **Component** | **Frame**   | **Offset**         | **Instance**   |
|---------------|-------------|--------------------|----------------|
| Timer         | CNTEL0BaseN | `0xFD0` + (4 \* n) | CounterID\<n\> |

Accesses to this register are RO.

| **Component** | **Frame**  | **Offset**         | **Instance**   |
|---------------|------------|--------------------|----------------|
| Timer         | CNTCTLBase | `0xFD0` + (4 \* n) | CounterID\<n\> |

Accesses to this register are RO.
