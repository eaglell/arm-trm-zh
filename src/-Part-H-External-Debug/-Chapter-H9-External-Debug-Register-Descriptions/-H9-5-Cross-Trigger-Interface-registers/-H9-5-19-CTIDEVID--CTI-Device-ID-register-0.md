##### ​H9.5.19
CTIDEVID, CTI Device ID register 0

##### H9.5.19 CTIDEVID, CTI Device ID register 0

The CTIDEVID characteristics are:

Purpose  
Describes the CTI component to the debugger.

<!-- -->

Configuration  
CTIDEVID is in the Debug power domain.

<!-- -->

Attributes  
CTIDEVID is a 32-bit register.

###### Field descriptions

<div id="ext_ctidevid_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b24d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b24d" />

</div>

<span id="field_ext_ctidevid_fieldset_0_reserved">Bits \[31:26\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_ctidevid_fieldset_0_inout">INOUT, bits \[25:24\]</span>  
Input/output options. Indicates presence of the input gate. If the CTM is not implemented or CTIv2 is not implemented, this field is RAZ.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **INOUT** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'00'`    | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-23-CTIGATE--CTI-Channel-Gate-Enable-register?lang=en#reg_ext_ctigate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-23-CTIGATE--CTI-Channel-Gate-Enable-register?lang=en#reg_ext_ctigate">CTIGATE</a> does not mask propagation of input events from external channels. |
| `'01'`    | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-23-CTIGATE--CTI-Channel-Gate-Enable-register?lang=en#reg_ext_ctigate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-23-CTIGATE--CTI-Channel-Gate-Enable-register?lang=en#reg_ext_ctigate">CTIGATE</a> masks propagation of input events from external channels.         |

All other values are reserved.

Access to this field is RO.

<!-- -->

<span id="field_ext_CTIDEVID_fieldset_0_Reserved">Bits \[23:22\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_ctidevid_fieldset_0_numchan">NUMCHAN, bits \[21:16\]</span>  
Number of ECT channels implemented. For Armv8, valid values are:

- `'000011'` 3 channels (0..2) implemented.
- `'000100'` 4 channels (0..3) implemented.
- `'000101'` 5 channels (0..4) implemented.
- `'000110'` 6 channels (0..5) implemented.

and so on up to `'100000'`, 32 channels (0..31) implemented.

All other values are reserved.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

Bits \[15:14\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_ctidevid_fieldset_0_numtrig">NUMTRIG, bits \[13:8\]</span>  
Upper bound for number of triggers. The indices of all implemented input and output triggers are less than this value.

There is no guarantee that all of the input and output triggers, including the highest numbered, are connected to any components, or that the implementation of input and output triggers is symmetrical.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

Bits \[7:5\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_ctidevid_fieldset_0_extmuxnum">EXTMUXNUM, bits \[4:0\]</span>  
Number of multiplexers available on triggers. This value is used in conjunction with External Control register, <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-1-ASICCTL--CTI-External-Multiplexer-Control-register?lang=en#reg_ext_asicctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-1-ASICCTL--CTI-External-Multiplexer-Control-register?lang=en#reg_ext_asicctl">ASICCTL</a>.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

###### Accessing CTIDEVID

CTIDEVID can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| CTI           | `0xFC8`    | CTIDEVID     |

Accesses to this register are RO.
