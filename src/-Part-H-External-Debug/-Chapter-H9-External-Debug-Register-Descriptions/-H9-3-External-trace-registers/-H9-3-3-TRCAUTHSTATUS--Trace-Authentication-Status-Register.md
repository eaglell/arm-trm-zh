##### ​H9.3.3
TRCAUTHSTATUS, Trace Authentication Status Register

##### H9.3.3 TRCAUTHSTATUS, Trace Authentication Status Register

The TRCAUTHSTATUS characteristics are:

Purpose  
Provides information about the state of the <span class="small">IMPLEMENTATION DEFINED</span> authentication interface for debug.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
External register TRCAUTHSTATUS bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-13-TRCAUTHSTATUS--Trace-Authentication-Status-Register?lang=en#reg_aarch64_trcauthstatus" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-13-TRCAUTHSTATUS--Trace-Authentication-Status-Register?lang=en#reg_aarch64_trcauthstatus">TRCAUTHSTATUS[31:0]</a>.

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCAUTHSTATUS are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRCAUTHSTATUS is a 32-bit register.

###### Field descriptions

<div id="ext_trcauthstatus_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a92d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a92d" />

</div>

<span id="field_ext_trcauthstatus_fieldset_0_reserved">Bits \[31:28\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcauthstatus_fieldset_0_rtnid">RTNID, bits \[27:26\]</span>  
Root non-invasive debug.

This field has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_aarch64_dbgauthstatus_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_aarch64_dbgauthstatus_el1">DBGAUTHSTATUS_EL1</a>.RTNID.

<!-- -->

<span id="field_ext_trcauthstatus_fieldset_0_rtid">RTID, bits \[25:24\]</span>  
Root invasive debug.

| **RTID** | **Meaning**      |
|----------|------------------|
| `'00'`   | Not implemented. |

<!-- -->

<span id="field_ext_TRCAUTHSTATUS_fieldset_0_Reserved">Bits \[23:16\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trcauthstatus_fieldset_0_rlnid">RLNID, bits \[15:14\]</span>  
Realm non-invasive debug.

This field has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_aarch64_dbgauthstatus_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_aarch64_dbgauthstatus_el1">DBGAUTHSTATUS_EL1</a>.RLNID.

<!-- -->

<span id="field_ext_trcauthstatus_fieldset_0_rlid">RLID, bits \[13:12\]</span>  
Realm invasive debug.

| **RLID** | **Meaning**      |
|----------|------------------|
| `'00'`   | Not implemented. |

<!-- -->

<span id="field_ext_trcauthstatus_fieldset_0_hnid">HNID, bits \[11:10\]</span>  
Hyp Non-invasive Debug. Indicates whether a separate enable control for EL2 non-invasive debug features is implemented and enabled.

| **HNID** | **Meaning**                                                                                                 |
|----------|-------------------------------------------------------------------------------------------------------------|
| `'00'`   | Separate Hyp non-invasive debug enable not implemented, or EL2 non-invasive debug features not implemented. |
| `'10'`   | Implemented and disabled.                                                                                   |
| `'11'`   | Implemented and enabled.                                                                                    |

All other values are reserved.

This field reads as `'00'`.

<!-- -->

<span id="field_ext_trcauthstatus_fieldset_0_hid">HID, bits \[9:8\]</span>  
Hyp Invasive Debug. Indicates whether a separate enable control for EL2 invasive debug features is implemented and enabled.

| **HID** | **Meaning**                                                                                         |
|---------|-----------------------------------------------------------------------------------------------------|
| `'00'`  | Separate Hyp invasive debug enable not implemented, or EL2 invasive debug features not implemented. |
| `'10'`  | Implemented and disabled.                                                                           |
| `'11'`  | Implemented and enabled.                                                                            |

All other values are reserved.

This field reads as `'00'`.

<!-- -->

<span id="field_ext_trcauthstatus_fieldset_0_snid">SNID, bits \[7:6\]</span>  
Secure Non-invasive Debug. Indicates whether Secure non-invasive debug features are implemented and enabled.

| **SNID** | **Meaning**                                         |
|----------|-----------------------------------------------------|
| `'00'`   | Secure non-invasive debug features not implemented. |
| `'10'`   | Implemented and disabled.                           |
| `'11'`   | Implemented and enabled.                            |

All other values are reserved.

When Secure state is implemented, this field reads as `'10'` or `'11'` depending whether Secure non-invasive debug is enabled.

When Secure state is not implemented, this field reads as `'00'`.

<!-- -->

<span id="field_ext_trcauthstatus_fieldset_0_sid">SID, bits \[5:4\]</span>  
Secure Invasive Debug. Indicates whether Secure invasive debug features are implemented and enabled.

| **SID** | **Meaning**                                     |
|---------|-------------------------------------------------|
| `'00'`  | Secure invasive debug features not implemented. |
| `'10'`  | Implemented and disabled.                       |
| `'11'`  | Implemented and enabled.                        |

All other values are reserved.

This field reads as `'00'`.

<!-- -->

<span id="field_ext_trcauthstatus_fieldset_0_nsnid">NSNID, bits \[3:2\]</span>  
Non-secure Non-invasive Debug. Indicates whether Non-secure non-invasive debug features are implemented and enabled.

| **NSNID** | **Meaning**                                             |
|-----------|---------------------------------------------------------|
| `'00'`    | Non-secure non-invasive debug features not implemented. |
| `'10'`    | Implemented and disabled.                               |
| `'11'`    | Implemented and enabled.                                |

All other values are reserved.

When Non-secure state is implemented, this field reads as `'11'`.

When Non-secure state is not implemented, this field reads as `'00'`.

<!-- -->

<span id="field_ext_trcauthstatus_fieldset_0_nsid">NSID, bits \[1:0\]</span>  
Non-secure Invasive Debug. Indicates whether Non-secure invasive debug features are implemented and enabled.

| **NSID** | **Meaning**                                         |
|----------|-----------------------------------------------------|
| `'00'`   | Non-secure invasive debug features not implemented. |
| `'10'`   | Implemented and disabled.                           |
| `'11'`   | Implemented and enabled.                            |

All other values are reserved.

This field reads as `'00'`.

###### Accessing TRCAUTHSTATUS

For implementations that support multiple access mechanisms, different access mechanisms can return different values for reads of TRCAUTHSTATUS if the authentication signals have changed and that change has not yet been synchronized by a Context synchronization event. This scenario can happen if, for example, the external debugger view is implemented separately from the system instruction view to allow for separate power domains, and so observes changes on the signals differently.

External debugger accesses to this register are unaffected by the OS Lock.

TRCAUTHSTATUS can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance**  |
|---------------|------------|---------------|
| ETE           | `0xFB8`    | TRCAUTHSTATUS |

Accessible as follows:

- When !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
