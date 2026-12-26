##### ​H9.2.23
EDDEVTYPE, External Debug Device Type register

##### H9.2.23 EDDEVTYPE, External Debug Device Type register

The EDDEVTYPE characteristics are:

Purpose  
Indicates to a debugger that this component is part of a PE’s debug logic.

<!-- -->

Configuration  
When FEAT_DoPD is implemented, EDDEVTYPE is in the Core power domain. Otherwise, EDDEVTYPE is in the Debug power domain.

<!-- -->

Attributes  
EDDEVTYPE is a 32-bit register.

###### Field descriptions

<span id="fieldset_ext_eddevtype_fieldset_0">When FEAT_ED_PIDR is implemented:</span>  
<div id="ext_eddevtype_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8996f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8996f" />

</div>

<span id="field_ext_eddevtype_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_ext_eddevtype_fieldset_0_sub">SUB, bits \[7:4\]</span>  
Subtype. Indicates this is a component within a PE.

Reads as `'0001'`.

Access to this field is RO.

<span id="field_ext_eddevtype_fieldset_0_major">MAJOR, bits \[3:0\]</span>  
Major type. Indicates this is a debug logic component.

Reads as `'0101'`.

Access to this field is RO.

<!-- -->

<span id="fieldset_ext_eddevtype_fieldset_1">Otherwise:</span>  
<div id="ext_eddevtype_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e04?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e04" />

</div>

<span id="field_ext_eddevtype_fieldset_1_reserved">Bits \[31:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing EDDEVTYPE

EDDEVTYPE can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| Debug         | `0xFCC`    | EDDEVTYPE    |

Accessible as follows:

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
