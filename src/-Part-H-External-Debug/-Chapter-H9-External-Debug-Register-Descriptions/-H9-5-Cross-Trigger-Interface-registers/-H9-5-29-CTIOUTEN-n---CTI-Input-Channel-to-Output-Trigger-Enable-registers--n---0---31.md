##### ​H9.5.29
CTIOUTEN<n>, CTI Input Channel to Output Trigger Enable
registers, n = 0 - 31

##### H9.5.29 CTIOUTEN\<n\>, CTI Input Channel to Output Trigger Enable registers, n = 0 - 31

The CTIOUTEN\<n\> characteristics are:

Purpose  
Defines which input channels generate output trigger n.

<!-- -->

Configuration  
CTIOUTEN\<n\> is in the Debug power domain.

If output trigger n is not implemented or not connected, CTIOUTEN\<n\> is <span class="small">RES0</span>.

<!-- -->

Attributes  
CTIOUTEN\<n\> is a 32-bit register.

###### Field descriptions

<div id="ext_ctiouten_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a1a2?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a1a2" />

</div>

<span id="field_ext_ctiouten_fieldset_0_outenx">OUTEN\<x\>, bit \[x\], for x = 31 to 0</span>  
Input channel \<x\> to output trigger \<n\> enable.

| **OUTEN\<x\>** | **Meaning**                                                                         |
|----------------|-------------------------------------------------------------------------------------|
| `'0'`          | An event on input channel \<x\> will not cause output trigger \<n\> to be asserted. |
| `'1'`          | An event on input channel \<x\> will cause output trigger \<n\> to be asserted.     |

The reset behavior of this field is:

- On an External debug reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When x \>= UInt(CTIDEVID.NUMCHAN), access to this field is RAZ/WI.
- Otherwise, access to this field is RW.

###### Accessing CTIOUTEN\<n\>

CTIOUTEN\<n\> can be accessed through the external debug interface:

| **Component** | **Offset**         | **Instance**  |
|---------------|--------------------|---------------|
| CTI           | `0x0A0` + (4 \* n) | CTIOUTEN\<n\> |

Accessible as follows:

- When SoftwareLockStatus(addrdesc), accesses to this register are RO.
- Otherwise, accesses to this register are RW.
