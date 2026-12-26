##### ​H9.2.11 EDACR,
External Debug Auxiliary Control Register

##### H9.2.11 EDACR, External Debug Auxiliary Control Register

The EDACR characteristics are:

Purpose  
Allows implementations to support <span class="small">IMPLEMENTATION DEFINED</span> controls.

<!-- -->

Configuration  
When FEAT_DoPD is implemented, EDACR is in the Core power domain. Otherwise, it is <span class="small">IMPLEMENTATION DEFINED</span> whether EDACR is implemented in the Core power domain or in the Debug power domain.

Implementation of this register is <span class="small">OPTIONAL</span>.

If this register is implemented, <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-20-EDDEVID--External-Debug-Device-ID-register-0?lang=en#reg_ext_eddevid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-20-EDDEVID--External-Debug-Device-ID-register-0?lang=en#reg_ext_eddevid">EDDEVID</a>.AuxRegs == `'0001'`.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd">FEAT_DoPD</a> is implemented, any mechanism to preserve control bits in EDACR over power down is optional and <span class="small">IMPLEMENTATION DEFINED</span>.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd">FEAT_DoPD</a> is not implemented and EDACR contains any control bits that must be preserved over power down, then these bits must be accessible by the external debug interface when the OS Lock is locked, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-28-OSLSR-EL1--OS-Lock-Status-Register?lang=en#reg_aarch64_oslsr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-28-OSLSR-EL1--OS-Lock-Status-Register?lang=en#reg_aarch64_oslsr_el1">OSLSR_EL1</a>.OSLK == 1, and when the Core is powered off.

Changing this register from its reset value causes <span class="small">IMPLEMENTATION DEFINED</span> behavior, including possible deviation from the architecturally-defined behavior.

<!-- -->

Attributes  
EDACR is a 32-bit register.

###### Field descriptions

<div id="ext_edacr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b1bf?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b1bf" />

</div>

<span id="field_ext_edacr_fieldset_0_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[31:0\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

The following resets apply:

- If the register is implemented in the Core power domain:

  - On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
  - On an External debug reset, the value of this field is unchanged.
  - On a Warm reset, the value of this field is unchanged.

- If the register is implemented in the External debug power domain:

  - On a Cold reset, the value of this field is unchanged.
  - On an External debug reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.
  - On a Warm reset, the value of this field is unchanged.

###### Accessing EDACR

EDACR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| Debug         | `0x094`    | EDACR        |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), accesses to this register are <span class="small">IMPLEMENTATION DEFINED</span>.
- When SoftwareLockStatus(addrdesc), accesses to this register are RO.
- Otherwise, accesses to this register are RW.
