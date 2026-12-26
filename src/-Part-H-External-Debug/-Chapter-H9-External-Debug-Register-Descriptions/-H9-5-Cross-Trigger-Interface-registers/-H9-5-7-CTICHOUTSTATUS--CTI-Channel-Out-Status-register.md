##### ​H9.5.7
CTICHOUTSTATUS, CTI Channel Out Status register

##### H9.5.7 CTICHOUTSTATUS, CTI Channel Out Status register

The CTICHOUTSTATUS characteristics are:

Purpose  
Provides the status of the ECT channel outputs from the CTI.

<!-- -->

Configuration  
CTICHOUTSTATUS is in the Debug power domain.

<!-- -->

Attributes  
CTICHOUTSTATUS is a 32-bit register.

###### Field descriptions

<div id="ext_ctichoutstatus_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae53?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae53" />

</div>

<span id="field_ext_ctichoutstatus_fieldset_0_choutn">CHOUT\<n\>, bit \[n\], for n = 31 to 0</span>  
Output channel \<n\> status.

| **CHOUT\<n\>** | **Meaning**                       |
|----------------|-----------------------------------|
| `'0'`          | Output channel \<n\> is inactive. |
| `'1'`          | Output channel \<n\> is active.   |

If the ECT channels do not support multicycle events, then it is <span class="small">IMPLEMENTATION DEFINED</span> whether an output channel can be observed as active.

> #### Note
>
> The value in CTICHOUTSTATUS is after gating by the channel gate. For more information, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-23-CTIGATE--CTI-Channel-Gate-Enable-register?lang=en#reg_ext_ctigate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-23-CTIGATE--CTI-Channel-Gate-Enable-register?lang=en#reg_ext_ctigate">CTIGATE</a>.

Accessing this field has the following behavior:

- When n \>= UInt(CTIDEVID.NUMCHAN), access to this field is RAZ/WI.
- Otherwise, access to this field is RO.

###### Accessing CTICHOUTSTATUS

CTICHOUTSTATUS can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance**   |
|---------------|------------|----------------|
| CTI           | `0x13C`    | CTICHOUTSTATUS |

Accesses to this register are RO.
