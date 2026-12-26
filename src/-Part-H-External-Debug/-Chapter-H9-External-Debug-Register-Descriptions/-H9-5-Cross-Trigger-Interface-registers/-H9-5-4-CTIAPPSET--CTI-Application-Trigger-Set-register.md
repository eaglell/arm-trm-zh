##### ​H9.5.4
CTIAPPSET, CTI Application Trigger Set register

##### H9.5.4 CTIAPPSET, CTI Application Trigger Set register

The CTIAPPSET characteristics are:

Purpose  
Sets the application triggers.

<!-- -->

Configuration  
External register CTIAPPSET bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-2-CTIAPPCLEAR--CTI-Application-Trigger-Clear-register?lang=en#reg_ext_ctiappclear" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-2-CTIAPPCLEAR--CTI-Application-Trigger-Clear-register?lang=en#reg_ext_ctiappclear">CTIAPPCLEAR[31:0]</a>.

CTIAPPSET is in the Debug power domain.

<!-- -->

Attributes  
CTIAPPSET is a 32-bit register.

###### Field descriptions

<div id="ext_ctiappset_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a373?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a373" />

</div>

<span id="field_ext_ctiappset_fieldset_0_appsetx">APPSET\<x\>, bit \[x\], for x = 31 to 0</span>  
Application trigger \<x\> enable.

| **APPSET\<x\>** | **Meaning**                                                                                                                                       |
|-----------------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`           | Reading this means the application trigger is inactive. Writing this has no effect.                                                               |
| `'1'`           | Reading this means the application trigger is active. Writing this sets the corresponding application trigger to 1 and generates a channel event. |

If the ECT does not support multicycle channel events, use of CTIAPPSET is deprecated and the debugger must only use <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-3-CTIAPPPULSE--CTI-Application-Pulse-register?lang=en#reg_ext_ctiapppulse" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-3-CTIAPPPULSE--CTI-Application-Pulse-register?lang=en#reg_ext_ctiapppulse">CTIAPPPULSE</a>.

The reset behavior of this field is:

- On an External debug reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When x \>= UInt(CTIDEVID.NUMCHAN), access to this field is RAZ/WI.
- Otherwise, access to this field is W1S.

###### Accessing CTIAPPSET

CTIAPPSET can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| CTI           | `0x014`    | CTIAPPSET    |

Accessible as follows:

- When SoftwareLockStatus(addrdesc), accesses to this register are RO.
- Otherwise, accesses to this register are RW.
