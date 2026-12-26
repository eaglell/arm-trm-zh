##### ​H9.3.44
TRCIMSPEC<n>, Trace IMP DEF Register <n>, n = 1 -
7

##### H9.3.44 TRCIMSPEC\<n\>, Trace IMP DEF Register \<n\>, n = 1 - 7

The TRCIMSPEC\<n\> characteristics are:

Purpose  
These registers might return information that is specific to an implementation, or enable features specific to an implementation to be programmed. The product Technical Reference Manual describes these registers.

<!-- -->

Configuration  
External register TRCIMSPEC\<n\> bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-46-TRCIMSPEC-n---Trace-IMP-DEF-Register--n---n---1---7?lang=en#reg_aarch64_trcimspecn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-46-TRCIMSPEC-n---Trace-IMP-DEF-Register--n---n---1---7?lang=en#reg_aarch64_trcimspecn">TRCIMSPEC&lt;n&gt;[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCIMSPEC\<n\> are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCIMSPEC\<n\> is a 32-bit register.

###### Field descriptions

<div id="ext_trcimspecn_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a1b3?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a1b3" />

</div>

<span id="field_ext_trcimspecn_fieldset_0_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[31:0\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

This field reads as an <span class="small">IMPLEMENTATION DEFINED</span> value and writes to this field have <span class="small">IMPLEMENTATION DEFINED</span> behavior.

###### Accessing TRCIMSPEC\<n\>

TRCIMSPEC\<n\> can be accessed through the external debug interface:

| **Component** | **Offset**         | **Instance**   |
|---------------|--------------------|----------------|
| ETE           | `0x1C0` + (4 \* n) | TRCIMSPEC\<n\> |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- When an implementation does not implement TRCIMSPEC\<n\>, accesses to this register are <span class="small">RES0</span>.
- Otherwise, accesses to this register are RW.
