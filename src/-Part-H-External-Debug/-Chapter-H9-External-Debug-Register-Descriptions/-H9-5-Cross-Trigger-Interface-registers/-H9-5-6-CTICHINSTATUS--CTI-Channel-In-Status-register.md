##### ​H9.5.6
CTICHINSTATUS, CTI Channel In Status register

##### H9.5.6 CTICHINSTATUS, CTI Channel In Status register

The CTICHINSTATUS characteristics are:

Purpose  
Provides the raw status of the ECT channel inputs to the CTI.

<!-- -->

Configuration  
CTICHINSTATUS is in the Debug power domain.

<!-- -->

Attributes  
CTICHINSTATUS is a 32-bit register.

###### Field descriptions

<div id="ext_ctichinstatus_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a42f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a42f" />

</div>

<span id="field_ext_ctichinstatus_fieldset_0_chinn">CHIN\<n\>, bit \[n\], for n = 31 to 0</span>  
Input channel \<n\> status.

| **CHIN\<n\>** | **Meaning**                      |
|---------------|----------------------------------|
| `'0'`         | Input channel \<n\> is inactive. |
| `'1'`         | Input channel \<n\> is active.   |

If the ECT channels do not support multicycle events, then it is <span class="small">IMPLEMENTATION DEFINED</span> whether an input channel can be observed as active.

Accessing this field has the following behavior:

- When n \>= UInt(CTIDEVID.NUMCHAN), access to this field is RAZ/WI.
- Otherwise, access to this field is RO.

###### Accessing CTICHINSTATUS

CTICHINSTATUS can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance**  |
|---------------|------------|---------------|
| CTI           | `0x138`    | CTICHINSTATUS |

Accesses to this register are RO.
