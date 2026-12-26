##### ​H9.3.39
TRCIDR6, Trace ID Register 6

##### H9.3.39 TRCIDR6, Trace ID Register 6

The TRCIDR6 characteristics are:

Purpose  
Returns the tracing capabilities of the trace unit.

<!-- -->

Configuration  
External register TRCIDR6 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-41-TRCIDR6--Trace-ID-Register-6?lang=en#reg_aarch64_trcidr6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-41-TRCIDR6--Trace-ID-Register-6?lang=en#reg_aarch64_trcidr6">TRCIDR6[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCIDR6 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCIDR6 is a 32-bit register.

###### Field descriptions

<div id="ext_trcidr6_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae6a?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae6a" />

</div>

<span id="field_ext_trcidr6_fieldset_0_reserved">Bits \[31:3\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcidr6_fieldset_0_exlevel_rl_el2">EXLEVEL_RL_EL2, bit \[2\]</span>  
Indicates if Realm EL2 is implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **EXLEVEL_RL_EL2** | **Meaning**                   |
|--------------------|-------------------------------|
| `'0'`              | Realm EL2 is not implemented. |
| `'1'`              | Realm EL2 is implemented.     |

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr6_fieldset_0_exlevel_rl_el1">EXLEVEL_RL_EL1, bit \[1\]</span>  
Indicates if Realm EL1 is implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **EXLEVEL_RL_EL1** | **Meaning**                   |
|--------------------|-------------------------------|
| `'0'`              | Realm EL1 is not implemented. |
| `'1'`              | Realm EL1 is implemented.     |

Access to this field is RO.

<!-- -->

<span id="field_ext_trcidr6_fieldset_0_exlevel_rl_el0">EXLEVEL_RL_EL0, bit \[0\]</span>  
Indicates if Realm EL0 is implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **EXLEVEL_RL_EL0** | **Meaning**                   |
|--------------------|-------------------------------|
| `'0'`              | Realm EL0 is not implemented. |
| `'1'`              | Realm EL0 is implemented.     |

Access to this field is RO.

###### Accessing TRCIDR6

TRCIDR6 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x1F8`    | TRCIDR6      |

Accessible as follows:

- When OSLockStatus() or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
