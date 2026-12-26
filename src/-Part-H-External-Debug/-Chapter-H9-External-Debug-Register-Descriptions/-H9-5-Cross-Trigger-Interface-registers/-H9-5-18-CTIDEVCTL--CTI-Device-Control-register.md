##### ​H9.5.18
CTIDEVCTL, CTI Device Control register

##### H9.5.18 CTIDEVCTL, CTI Device Control register

The CTIDEVCTL characteristics are:

Purpose  
Provides target-specific device controls

<!-- -->

Configuration  
CTIDEVCTL is in the Debug power domain.

This register is present only when FEAT_DoPD is implemented. Otherwise, direct accesses to CTIDEVCTL are <span class="small">RES0</span>.

<!-- -->

Attributes  
CTIDEVCTL is a 32-bit register.

###### Field descriptions

<div id="ext_ctidevctl_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a063?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a063" />

</div>

<span id="field_ext_ctidevctl_fieldset_0_reserved">Bits \[31:2\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_ctidevctl_fieldset_0_rce">RCE, bit \[1\]</span>  
Reset Catch Enable.

| **RCE** | **Meaning**                       |
|---------|-----------------------------------|
| `'0'`   | Reset Catch debug event disabled. |
| `'1'`   | Reset Catch debug event enabled.  |

The reset behavior of this field is:

- On an External debug reset, this field resets to `'0'`.

<!-- -->

<span id="field_ext_ctidevctl_fieldset_0_osuce">OSUCE, bit \[0\]</span>  
OS Unlock Catch Enable

| **OSUCE** | **Meaning**                           |
|-----------|---------------------------------------|
| `'0'`     | OS Unlock Catch debug event disabled. |
| `'1'`     | OS Unlock Catch debug event enabled.  |

The reset behavior of this field is:

- On an External debug reset, this field resets to `'0'`.

###### Accessing CTIDEVCTL

CTIDEVCTL can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| CTI           | `0x150`    | CTIDEVCTL    |

Accessible as follows:

- When SoftwareLockStatus(addrdesc), accesses to this register are RO.
- Otherwise, accesses to this register are RW.
