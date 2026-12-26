##### ​H9.5.39
CTITRIGOUTSTATUS, CTI Trigger Out Status register

##### H9.5.39 CTITRIGOUTSTATUS, CTI Trigger Out Status register

The CTITRIGOUTSTATUS characteristics are:

Purpose  
Provides the raw status of the trigger outputs, after processing by any <span class="small">IMPLEMENTATION DEFINED</span> trigger interface logic. For output triggers that are self-acknowledging, this is only meaningful if the CTI implements multicycle channel events.

<!-- -->

Configuration  
CTITRIGOUTSTATUS is in the Debug power domain.

<!-- -->

Attributes  
CTITRIGOUTSTATUS is a 32-bit register.

###### Field descriptions

<div id="ext_ctitrigoutstatus_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a9dd?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a9dd" />

</div>

<span id="field_ext_ctitrigoutstatus_fieldset_0_troutn">TROUT\<n\>, bit \[n\], for n = 31 to 0</span>  
Trigger output \<n\> status.

If n is less than <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-19-CTIDEVID--CTI-Device-ID-register-0?lang=en#reg_ext_ctidevid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-19-CTIDEVID--CTI-Device-ID-register-0?lang=en#reg_ext_ctidevid">CTIDEVID</a>.NUMTRIG, and output trigger \<n\> is implemented and connected, and either the trigger is not self-acknowledging or the CTI implements multicycle channel events, then permitted values for TROUT\<n\> are:

| **TROUT\<n\>** | **Meaning**                   |
|----------------|-------------------------------|
| `'0'`          | Output trigger n is inactive. |
| `'1'`          | Output trigger n is active.   |

Otherwise when n is less than <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-19-CTIDEVID--CTI-Device-ID-register-0?lang=en#reg_ext_ctidevid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-19-CTIDEVID--CTI-Device-ID-register-0?lang=en#reg_ext_ctidevid">CTIDEVID</a>.NUMTRIG, it is <span class="small">IMPLEMENTATION DEFINED</span> whether TROUT\<n\> behaves as described here or is RAZ.

Accessing this field has the following behavior:

- When n \>= UInt(CTIDEVID.NUMTRIG), access to this field is RAZ/WI.
- Access to this field is RAZ/WI if all of the following are true:
  - Output trigger \<n\> is not implemented or not connected or (Output trigger \<n\> is self-acknowledging and CTI does not implement multicycle channel events).
  - an implementation implements TROUT\<n\>.
- Otherwise, access to this field is RO.

###### Accessing CTITRIGOUTSTATUS

CTITRIGOUTSTATUS can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance**     |
|---------------|------------|------------------|
| CTI           | `0x134`    | CTITRIGOUTSTATUS |

Accesses to this register are RO.
