##### ​I5.3.40
PMITCTRL, Performance Monitors Integration mode Control
register

##### I5.3.40 PMITCTRL, Performance Monitors Integration mode Control register

The PMITCTRL characteristics are:

Purpose  
Enables the Performance Monitors to switch from default mode into integration mode, where test software can control directly the inputs and outputs of the PE, for integration testing or topology detection.

<!-- -->

Configuration  
This register is present only when FEAT_PMUv3_EXT is implemented, FEAT_PMUv3 is implemented, and an implementation implements PMITCTRL. Otherwise, direct accesses to PMITCTRL are <span class="small">RES0</span>.

<!-- -->

Attributes  
PMITCTRL is a 32-bit register.

###### Field descriptions

<div id="pmu_pmitctrl_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a9b8?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a9b8" />

</div>

<span id="field_pmu_pmitctrl_fieldset_0_reserved">Bits \[31:1\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_pmu_pmitctrl_fieldset_0_ime">IME, bit \[0\]</span>  
Integration mode enable. When IME == 1, the device reverts to an integration mode to enable integration testing or topology detection.

| **IME** | **Meaning**               |
|---------|---------------------------|
| `'0'`   | Normal operation.         |
| `'1'`   | Integration mode enabled. |

The integration mode behavior is <span class="small">IMPLEMENTATION DEFINED</span>.

The following resets apply:

- If the register is implemented in the Core power domain:

  - On a Cold reset, this field resets to 0.
  - On an External debug reset, the value of this field is unchanged.
  - On a Warm reset, the value of this field is unchanged.

- If the register is implemented in the External debug power domain:

  - On a Cold reset, the value of this field is unchanged.
  - On an External debug reset, this field resets to 0.
  - On a Warm reset, the value of this field is unchanged.

###### Accessing PMITCTRL

Arm recommends that access to this register is controlled so that integration mode cannot be used to bypass the debug authentication or security controls of the system.

Accesses to this register use the following encodings:

Accessible at offset `0xF00` from the PMU block

- When !IsCorePowered() or DoubleLockStatus(), accesses to this register are <span class="small">IMPLEMENTATION DEFINED</span>.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == `'0'`) and OSLockStatus(), accesses to this register are <span class="small">IMPLEMENTATION DEFINED</span>.
- When SoftwareLockStatus(addrdesc), accesses to this register are RO.
- Otherwise, accesses to this register are RW.
