##### ​H9.5.21
CTIDEVID2, CTI Device ID register 2

##### H9.5.21 CTIDEVID2, CTI Device ID register 2

The CTIDEVID2 characteristics are:

Purpose  
Reserved for future information about the CTI component to the debugger.

<!-- -->

Configuration  
CTIDEVID2 is in the Debug power domain.

<!-- -->

Attributes  
CTIDEVID2 is a 32-bit register.

###### Field descriptions

<div id="ext_ctidevid2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b2b0?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b2b0" />

</div>

<span id="field_ext_ctidevid2_fieldset_0_reserved">Bits \[31:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing CTIDEVID2

CTIDEVID2 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| CTI           | `0xFC0`    | CTIDEVID2    |

Accesses to this register are RO.
