##### ​H9.4.15
TRBITCTRL, Integration Mode Control Register

##### H9.4.15 TRBITCTRL, Integration Mode Control Register

The TRBITCTRL characteristics are:

Purpose  
A component can use TRBITCTRL to dynamically switch between functional mode and integration mode. In integration mode, topology detection is enabled. After switching to integration mode and performing integration tests or topology detection, reset the system to ensure correct behavior of CoreSight and other connected system components.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
TRBITCTRL is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBITCTRL are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRBITCTRL is a 32-bit register.

###### Field descriptions

<div id="ext_trbitctrl_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89912?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89912" />

</div>

<span id="field_ext_trbitctrl_fieldset_0_reserved">Bits \[31:1\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trbitctrl_fieldset_0_ime">IME, bit \[0\]</span>  
<span id="field_ext_trbitctrl_fieldset_0_ime_ime">When topology detection or integration functionality is implemented:</span>  
Integration Mode Enable.

| **IME** | **Meaning**                                                                                    |
|---------|------------------------------------------------------------------------------------------------|
| `'0'`   | Component functional mode.                                                                     |
| `'1'`   | Component integration mode. Support for topology detection and integration testing is enabled. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_trbitctrl_fieldset_0_ime_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing TRBITCTRL

The PE might ignore a write to TRBITCTRL if any of the following apply:

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-17-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_ext_trblimitr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-17-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_ext_trblimitr_el1">TRBLIMITR_EL1</a>.E == 1 and Trace Buffer Unit is using Self-hosted mode.
- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-17-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_ext_trblimitr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-4-External-Trace-Buffer-registers/-H9-4-17-TRBLIMITR-EL1--Trace-Buffer-Limit-Address-Register?lang=en#reg_ext_trblimitr_el1">TRBLIMITR_EL1</a>.XE == 1 and the Trace Buffer Unit is using External mode.

TRBITCTRL can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| TRBE          | `0xF00`    | TRBITCTRL    |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), or !AllowExternalTraceBufferAccess(addrdesc), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.
