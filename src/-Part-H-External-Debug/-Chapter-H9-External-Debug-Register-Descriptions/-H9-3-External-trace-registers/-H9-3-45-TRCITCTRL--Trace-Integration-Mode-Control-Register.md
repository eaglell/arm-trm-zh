##### ​H9.3.45
TRCITCTRL, Trace Integration Mode Control Register

##### H9.3.45 TRCITCTRL, Trace Integration Mode Control Register

The TRCITCTRL characteristics are:

Purpose  
A component can use TRCITCTRL to dynamically switch between functional mode and integration mode. In integration mode, topology detection is enabled. After switching to integration mode and performing integration tests or topology detection, reset the system to ensure correct behavior of CoreSight and other connected system components.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCITCTRL are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCITCTRL is a 32-bit register.

###### Field descriptions

<div id="ext_trcitctrl_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a4a1?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a4a1" />

</div>

<span id="field_ext_trcitctrl_fieldset_0_reserved">Bits \[31:1\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_trcitctrl_fieldset_0_ime">IME, bit \[0\]</span>  
<span id="field_ext_trcitctrl_fieldset_0_ime_ime">When topology detection or integration functionality is implemented:</span>  
Integration Mode Enable.

| **IME** | **Meaning**                                                                                    |
|---------|------------------------------------------------------------------------------------------------|
| `'0'`   | Component functional mode.                                                                     |
| `'1'`   | Component integration mode. Support for topology detection and integration testing is enabled. |

<span id="field_ext_trcitctrl_fieldset_0_ime_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing TRCITCTRL

External debugger accesses to this register are <span class="small">IMPLEMENTATION DEFINED</span> when the trace unit is not in the Idle state.

TRCITCTRL can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| ETE           | `0xF00`    | TRCITCTRL    |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RW.
