##### ​H9.5.14
CTICONTROL, CTI Control register

##### H9.5.14 CTICONTROL, CTI Control register

The CTICONTROL characteristics are:

Purpose  
Controls whether the CTI is enabled.

<!-- -->

Configuration  
CTICONTROL is in the Debug power domain.

<!-- -->

Attributes  
CTICONTROL is a 32-bit register.

###### Field descriptions

<div id="ext_cticontrol_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a5f4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a5f4" />

</div>

<span id="field_ext_cticontrol_fieldset_0_reserved">Bits \[31:1\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_cticontrol_fieldset_0_glben">GLBEN, bit \[0\]</span>  
Enables or disables the CTI mapping functions. Possible values of this field are:

| **GLBEN** | **Meaning**                                             |
|-----------|---------------------------------------------------------|
| `'0'`     | CTI mapping functions and application trigger disabled. |
| `'1'`     | CTI mapping functions and application trigger enabled.  |

When GLBEN is 0, the input channel to output trigger, input trigger to output channel, and application trigger functions are disabled and do not signal new events on either output triggers or output channels. If a previously asserted output trigger has not been acknowledged, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> which of the following occurs:

- The output trigger remains asserted after the mapping functions are disabled.
- The output trigger is deasserted after the mapping functions are disabled.

All output triggers are disabled by CTI reset.

If the ECT supports multicycle channel events any existing output channel events will be terminated.

The reset behavior of this field is:

- On an External debug reset, this field resets to `'0'`.

###### Accessing CTICONTROL

CTICONTROL can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| CTI           | `0x000`    | CTICONTROL   |

Accessible as follows:

- When SoftwareLockStatus(addrdesc), accesses to this register are RO.
- Otherwise, accesses to this register are RW.
