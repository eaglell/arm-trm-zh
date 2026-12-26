##### ​H9.5.25
CTIINTACK, CTI Output Trigger Acknowledge register

##### H9.5.25 CTIINTACK, CTI Output Trigger Acknowledge register

The CTIINTACK characteristics are:

Purpose  
Can be used to deactivate the output triggers.

<!-- -->

Configuration  
CTIINTACK is in the Debug power domain.

<!-- -->

Attributes  
CTIINTACK is a 32-bit register.

###### Field descriptions

<div id="ext_ctiintack_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a890?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a890" />

</div>

<span id="field_ext_ctiintack_fieldset_0_ackn">ACK\<n\>, bit \[n\], for n = 31 to 0</span>  
Acknowledge for output trigger \<n\>.

If any of the following is true, writes to ACK\<n\> are ignored:

- n \>= <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-19-CTIDEVID--CTI-Device-ID-register-0?lang=en#reg_ext_ctidevid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-19-CTIDEVID--CTI-Device-ID-register-0?lang=en#reg_ext_ctidevid">CTIDEVID</a>.NUMTRIG, the number of implemented triggers.
- Output trigger n is not active.
- The channel mapping function output, as controlled by <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-29-CTIOUTEN-n---CTI-Input-Channel-to-Output-Trigger-Enable-registers--n---0---31?lang=en#reg_ext_ctioutenn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-29-CTIOUTEN-n---CTI-Input-Channel-to-Output-Trigger-Enable-registers--n---0---31?lang=en#reg_ext_ctioutenn">CTIOUTEN&lt;n&gt;</a>, is still active.

Otherwise, if any of the following are true, ACK\<n\> is <span class="small">RES0</span>:

- Output trigger n is not implemented.
- Output trigger n is not connected.
- Output trigger n is self-acknowledging and does not require software acknowledge.

Otherwise, the behavior on writes to ACK\<n\> is as follows:

| **ACK\<n\>** | **Meaning**             |
|--------------|-------------------------|
| `'0'`        | No effect               |
| `'1'`        | Deactivate the trigger. |

Accessing this field has the following behavior:

- When n \>= UInt(CTIDEVID.NUMTRIG), access to this field is RAZ/WI.
- Otherwise, access to this field is WO/UNKNOWN.

###### Accessing CTIINTACK

A debugger must read <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-39-CTITRIGOUTSTATUS--CTI-Trigger-Out-Status-register?lang=en#reg_ext_ctitrigoutstatus" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-39-CTITRIGOUTSTATUS--CTI-Trigger-Out-Status-register?lang=en#reg_ext_ctitrigoutstatus">CTITRIGOUTSTATUS</a> to confirm that the output trigger has been acknowledged before generating any event that must be ordered after the write to CTIINTACK, such as a write to CTIAPPPULSE to activate another trigger.

CTIINTACK can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| CTI           | `0x010`    | CTIINTACK    |

Accessible as follows:

- When SoftwareLockStatus(addrdesc), accesses to this register are WI.
- Otherwise, accesses to this register are WO.
