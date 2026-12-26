##### ​H9.5.17
CTIDEVARCH, CTI Device Architecture register

##### H9.5.17 CTIDEVARCH, CTI Device Architecture register

The CTIDEVARCH characteristics are:

Purpose  
Identifies the programmers’ model architecture of the CTI component.

<!-- -->

Configuration  
CTIDEVARCH is in the Debug power domain.

If the CTI is CTIv1, this register is <span class="small">OPTIONAL</span>. If the CTI is CTIv2, this register is mandatory.

Arm recommends that the CTI is CTIv2.

In an Armv8.5 compliant implementation, the CTI must be CTIv2.

If this register is not implemented, <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-15-CTIDEVAFF0--CTI-Device-Affinity-register-0?lang=en#reg_ext_ctidevaff0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-15-CTIDEVAFF0--CTI-Device-Affinity-register-0?lang=en#reg_ext_ctidevaff0">CTIDEVAFF0</a> and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-16-CTIDEVAFF1--CTI-Device-Affinity-register-1?lang=en#reg_ext_ctidevaff1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-16-CTIDEVAFF1--CTI-Device-Affinity-register-1?lang=en#reg_ext_ctidevaff1">CTIDEVAFF1</a> are also not implemented.

<!-- -->

Attributes  
CTIDEVARCH is a 32-bit register.

###### Field descriptions

<div id="ext_ctidevarch_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae43?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae43" />

</div>

<span id="field_ext_ctidevarch_fieldset_0_architect">ARCHITECT, bits \[31:21\]</span>  
Defines the architect of the component. For CTI, this is Arm Limited.

Bits \[31:28\] are the JEP106 continuation code, `'0100'`.

Bits \[27:21\] are the JEP106 identification code, `'0111011'`.

Reads as `'01000111011'`.

Access to this field is RO.

<!-- -->

<span id="field_ext_ctidevarch_fieldset_0_present">PRESENT, bit \[20\]</span>  
DEVARCH presence. Indicates that the CTIDEVARCH register provides architecture information.

Reads as `'1'`.

Access to this field is RO.

<!-- -->

<span id="field_ext_ctidevarch_fieldset_0_revision">REVISION, bits \[19:16\]</span>  
Revision. Defines the architecture revision of the component.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **REVISION** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`     | First revision.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `'0001'`     | As `'0000'`, and also adds support for <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-18-CTIDEVCTL--CTI-Device-Control-register?lang=en#reg_ext_ctidevctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-5-Cross-Trigger-Interface-registers/-H9-5-18-CTIDEVCTL--CTI-Device-Control-register?lang=en#reg_ext_ctidevctl">CTIDEVCTL</a>. |

All other values are reserved.

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd">FEAT_DoPD</a> is implemented, the value `'0000'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_ext_ctidevarch_fieldset_0_archid">ARCHID, bits \[15:0\]</span>  
Defines this part to be an Armv8 debug component. For architectures defined by Arm this is further subdivided.

For CTI:

- Bits \[15:12\] are the architecture version, `0x1`.
- Bits \[11:0\] are the architecture part number, `0xA14`.

This corresponds to CTI architecture version CTIv2.

Reads as `0x1A14`.

Access to this field is RO.

###### Accessing CTIDEVARCH

CTIDEVARCH can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| CTI           | `0xFBC`    | CTIDEVARCH   |

Accesses to this register are RO.
