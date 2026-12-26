##### ​H9.5.38
CTITRIGINSTATUS, CTI Trigger In Status register

##### H9.5.38 CTITRIGINSTATUS, CTI Trigger In Status register

The CTITRIGINSTATUS characteristics are:

Purpose  
Provides the status of the trigger inputs.

<!-- -->

Configuration  
CTITRIGINSTATUS is in the Debug power domain.

<!-- -->

Attributes  
CTITRIGINSTATUS is a 32-bit register.

###### Field descriptions

<div id="ext_ctitriginstatus_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b176?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b176" />

</div>

<span id="field_ext_ctitriginstatus_fieldset_0_trinn">TRIN\<n\>, bit \[n\], for n = 31 to 0</span>  
Trigger input \<n\> status.

| **TRIN\<n\>** | **Meaning**                  |
|---------------|------------------------------|
| `'0'`         | Input trigger n is inactive. |
| `'1'`         | Input trigger n is active.   |

Not implemented and not-connected input triggers are always inactive.

It is <span class="small">IMPLEMENTATION DEFINED</span> whether an input trigger that does not support multicycle events can be observed as active.

Accessing this field has the following behavior:

- When n \>= UInt(CTIDEVID.NUMTRIG), access to this field is RAZ/WI.
- Otherwise, access to this field is RO.

###### Accessing CTITRIGINSTATUS

CTITRIGINSTATUS can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance**    |
|---------------|------------|-----------------|
| CTI           | `0x130`    | CTITRIGINSTATUS |

Accesses to this register are RO.
