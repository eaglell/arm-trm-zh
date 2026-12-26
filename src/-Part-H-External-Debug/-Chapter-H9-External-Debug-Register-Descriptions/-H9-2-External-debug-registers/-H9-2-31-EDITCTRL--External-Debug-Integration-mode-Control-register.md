##### ​H9.2.31
EDITCTRL, External Debug Integration mode Control
register

##### H9.2.31 EDITCTRL, External Debug Integration mode Control register

The EDITCTRL characteristics are:

Purpose  
Enables the external debug to switch from its default mode into integration mode, where test software can control directly the inputs and outputs of the PE, for integration testing or topology detection.

<!-- -->

Configuration  
The power domain of EDITCTRL is <span class="small">IMPLEMENTATION DEFINED</span>.

Implementation of this register is <span class="small">OPTIONAL</span>.

<!-- -->

Attributes  
EDITCTRL is a 32-bit register.

###### Field descriptions

<div id="ext_editctrl_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af90?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af90" />

</div>

<span id="field_ext_editctrl_fieldset_0_reserved">Bits \[31:1\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_editctrl_fieldset_0_ime">IME, bit \[0\]</span>  
Integration mode enable. When IME == 1, the device reverts to an integration mode to enable integration testing or topology detection.

| **IME** | **Meaning**               |
|---------|---------------------------|
| `'0'`   | Normal operation.         |
| `'1'`   | Integration mode enabled. |

The integration mode behavior is <span class="small">IMPLEMENTATION DEFINED</span>.

The following resets apply:

- Whichever power domain the register is implemented in, this field resets to 0.

- Otherwise, the value of this field is unchanged.

###### Accessing EDITCTRL

Arm recommends that access to this register is controlled so that integration mode cannot be used to bypass the debug authentication or security controls of the system.

EDITCTRL can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| Debug         | `0xF00`    | EDITCTRL     |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), accesses to this register are <span class="small">IMPLEMENTATION DEFINED</span>.
- When SoftwareLockStatus(addrdesc), accesses to this register are RO.
- Otherwise, accesses to this register are RW.
