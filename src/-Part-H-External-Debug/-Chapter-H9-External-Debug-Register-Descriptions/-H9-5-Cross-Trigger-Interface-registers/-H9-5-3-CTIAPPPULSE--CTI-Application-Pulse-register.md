##### ​H9.5.3
CTIAPPPULSE, CTI Application Pulse register

##### H9.5.3 CTIAPPPULSE, CTI Application Pulse register

The CTIAPPPULSE characteristics are:

Purpose  
Causes event pulses to be generated on ECT channels.

<!-- -->

Configuration  
CTIAPPPULSE is in the Debug power domain.

<!-- -->

Attributes  
CTIAPPPULSE is a 32-bit register.

###### Field descriptions

<div id="ext_ctiapppulse_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed8980d?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed8980d" />

</div>

<span id="field_ext_ctiapppulse_fieldset_0_apppulsex">APPPULSE\<x\>, bit \[x\], for x = 31 to 0</span>  
Generate event pulse on ECT channel \<x\>.

| **APPPULSE\<x\>** | **Meaning**                          |
|-------------------|--------------------------------------|
| `'0'`             | No effect.                           |
| `'1'`             | Channel \<x\> event pulse generated. |

> #### Note
>
> - The CTIAPPPULSE operation does not affect the state of the application trigger. If the channel is active, either because of an earlier event or from the application trigger, then the value written to CTIAPPPULSE might have no effect.
> - Multiple pulse events that occur close together might be merged into a single pulse event.

Accessing this field has the following behavior:

- When x \>= UInt(CTIDEVID.NUMCHAN), access to this field is RAZ/WI.
- Otherwise, access to this field is WO/UNKNOWN.

###### Accessing CTIAPPPULSE

It is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether a write to CTIAPPPULSE generates an event on a channel if CTICONTROL.GLBEN is 0.

CTIAPPPULSE can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| CTI           | `0x01C`    | CTIAPPPULSE  |

Accessible as follows:

- When SoftwareLockStatus(addrdesc), accesses to this register are WI.
- Otherwise, accesses to this register are WO.
