##### ​H9.5.2
CTIAPPCLEAR, CTI Application Trigger Clear register

##### H9.5.2 CTIAPPCLEAR, CTI Application Trigger Clear register

The CTIAPPCLEAR characteristics are:

Purpose  
Clears the application triggers.

<!-- -->

Configuration  
External register CTIAPPCLEAR bits \[31:0\] are architecturally mapped to External register <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-4-CTIAPPSET--CTI-Application-Trigger-Set-register?lang=en#reg_ext_ctiappset" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-4-CTIAPPSET--CTI-Application-Trigger-Set-register?lang=en#reg_ext_ctiappset">CTIAPPSET[31:0]</a>.

CTIAPPCLEAR is in the Debug power domain.

<!-- -->

Attributes  
CTIAPPCLEAR is a 32-bit register.

###### Field descriptions

<div id="ext_ctiappclear_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a50?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a50" />

</div>

<span id="field_ext_ctiappclear_fieldset_0_appclearx">APPCLEAR\<x\>, bit \[x\], for x = 31 to 0</span>  
Application trigger \<x\> disable.

Writing to this bit has the following effect:

| **APPCLEAR\<x\>** | **Meaning**                                                                             |
|-------------------|-----------------------------------------------------------------------------------------|
| `'0'`             | No effect.                                                                              |
| `'1'`             | Clear corresponding application trigger to 0 and clear the corresponding channel event. |

If the ECT does not support multicycle channel events, use of CTIAPPCLEAR is deprecated and the debugger must only use <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-3-CTIAPPPULSE--CTI-Application-Pulse-register?lang=en#reg_ext_ctiapppulse" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-3-CTIAPPPULSE--CTI-Application-Pulse-register?lang=en#reg_ext_ctiapppulse">CTIAPPPULSE</a>.

Accessing this field has the following behavior:

- When x \>= UInt(CTIDEVID.NUMCHAN), access to this field is RAZ/WI.
- Otherwise, access to this field is RAZ/W1C.

###### Accessing CTIAPPCLEAR

CTIAPPCLEAR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| CTI           | `0x018`    | CTIAPPCLEAR  |

Accessible as follows:

- When SoftwareLockStatus(addrdesc), accesses to this register are WI.
- Otherwise, accesses to this register are WO.
