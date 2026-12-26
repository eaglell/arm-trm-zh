##### ​H9.5.22
CTIDEVTYPE, CTI Device Type register

##### H9.5.22 CTIDEVTYPE, CTI Device Type register

The CTIDEVTYPE characteristics are:

Purpose  
Indicates to a debugger that this component is part of a PE’s cross-trigger interface.

<!-- -->

Configuration  
CTIDEVTYPE is in the Debug power domain.

This register is present only when FEAT_CTI_PIDR is implemented. Otherwise, direct accesses to CTIDEVTYPE are <span class="small">RES0</span>.

<!-- -->

Attributes  
CTIDEVTYPE is a 32-bit register.

###### Field descriptions

<div id="ext_ctidevtype_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a01c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a01c" />

</div>

<span id="field_ext_ctidevtype_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_ctidevtype_fieldset_0_sub">SUB, bits \[7:4\]</span>  
Subtype. Indicates this is a component within a PE.

Reads as `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_ext_ctidevtype_fieldset_0_major">MAJOR, bits \[3:0\]</span>  
Major type. Indicates this is a cross-trigger component.

Reads as `'0100'`.

Access to this field is RO.

###### Accessing CTIDEVTYPE

CTIDEVTYPE can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| CTI           | `0xFCC`    | CTIDEVTYPE   |

Accesses to this register are RO.
