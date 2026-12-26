##### ​H9.3.43
TRCIMSPEC0, Trace IMP DEF Register 0

##### H9.3.43 TRCIMSPEC0, Trace IMP DEF Register 0

The TRCIMSPEC0 characteristics are:

Purpose  
TRCIMSPEC0 shows the presence of any <span class="small">IMPLEMENTATION DEFINED</span> features, and provides an interface to enable the features that are provided.

<!-- -->

Configuration  
External register TRCIMSPEC0 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-45-TRCIMSPEC0--Trace-IMP-DEF-Register-0?lang=en#reg_aarch64_trcimspec0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-45-TRCIMSPEC0--Trace-IMP-DEF-Register-0?lang=en#reg_aarch64_trcimspec0">TRCIMSPEC0[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCIMSPEC0 are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCIMSPEC0 is a 32-bit register.

###### Field descriptions

<div id="ext_trcimspec0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8adb4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8adb4" />

</div>

<span id="field_ext_trcimspec0_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trcimspec0_fieldset_0_en">EN, bits \[7:4\]</span>  
<span id="field_ext_trcimspec0_fieldset_0_en_en">When TRCIMSPEC0.SUPPORT != `'0000'`:</span>  
Enable. Controls whether the <span class="small">IMPLEMENTATION DEFINED</span> features are enabled.

| **EN**   | **Meaning**                                                                                                                                                                                        |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'` | The <span class="small">IMPLEMENTATION DEFINED</span> features are not enabled. The trace unit must behave as if the <span class="small">IMPLEMENTATION DEFINED</span> features are not supported. |
| `'0001'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |
| `'0010'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |
| `'0011'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |
| `'0100'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |
| `'0101'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |
| `'0110'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |
| `'0111'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |
| `'1000'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |
| `'1001'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |
| `'1010'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |
| `'1011'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |
| `'1100'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |
| `'1101'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |
| `'1110'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |
| `'1111'` | The trace unit behavior is <span class="small">IMPLEMENTATION DEFINED</span>.                                                                                                                      |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to `'0000'`.

<span id="field_ext_trcimspec0_fieldset_0_en_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcimspec0_fieldset_0_support">SUPPORT, bits \[3:0\]</span>  
Indicates whether the implementation supports <span class="small">IMPLEMENTATION DEFINED</span> features.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SUPPORT** | **Meaning**                                                                  |
|-------------|------------------------------------------------------------------------------|
| `'0000'`    | No <span class="small">IMPLEMENTATION DEFINED</span> features are supported. |
| `'0001'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |
| `'0010'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |
| `'0011'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |
| `'0100'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |
| `'0101'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |
| `'0110'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |
| `'0111'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |
| `'1000'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |
| `'1001'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |
| `'1010'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |
| `'1011'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |
| `'1100'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |
| `'1101'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |
| `'1110'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |
| `'1111'`    | <span class="small">IMPLEMENTATION DEFINED</span> features are supported.    |

Use of nonzero values requires written permission from Arm.

Access to this field is RO.

###### Accessing TRCIMSPEC0

TRCIMSPEC0 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0x1C0`    | TRCIMSPEC0   |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.
