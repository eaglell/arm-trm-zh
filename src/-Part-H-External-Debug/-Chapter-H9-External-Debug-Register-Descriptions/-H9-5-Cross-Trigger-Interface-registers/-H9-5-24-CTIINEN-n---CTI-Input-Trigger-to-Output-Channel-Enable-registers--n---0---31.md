##### ​H9.5.24
CTIINEN<n>, CTI Input Trigger to Output Channel Enable
registers, n = 0 - 31

##### H9.5.24 CTIINEN\<n\>, CTI Input Trigger to Output Channel Enable registers, n = 0 - 31

The CTIINEN\<n\> characteristics are:

Purpose  
Enables the signaling of an event on output channels when input trigger event n is received by the CTI.

<!-- -->

Configuration  
CTIINEN\<n\> is in the Debug power domain.

If input trigger n is not implemented or not connected, CTIINEN\<n\> is <span class="small">RES0</span>.

<!-- -->

Attributes  
CTIINEN\<n\> is a 32-bit register.

###### Field descriptions

<div id="ext_ctiinen_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a19f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a19f" />

</div>

<span id="field_ext_ctiinen_fieldset_0_inenx">INEN\<x\>, bit \[x\], for x = 31 to 0</span>  
Input trigger \<n\> to output channel \<x\> enable.

| **INEN\<x\>** | **Meaning**                                                             |
|---------------|-------------------------------------------------------------------------|
| `'0'`         | Input trigger \<n\> will not generate an event on output channel \<x\>. |
| `'1'`         | Input trigger \<n\> will generate an event on output channel \<x\>.     |

The reset behavior of this field is:

- On an External debug reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When x \>= UInt(CTIDEVID.NUMCHAN), access to this field is RAZ/WI.
- Otherwise, access to this field is RW.

###### Accessing CTIINEN\<n\>

CTIINEN\<n\> can be accessed through the external debug interface:

| **Component** | **Offset**         | **Instance** |
|---------------|--------------------|--------------|
| CTI           | `0x020` + (4 \* n) | CTIINEN\<n\> |

Accessible as follows:

- When SoftwareLockStatus(addrdesc), accesses to this register are RO.
- Otherwise, accesses to this register are RW.
