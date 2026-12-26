##### ​H9.4.1
TRBAUTHSTATUS, Authentication Status Register

##### H9.4.1 TRBAUTHSTATUS, Authentication Status Register

The TRBAUTHSTATUS characteristics are:

Purpose  
Provides information about the state of the <span class="small">IMPLEMENTATION DEFINED</span> authentication interface for debug.

For additional information, see the CoreSight Architecture Specification.

<!-- -->

Configuration  
TRBAUTHSTATUS is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBAUTHSTATUS are <span class="small">RES0</span>.

<!-- -->

Attributes  
TRBAUTHSTATUS is a 32-bit register.

###### Field descriptions

<div id="ext_trbauthstatus_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ac7?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ac7" />

</div>

<span id="field_ext_trbauthstatus_fieldset_0_reserved">Bits \[31:28\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trbauthstatus_fieldset_0_rtnid">RTNID, bits \[27:26\]</span>  
Root non-invasive debug.

| **RTNID** | **Meaning**      |
|-----------|------------------|
| `'00'`    | Not implemented. |

<!-- -->

<span id="field_ext_trbauthstatus_fieldset_0_rtid">RTID, bits \[25:24\]</span>  
Root invasive debug.

This field has the same value as <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_ext_dbgauthstatus_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_ext_dbgauthstatus_el1">DBGAUTHSTATUS_EL1</a>.RTID.

<!-- -->

<span id="field_ext_TRBAUTHSTATUS_fieldset_0_Reserved">Bits \[23:16\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trbauthstatus_fieldset_0_rlnid">RLNID, bits \[15:14\]</span>  
Realm non-invasive debug.

| **RLNID** | **Meaning**      |
|-----------|------------------|
| `'00'`    | Not implemented. |

<!-- -->

<span id="field_ext_trbauthstatus_fieldset_0_rlid">RLID, bits \[13:12\]</span>  
Realm invasive debug.

This field has the same value as <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_ext_dbgauthstatus_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_ext_dbgauthstatus_el1">DBGAUTHSTATUS_EL1</a>.RLID.

<!-- -->

Bits \[11:8\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_trbauthstatus_fieldset_0_snid">SNID, bits \[7:6\]</span>  
Secure non-invasive debug.

| **SNID** | **Meaning**      |
|----------|------------------|
| `'00'`   | Not implemented. |

<!-- -->

<span id="field_ext_trbauthstatus_fieldset_0_sid">SID, bits \[5:4\]</span>  
Secure invasive debug.

This field has the same value as <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_ext_dbgauthstatus_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_ext_dbgauthstatus_el1">DBGAUTHSTATUS_EL1</a>.SID.

<!-- -->

<span id="field_ext_trbauthstatus_fieldset_0_nsnid">NSNID, bits \[3:2\]</span>  
Non-secure non-invasive debug.

| **NSNID** | **Meaning**      |
|-----------|------------------|
| `'00'`    | Not implemented. |

<!-- -->

<span id="field_ext_trbauthstatus_fieldset_0_nsid">NSID, bits \[1:0\]</span>  
Non-secure invasive debug.

This field has the same value as <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_ext_dbgauthstatus_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_ext_dbgauthstatus_el1">DBGAUTHSTATUS_EL1</a>.NSID.

###### Accessing TRBAUTHSTATUS

TRBAUTHSTATUS can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance**  |
|---------------|------------|---------------|
| TRBE          | `0xFB8`    | TRBAUTHSTATUS |

Accessible as follows:

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
