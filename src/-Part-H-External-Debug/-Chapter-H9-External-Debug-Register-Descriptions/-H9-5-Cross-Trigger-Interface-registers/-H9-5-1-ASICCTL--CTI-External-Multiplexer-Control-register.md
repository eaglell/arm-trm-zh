##### ​H9.5.1
ASICCTL, CTI External Multiplexer Control register

##### H9.5.1 ASICCTL, CTI External Multiplexer Control register

The ASICCTL characteristics are:

Purpose  
Can be used to provide <span class="small">IMPLEMENTATION DEFINED</span> controls for the CTI. For example, the register might be used to control multiplexers for additional <span class="small">IMPLEMENTATION DEFINED</span> triggers. The <span class="small">IMPLEMENTATION DEFINED</span> controls provided by this register might modify the architecturally defined behavior of the CTI.

> #### Note
>
> The architecturally-defined triggers must not be multiplexed.

<!-- -->

Configuration  
It is <span class="small">IMPLEMENTATION DEFINED</span> whether ASICCTL is implemented in the Core power domain or in the Debug power domain.

If it is implemented in the Core power domain, then it is <span class="small">IMPLEMENTATION DEFINED</span> whether it is in the Cold reset domain or the Warm reset domain.

This register must reset to a value that supports the architecturally-defined behavior of the CTI. Changing the value of the register from its reset value causes <span class="small">IMPLEMENTATION DEFINED</span> behavior that might differ from the architecturally-defined behavior of the CTI.

Other than the requirements listed in this register description, all aspects of the reset behavior of the ASICCTL are <span class="small">IMPLEMENTATION DEFINED</span>.

<!-- -->

Attributes  
ASICCTL is a 32-bit register.

###### Field descriptions

<div id="ext_asicctl_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8994a?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8994a" />

</div>

<span id="field_ext_asicctl_fieldset_0_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[31:0\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

###### Accessing ASICCTL

ASICCTL can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| CTI           | `0x144`    | ASICCTL      |

Accessible as follows:

- When IsCorePowered(), !DoubleLockStatus(), !OSLockStatus(), AllowExternalDebugAccess(addrdesc), and SoftwareLockStatus(addrdesc), accesses to this register are RO.
- Otherwise, accesses to this register are <span class="small">IMPLEMENTATION DEFINED</span>.
