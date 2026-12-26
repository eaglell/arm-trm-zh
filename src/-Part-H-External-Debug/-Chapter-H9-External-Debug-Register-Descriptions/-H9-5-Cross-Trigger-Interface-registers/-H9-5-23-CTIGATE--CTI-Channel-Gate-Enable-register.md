##### ​H9.5.23
CTIGATE, CTI Channel Gate Enable register

##### H9.5.23 CTIGATE, CTI Channel Gate Enable register

The CTIGATE characteristics are:

Purpose  
Determines whether events on channels propagate through the CTM to other ECT components, or from the CTM into the CTI.

<!-- -->

Configuration  
CTIGATE is in the Debug power domain.

<!-- -->

Attributes  
CTIGATE is a 32-bit register.

###### Field descriptions

<div id="ext_ctigate_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed898f1?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed898f1" />

</div>

<span id="field_ext_ctigate_fieldset_0_gatex">GATE\<x\>, bit \[x\], for x = 31 to 0</span>  
Channel \<x\> gate enable.

| **GATE\<x\>** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|---------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`         | Disable output and, if <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-19-CTIDEVID--CTI-Device-ID-register-0?lang=en#reg_ext_ctidevid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-19-CTIDEVID--CTI-Device-ID-register-0?lang=en#reg_ext_ctidevid">CTIDEVID</a>.INOUT == `'01'`, input channel \<x\> propagation. |
| `'1'`         | Enable output and, if <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-19-CTIDEVID--CTI-Device-ID-register-0?lang=en#reg_ext_ctidevid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-19-CTIDEVID--CTI-Device-ID-register-0?lang=en#reg_ext_ctidevid">CTIDEVID</a>.INOUT == `'01'`, input channel \<x\> propagation.  |

If GATE\<x\> is set to 0, no new events will be propagated to the ECT, and if the ECT supports multicycle channel events any existing output channel events will be terminated.

The reset behavior of this field is:

- On an External debug reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When x \>= UInt(CTIDEVID.NUMCHAN), access to this field is RAZ/WI.
- Otherwise, access to this field is RW.

###### Accessing CTIGATE

CTIGATE can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| CTI           | `0x140`    | CTIGATE      |

Accessible as follows:

- When SoftwareLockStatus(addrdesc), accesses to this register are RO.
- Otherwise, accesses to this register are RW.
