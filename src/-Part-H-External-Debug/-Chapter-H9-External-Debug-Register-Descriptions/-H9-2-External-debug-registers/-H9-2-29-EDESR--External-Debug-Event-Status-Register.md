##### ​H9.2.29 EDESR,
External Debug Event Status Register

##### H9.2.29 EDESR, External Debug Event Status Register

The EDESR characteristics are:

Purpose  
Indicates the status of internally pending Halting debug events.

<!-- -->

Configuration  
EDESR is in the Core power domain.

<!-- -->

Attributes  
EDESR is a 32-bit register.

###### Field descriptions

<div id="ext_edesr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8afc9?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8afc9" />

</div>

<span id="field_ext_edesr_fieldset_0_reserved">Bits \[31:4\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edesr_fieldset_0_ec">EC, bit \[3\]</span>  
<span id="field_ext_edesr_fieldset_0_ec_ec">When FEAT_Debugv8p8 is implemented:</span>  
Exception Catch debug event pending.

| **EC** | **Meaning**                                 |
|--------|---------------------------------------------|
| `'0'`  | Exception Catch debug event is not pending. |
| `'1'`  | Exception Catch debug event is pending.     |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is W1C.

<span id="field_ext_edesr_fieldset_0_ec_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_edesr_fieldset_0_ss">SS, bit \[2\]</span>  
<span id="field_ext_edesr_fieldset_0_ss_ss">When FEAT_DoPD is implemented:</span>  
Halting step debug event pending. Possible values of this field are:

| **SS** | **Meaning**                                                                                                              |
|--------|--------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | Reading this means that a Halting step debug event is not pending. Writing this means no action.                         |
| `'1'`  | Reading this means that a Halting step debug event is pending. Writing this clears the pending Halting step debug event. |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

<span id="field_ext_EDESR_fieldset_0_SS_SS">Otherwise:</span>  
Halting step debug event pending. Possible values of this field are:

| **SS** | **Meaning**                                                                                                              |
|--------|--------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | Reading this means that a Halting step debug event is not pending. Writing this means no action.                         |
| `'1'`  | Reading this means that a Halting step debug event is pending. Writing this clears the pending Halting step debug event. |

The reset behavior of this field is:

- On a Warm reset, this field resets to the value in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-28-EDECR--External-Debug-Execution-Control-Register?lang=en#reg_ext_edecr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-28-EDECR--External-Debug-Execution-Control-Register?lang=en#reg_ext_edecr">EDECR</a>.SS.

<!-- -->

<span id="field_ext_edesr_fieldset_0_rc">RC, bit \[1\]</span>  
Reset Catch debug event pending. Possible values of this field are:

| **RC** | **Meaning**                                                                                                            |
|--------|------------------------------------------------------------------------------------------------------------------------|
| `'0'`  | Reading this means that a Reset Catch debug event is not pending. Writing this means no action.                        |
| `'1'`  | Reading this means that a Reset Catch debug event is pending. Writing this clears the pending Reset Catch debug event. |

The reset behavior of this field is:

- On a Warm reset:
  - When FEAT_DoPD is implemented, this field resets to the value in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-18-CTIDEVCTL--CTI-Device-Control-register?lang=en#reg_ext_ctidevctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-18-CTIDEVCTL--CTI-Device-Control-register?lang=en#reg_ext_ctidevctl">CTIDEVCTL</a>.RCE.
  - When FEAT_DoPD is not implemented, this field resets to the value in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-28-EDECR--External-Debug-Execution-Control-Register?lang=en#reg_ext_edecr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-28-EDECR--External-Debug-Execution-Control-Register?lang=en#reg_ext_edecr">EDECR</a>.RCE.

<!-- -->

<span id="field_ext_edesr_fieldset_0_osuc">OSUC, bit \[0\]</span>  
OS Unlock Catch debug event pending. Possible values of this field are:

| **OSUC** | **Meaning**                                                                                                                     |
|----------|---------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | Reading this means that an OS Unlock Catch debug event is not pending. Writing this means no action.                            |
| `'1'`    | Reading this means that an OS Unlock Catch debug event is pending. Writing this clears the pending OS Unlock Catch debug event. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

###### Accessing EDESR

If a request to clear a pending Halting debug event is received at or about the time when halting becomes allowed, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether the event is taken.

If Core power is removed while a Halting debug event is pending, it is lost. However, it might become pending again when the Core is powered back on and Cold reset.

EDESR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| Debug         | `0x020`    | EDESR        |

Accessible as follows:

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are RO.
- Otherwise, accesses to this register are RW.
