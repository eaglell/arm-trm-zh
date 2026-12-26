##### ​H9.2.45
EDPRCR, External Debug Power/Reset Control Register

##### H9.2.45 EDPRCR, External Debug Power/Reset Control Register

The EDPRCR characteristics are:

Purpose  
Controls the PE functionality related to powerup, reset, and powerdown.

<!-- -->

Configuration  
External register EDPRCR bit \[0\] is architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-9-DBGPRCR-EL1--Debug-Power-Control-Register?lang=en#reg_aarch64_dbgprcr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-9-DBGPRCR-EL1--Debug-Power-Control-Register?lang=en#reg_aarch64_dbgprcr_el1">DBGPRCR_EL1[0]</a>.

External register EDPRCR bit \[0\] is architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-24-DBGPRCR--Debug-Power-Control-Register?lang=en#reg_aarch32_dbgprcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-24-DBGPRCR--Debug-Power-Control-Register?lang=en#reg_aarch32_dbgprcr">DBGPRCR[0]</a>.

When FEAT_DoPD is implemented, EDPRCR is in the Core power domain. Otherwise, EDPRCR contains fields that are in the Core power domain and fields that are in the Debug power domain.

<!-- -->

Attributes  
EDPRCR is a 32-bit register.

###### Field descriptions

<span id="fieldset_ext_edprcr_fieldset_0">When FEAT_DoPD is implemented:</span>  
<div id="ext_edprcr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a4c6?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a4c6" />

</div>

<span id="field_ext_edprcr_fieldset_0_reserved">Bits \[31:2\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_ext_edprcr_fieldset_0_cwrr">CWRR, bit \[1\]</span>  
<span id="field_ext_edprcr_fieldset_0_cwrr_cwrr">When FEAT_RME is implemented:</span>  
Access to this field is RAZ/WI.

<span id="field_ext_EDPRCR_fieldset_0_CWRR_CWRR">Otherwise:</span>  
Warm reset request.

The extent of the reset is <span class="small">IMPLEMENTATION DEFINED</span>, but must be one of:

- The request is ignored.
- Only this PE is Warm reset.
- This PE and other components of the system, possibly including other PEs, are Warm reset.

Arm deprecates use of this bit, and recommends that implementations ignore the request.

| **CWRR** | **Meaning**         |
|----------|---------------------|
| `'0'`    | No action.          |
| `'1'`    | Request Warm reset. |

This field is in the Core power domain

In an implementation that includes the recommended external debug interface, this bit drives the **DBGRSTREQ** signal.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- Access to this field is RAZ/WI if any of the following are true:
  - OSLockStatus().
  - SoftwareLockStatus(addrdesc).
- Access to this field is RAZ/WI if all of the following are true:
  - !ExternalSecureInvasiveDebugEnabled().
  - FEAT_Secure is implemented.
- Access to this field is RAZ/WI if all of the following are true:
  - !ExternalInvasiveDebugEnabled().
  - FEAT_Secure is not implemented.
- Otherwise, access to this field is WO/RAZ.

<span id="field_ext_edprcr_fieldset_0_corenpdrq">CORENPDRQ, bit \[0\]</span>  
Core no powerdown request. Requests emulation of powerdown.

This request is typically passed to an external power controller. This means that whether a request causes power up is dependent on the <span class="small">IMPLEMENTATION DEFINED</span> nature of the system. The power controller must not allow the Core power domain to switch off while this bit is 1.

| **CORENPDRQ** | **Meaning**                                                                                                                                  |
|---------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`         | If the system responds to a powerdown request, it powers down Core power domain.                                                             |
| `'1'`         | If the system responds to a powerdown request, it does not powerdown the Core power domain, but instead emulates a powerdown of that domain. |

When this bit reads as <span class="small">UNKNOWN</span>, the PE ignores writes to this bit.

This field is in the Core power domain, and permitted accesses to this field map to the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-24-DBGPRCR--Debug-Power-Control-Register?lang=en#reg_aarch32_dbgprcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-24-DBGPRCR--Debug-Power-Control-Register?lang=en#reg_aarch32_dbgprcr">DBGPRCR</a>.CORENPDRQ and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-9-DBGPRCR-EL1--Debug-Power-Control-Register?lang=en#reg_aarch64_dbgprcr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-9-DBGPRCR-EL1--Debug-Power-Control-Register?lang=en#reg_aarch64_dbgprcr_el1">DBGPRCR_EL1</a>.CORENPDRQ fields.

In an implementation that includes the recommended external debug interface, this bit drives the **DBGNOPWRDWN** signal.

It is <span class="small">IMPLEMENTATION DEFINED</span> whether this bit is reset to the Cold reset value on exit from an <span class="small">IMPLEMENTATION DEFINED</span> software-visible retention state. For more information about retention states, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-3-Core-power-domain-power-states?lang=en#chdjjjee" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-3-Core-power-domain-power-states?lang=en#chdjjjee">‘Core power domain power states’</a>.

> #### Note
>
> Writes to this bit are not prohibited by the <span class="small">IMPLEMENTATION DEFINED</span> authentication interface. This means that a debugger can request emulation of powerdown regardless of whether invasive debug is permitted.

On a Cold reset, if the powerup request is implemented and the powerup request has been asserted, this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of 0 or 1. If the powerup request is not asserted, this field is set to 0.

Accessing this field has the following behavior:

- When OSLockStatus(), access to this field is UNKNOWN/WI.
- When SoftwareLockStatus(addrdesc), access to this field is RO.
- Otherwise, access to this field is RW.

<!-- -->

<span id="fieldset_ext_edprcr_fieldset_1">Otherwise:</span>  
<div id="ext_edprcr_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a85c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a85c" />

</div>

<span id="field_ext_edprcr_fieldset_1_reserved">Bits \[31:4\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_ext_edprcr_fieldset_1_corepurq">COREPURQ, bit \[3\]</span>  
Core powerup request. Allows a debugger to request that the power controller power up the core, enabling access to the debug register in the Core power domain, and that the power controller emulates powerdown.

This request is typically passed to an external power controller. This means that whether a request causes power up is dependent on the <span class="small">IMPLEMENTATION DEFINED</span> nature of the system. The power controller must not allow the Core power domain to switch off while this bit is 1.

| **COREPURQ** | **Meaning**                                                            |
|--------------|------------------------------------------------------------------------|
| `'0'`        | Do not request power up of the Core power domain.                      |
| `'1'`        | Request power up of the Core power domain, and emulation of powerdown. |

In an implementation that includes the recommended external debug interface, this bit drives the **DBGPWRUPREQ** signal.

This field is in the Debug power domain and can be read and written when the Core power domain is powered off.

> #### Note
>
> Writes to this bit are not prohibited by the <span class="small">IMPLEMENTATION DEFINED</span> authentication interface. This means that a debugger can request emulation of powerdown regardless of whether invasive debug is permitted.

The reset behavior of this field is:

- On an External debug reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When SoftwareLockStatus(addrdesc), access to this field is RO.
- Otherwise, access to this field is RW.

<span id="field_ext_EDPRCR_fieldset_1_Reserved">Bit \[2\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_ext_edprcr_fieldset_1_cwrr">CWRR, bit \[1\]</span>  
<span id="field_ext_edprcr_fieldset_1_cwrr_cwrr">When FEAT_RME is implemented:</span>  
Access to this field is RAZ/WI.

<span id="field_ext_EDPRCR_fieldset_1_CWRR_CWRR">Otherwise:</span>  
Warm reset request.

The extent of the reset is <span class="small">IMPLEMENTATION DEFINED</span>, but must be one of:

- The request is ignored.
- Only this PE is Warm reset.
- This PE and other components of the system, possibly including other PEs, are Warm reset.

Arm deprecates use of this bit, and recommends that implementations ignore the request.

| **CWRR** | **Meaning**         |
|----------|---------------------|
| `'0'`    | No action.          |
| `'1'`    | Request Warm reset. |

This field is in the Core power domain

In an implementation that includes the recommended external debug interface, this bit drives the **DBGRSTREQ** signal.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- Access to this field is RAZ/WI if any of the following are true:
  - !IsCorePowered().
  - DoubleLockStatus().
  - OSLockStatus().
  - SoftwareLockStatus(addrdesc).
- Access to this field is RAZ/WI if all of the following are true:
  - FEAT_Secure is implemented.
  - !ExternalSecureInvasiveDebugEnabled().
- Access to this field is RAZ/WI if all of the following are true:
  - FEAT_Secure is not implemented.
  - !ExternalInvasiveDebugEnabled().
- Otherwise, access to this field is WO/RAZ.

<span id="field_ext_edprcr_fieldset_1_corenpdrq">CORENPDRQ, bit \[0\]</span>  
Core no powerdown request. Requests emulation of powerdown.

This request is typically passed to an external power controller. This means that whether a request causes power up is dependent on the <span class="small">IMPLEMENTATION DEFINED</span> nature of the system. The power controller must not allow the Core power domain to switch off while this bit is 1.

| **CORENPDRQ** | **Meaning**                                                                                                                                  |
|---------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`         | If the system responds to a powerdown request, it powers down Core power domain.                                                             |
| `'1'`         | If the system responds to a powerdown request, it does not powerdown the Core power domain, but instead emulates a powerdown of that domain. |

When this bit reads as <span class="small">UNKNOWN</span>, the PE ignores writes to this bit.

This field is in the Core power domain, and permitted accesses to this field map to the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-24-DBGPRCR--Debug-Power-Control-Register?lang=en#reg_aarch32_dbgprcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-24-DBGPRCR--Debug-Power-Control-Register?lang=en#reg_aarch32_dbgprcr">DBGPRCR</a>.CORENPDRQ and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-9-DBGPRCR-EL1--Debug-Power-Control-Register?lang=en#reg_aarch64_dbgprcr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-9-DBGPRCR-EL1--Debug-Power-Control-Register?lang=en#reg_aarch64_dbgprcr_el1">DBGPRCR_EL1</a>.CORENPDRQ fields.

In an implementation that includes the recommended external debug interface, this bit drives the **DBGNOPWRDWN** signal.

It is <span class="small">IMPLEMENTATION DEFINED</span> whether this bit is reset to the value of <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-45-EDPRCR--External-Debug-Power-Reset-Control-Register?lang=en#reg_ext_edprcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-45-EDPRCR--External-Debug-Power-Reset-Control-Register?lang=en#reg_ext_edprcr">EDPRCR</a>.COREPURQ on exit from an <span class="small">IMPLEMENTATION DEFINED</span> software-visible retention state. For more information about retention states, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-3-Core-power-domain-power-states?lang=en#chdjjjee" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-3-Core-power-domain-power-states?lang=en#chdjjjee">‘Core power domain power states’</a>.

> #### Note
>
> Writes to this bit are not prohibited by the <span class="small">IMPLEMENTATION DEFINED</span> authentication interface. This means that a debugger can request emulation of powerdown regardless of whether invasive debug is permitted.

The reset behavior of this field is:

- On a Cold reset, this field resets to the value in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-45-EDPRCR--External-Debug-Power-Reset-Control-Register?lang=en#reg_ext_edprcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-45-EDPRCR--External-Debug-Power-Reset-Control-Register?lang=en#reg_ext_edprcr">EDPRCR</a>.COREPURQ.

Accessing this field has the following behavior:

- Access to this field is UNKNOWN/WI if any of the following are true:
  - !IsCorePowered().
  - DoubleLockStatus().
  - OSLockStatus().
- When SoftwareLockStatus(addrdesc), access to this field is RO.
- Otherwise, access to this field is RW.

###### Accessing EDPRCR

On permitted accesses to the register, other access controls affect the behavior of some fields. See the field descriptions for more information.

EDPRCR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| Debug         | `0x310`    | EDPRCR       |

Accessible as follows:

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are RO.
- Otherwise, accesses to this register are RW.
