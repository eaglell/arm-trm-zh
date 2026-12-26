##### ​I5.7.8 CNTID,
Counter Identification Register

##### I5.7.8 CNTID, Counter Identification Register

The CNTID characteristics are:

Purpose  
Indicates whether counter scaling is implemented.

<!-- -->

Configuration  
It is <span class="small">IMPLEMENTATION DEFINED</span> whether CNTID is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_CNTSC is implemented. Otherwise, direct accesses to CNTID are <span class="small">RES0</span>.

<!-- -->

Attributes  
CNTID is a 32-bit register.

###### Field descriptions

<div id="ext_cntid_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a45?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a45" />

</div>

<span id="field_ext_cntid_fieldset_0_reserved">Bits \[31:4\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_cntid_fieldset_0_cntsc">CNTSC, bits \[3:0\]</span>  
Indicates whether Counter Scaling is implemented.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **CNTSC** | **Meaning**                         |
|-----------|-------------------------------------|
| `'0000'`  | Counter scaling is not implemented. |
| `'0001'`  | Counter scaling is implemented.     |

All other values are reserved.

Access to this field is RO.

###### Accessing CNTID

In a system that supports the Realm Management Extension, the CNTControlBase frame, which includes this register, is implemented only in the Root physical address space.

In a system that supports Secure and Non-secure physical address spaces, the CNTControlBase frame, which includes this register, is implemented only in the Secure physical address space.

CNTID can be accessed through the memory-mapped interfaces:

| **Component** | **Frame**      | **Offset** | **Instance** |
|---------------|----------------|------------|--------------|
| Timer         | CNTControlBase | `0x1C`     | CNTID        |

Accesses to this register are RO.
