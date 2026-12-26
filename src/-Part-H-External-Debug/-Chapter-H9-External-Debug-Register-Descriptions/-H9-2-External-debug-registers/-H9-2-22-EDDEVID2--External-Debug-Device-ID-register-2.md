##### ​H9.2.22
EDDEVID2, External Debug Device ID register 2

##### H9.2.22 EDDEVID2, External Debug Device ID register 2

The EDDEVID2 characteristics are:

Purpose  
Reserved for future descriptions of features of the debug implementation.

<!-- -->

Configuration  
When FEAT_DoPD is implemented, EDDEVID2 is in the Core power domain. Otherwise, EDDEVID2 is in the Debug power domain.

<!-- -->

Attributes  
EDDEVID2 is a 32-bit register.

###### Field descriptions

<div id="ext_eddevid2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a250?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a250" />

</div>

<span id="field_ext_eddevid2_fieldset_0_reserved">Bits \[31:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing EDDEVID2

EDDEVID2 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| Debug         | `0xFC0`    | EDDEVID2     |

Accessible as follows:

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
