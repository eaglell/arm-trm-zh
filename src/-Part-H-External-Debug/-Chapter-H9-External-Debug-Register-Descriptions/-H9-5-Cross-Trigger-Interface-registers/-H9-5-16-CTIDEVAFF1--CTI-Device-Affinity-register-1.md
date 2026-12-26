##### ​H9.5.16
CTIDEVAFF1, CTI Device Affinity register 1

##### H9.5.16 CTIDEVAFF1, CTI Device Affinity register 1

The CTIDEVAFF1 characteristics are:

Purpose  
Copy of the high half of the PE <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-139-MPIDR-EL1--Multiprocessor-Affinity-Register?lang=en#reg_aarch64_mpidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-139-MPIDR-EL1--Multiprocessor-Affinity-Register?lang=en#reg_aarch64_mpidr_el1">MPIDR_EL1</a> register that allows a debugger to determine which PE in a multiprocessor system the CTI component relates to.

<!-- -->

Configuration  
CTIDEVAFF1 is in the Debug power domain.

If the CTI is CTIv1, this register is <span class="small">OPTIONAL</span>. If the CTI is CTIv2, this register is mandatory.

Arm recommends that the CTI is CTIv2.

In an Armv8.5 compliant implementation, the CTI must be CTIv2.

If this register is implemented, then <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-15-CTIDEVAFF0--CTI-Device-Affinity-register-0?lang=en#reg_ext_ctidevaff0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-15-CTIDEVAFF0--CTI-Device-Affinity-register-0?lang=en#reg_ext_ctidevaff0">CTIDEVAFF0</a> must also be implemented. If the CTI of a PE does not implement the CTI Device Affinity registers, the CTI block of the external debug memory map must be located 64KB above the debug registers in the external debug interface.

<!-- -->

Attributes  
CTIDEVAFF1 is a 32-bit register.

###### Field descriptions

<div id="ext_ctidevaff1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aac4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aac4" />

</div>

<span id="field_ext_ctidevaff1_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_ctidevaff1_fieldset_0_aff3">Aff3, bits \[7:0\]</span>  
Affinity level 3. See the description of <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-15-CTIDEVAFF0--CTI-Device-Affinity-register-0?lang=en#reg_ext_ctidevaff0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-15-CTIDEVAFF0--CTI-Device-Affinity-register-0?lang=en#reg_ext_ctidevaff0">CTIDEVAFF0</a>.Aff0 for more information.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

###### Accessing CTIDEVAFF1

CTIDEVAFF1 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| CTI           | `0xFAC`    | CTIDEVAFF1   |

Accesses to this register are RO.
