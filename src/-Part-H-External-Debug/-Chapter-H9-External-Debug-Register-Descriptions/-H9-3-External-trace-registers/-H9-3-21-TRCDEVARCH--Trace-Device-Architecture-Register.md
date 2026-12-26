##### ​H9.3.21
TRCDEVARCH, Trace Device Architecture Register

##### H9.3.21 TRCDEVARCH, Trace Device Architecture Register

The TRCDEVARCH characteristics are:

Purpose  
Provides discovery information for the component.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
External register TRCDEVARCH bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-26-TRCDEVARCH--Trace-Device-Architecture-Register?lang=en#reg_aarch64_trcdevarch" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-26-TRCDEVARCH--Trace-Device-Architecture-Register?lang=en#reg_aarch64_trcdevarch">TRCDEVARCH[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCDEVARCH are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCDEVARCH is a 32-bit register.

###### Field descriptions

<div id="ext_trcdevarch_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa30?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa30" />

</div>

<span id="field_ext_trcdevarch_fieldset_0_architect">ARCHITECT, bits \[31:21\]</span>  
Defines the architect of the component. For Trace, this is Arm Limited.

Bits \[31:28\] are the JEP106 continuation code, `'0100'`.

Bits \[27:21\] are the JEP106 identification code, `'0111011'`.

Reads as `'01000111011'`.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcdevarch_fieldset_0_present">PRESENT, bit \[20\]</span>  
DEVARCH presence. Indicates that the TRCDEVARCH register provides architecture information.

Reads as `'1'`.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcdevarch_fieldset_0_revision">REVISION, bits \[19:16\]</span>  
Revision. Defines the architecture revision of the component.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **REVISION** | **Meaning**            |
|--------------|------------------------|
| `'0000'`     | ETEv1.0, FEAT_ETE.     |
| `'0001'`     | ETEv1.1, FEAT_ETEv1p1. |
| `'0010'`     | ETEv1.2, FEAT_ETEv1p2. |
| `'0011'`     | ETEv1.3, FEAT_ETEv1p3. |

All other values are reserved.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcdevarch_fieldset_0_archver">ARCHVER, bits \[15:12\]</span>  
Architecture Version. Defines the architecture version of the component.

| **ARCHVER** | **Meaning** |
|-------------|-------------|
| `'0101'`    | ETEv1.      |

ARCHVER and ARCHPART are also defined as a single field, ARCHID, so that ARCHVER is ARCHID\[15:12\].

This field reads as `0x5`.

Access to this field is RO.

<!-- -->

<span id="field_ext_trcdevarch_fieldset_0_archpart">ARCHPART, bits \[11:0\]</span>  
Architecture Part. Defines the architecture of the component.

| **ARCHPART** | **Meaning**                |
|--------------|----------------------------|
| `0xA13`      | Arm PE trace architecture. |

ARCHVER and ARCHPART are also defined as a single field, ARCHID, so that ARCHPART is ARCHID\[11:0\].

This field reads as `0xA13`.

Access to this field is RO.

###### Accessing TRCDEVARCH

External debugger accesses to this register are unaffected by the OS Lock.

TRCDEVARCH can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0xFBC`    | TRCDEVARCH   |

Accessible as follows:

- When !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
