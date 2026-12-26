##### ​H9.2.18
EDDEVAFF1, External Debug Device Affinity register 1

##### H9.2.18 EDDEVAFF1, External Debug Device Affinity register 1

The EDDEVAFF1 characteristics are:

Purpose  
Copy of the high half of the PE <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-139-MPIDR-EL1--Multiprocessor-Affinity-Register?lang=en#reg_aarch64_mpidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-139-MPIDR-EL1--Multiprocessor-Affinity-Register?lang=en#reg_aarch64_mpidr_el1">MPIDR_EL1</a> register that allows a debugger to determine which PE in a multiprocessor system the external debug component relates to.

<!-- -->

Configuration  
When FEAT_DoPD is implemented, EDDEVAFF1 is in the Core power domain. Otherwise, EDDEVAFF1 is in the Debug power domain.

<!-- -->

Attributes  
EDDEVAFF1 is a 32-bit register.

###### Field descriptions

<div id="ext_eddevaff1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b28?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b28" />

</div>

<span id="field_ext_eddevaff1_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_eddevaff1_fieldset_0_aff3">Aff3, bits \[7:0\]</span>  
Affinity level 3. See the description of <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-17-EDDEVAFF0--External-Debug-Device-Affinity-register-0?lang=en#reg_ext_eddevaff0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-17-EDDEVAFF0--External-Debug-Device-Affinity-register-0?lang=en#reg_ext_eddevaff0">EDDEVAFF0</a>.Aff0 for more information.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

###### Accessing EDDEVAFF1

EDDEVAFF1 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| Debug         | `0xFAC`    | EDDEVAFF1    |

Accessible as follows:

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
