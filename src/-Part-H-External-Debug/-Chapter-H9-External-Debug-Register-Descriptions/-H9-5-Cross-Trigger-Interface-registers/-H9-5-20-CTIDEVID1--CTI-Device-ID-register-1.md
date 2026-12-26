##### ​H9.5.20
CTIDEVID1, CTI Device ID register 1

##### H9.5.20 CTIDEVID1, CTI Device ID register 1

The CTIDEVID1 characteristics are:

Purpose  
Reserved for future information about the CTI component to the debugger.

<!-- -->

Configuration  
CTIDEVID1 is in the Debug power domain.

<!-- -->

Attributes  
CTIDEVID1 is a 32-bit register.

###### Field descriptions

<div id="ext_ctidevid1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a318?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a318" />

</div>

<span id="field_ext_ctidevid1_fieldset_0_reserved">Bits \[31:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing CTIDEVID1

CTIDEVID1 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| CTI           | `0xFC4`    | CTIDEVID1    |

Accesses to this register are RO.
