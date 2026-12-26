##### ​H9.2.1
DBGAUTHSTATUS_EL1, Debug Authentication Status Register

##### H9.2.1 DBGAUTHSTATUS_EL1, Debug Authentication Status Register

The DBGAUTHSTATUS_EL1 characteristics are:

Purpose  
Provides information about the state of the <span class="small">IMPLEMENTATION DEFINED</span> authentication interface for debug.

<!-- -->

Configuration  
External register DBGAUTHSTATUS_EL1 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_aarch64_dbgauthstatus_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_aarch64_dbgauthstatus_el1">DBGAUTHSTATUS_EL1[31:0]</a>.

External register DBGAUTHSTATUS_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-1-DBGAUTHSTATUS--Debug-Authentication-Status-register?lang=en#reg_aarch32_dbgauthstatus" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-1-DBGAUTHSTATUS--Debug-Authentication-Status-register?lang=en#reg_aarch32_dbgauthstatus">DBGAUTHSTATUS[31:0]</a>.

When FEAT_DoPD is implemented, DBGAUTHSTATUS_EL1 is in the Core power domain. Otherwise, DBGAUTHSTATUS_EL1 is in the Debug power domain.

<!-- -->

Attributes  
DBGAUTHSTATUS_EL1 is a 32-bit register.

###### Field descriptions

<div id="ext_dbgauthstatus_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aacd?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aacd" />

</div>

<span id="field_ext_dbgauthstatus_el1_fieldset_0_reserved">Bits \[31:28\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_dbgauthstatus_el1_fieldset_0_rtnid">RTNID, bits \[27:26\]</span>  
Root non-invasive debug.

This field has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_aarch64_dbgauthstatus_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_aarch64_dbgauthstatus_el1">DBGAUTHSTATUS_EL1</a>.RTID.

<!-- -->

<span id="field_ext_dbgauthstatus_el1_fieldset_0_rtid">RTID, bits \[25:24\]</span>  
Root invasive debug.

<table>
<thead>
<tr class="header">
<th><strong>RTID</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'00'</code></p></td>
<td><p>Not implemented.</p></td>
</tr>
<tr class="even">
<td><p><code>'10'</code></p></td>
<td><p>Implemented and disabled.</p>
<p><code>ExternalRootInvasiveDebugEnabled()</code> == FALSE.</p></td>
</tr>
<tr class="odd">
<td><p><code>'11'</code></p></td>
<td><p>Implemented and enabled.</p>
<p><code>ExternalRootInvasiveDebugEnabled()</code> == TRUE.</p></td>
</tr>
</tbody>
</table>

All other values are reserved.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is not implemented, the only permitted value is `'00'`.

<!-- -->

<span id="field_ext_DBGAUTHSTATUS_EL1_fieldset_0_Reserved">Bits \[23:16\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_dbgauthstatus_el1_fieldset_0_rlnid">RLNID, bits \[15:14\]</span>  
Realm non-invasive debug.

This field has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_aarch64_dbgauthstatus_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_aarch64_dbgauthstatus_el1">DBGAUTHSTATUS_EL1</a>.RLID.

<!-- -->

<span id="field_ext_dbgauthstatus_el1_fieldset_0_rlid">RLID, bits \[13:12\]</span>  
Realm invasive debug.

<table>
<thead>
<tr class="header">
<th><strong>RLID</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'00'</code></p></td>
<td><p>Not implemented.</p></td>
</tr>
<tr class="even">
<td><p><code>'10'</code></p></td>
<td><p>Implemented and disabled.</p>
<p><code>ExternalRealmInvasiveDebugEnabled()</code> == FALSE.</p></td>
</tr>
<tr class="odd">
<td><p><code>'11'</code></p></td>
<td><p>Implemented and enabled.</p>
<p><code>ExternalRealmInvasiveDebugEnabled()</code> == TRUE.</p></td>
</tr>
</tbody>
</table>

All other values are reserved.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is not implemented, the only permitted value is `'00'`.

<!-- -->

Bits \[11:8\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_ext_dbgauthstatus_el1_fieldset_0_snid">SNID, bits \[7:6\]</span>  
<span id="field_ext_dbgauthstatus_el1_fieldset_0_snid_snid">When FEAT_Debugv8p4 is implemented:</span>  
Secure non-invasive debug.

This field has the same value as DBGAUTHSTATUS_EL1.SID.

<span id="field_ext_DBGAUTHSTATUS_EL1_fieldset_0_SNID_SNID">Otherwise:</span>  
Secure non-invasive debug.

| **SNID** | **Meaning**                                                                   |
|----------|-------------------------------------------------------------------------------|
| `'00'`   | Secure state is not implemented.                                              |
| `'10'`   | Implemented and disabled. `ExternalSecureNoninvasiveDebugEnabled()` == FALSE. |
| `'11'`   | Implemented and enabled. `ExternalSecureNoninvasiveDebugEnabled()` == TRUE.   |

All other values are reserved.

<!-- -->

<span id="field_ext_dbgauthstatus_el1_fieldset_0_sid">SID, bits \[5:4\]</span>  
Secure invasive debug.

| **SID** | **Meaning**                                                                |
|---------|----------------------------------------------------------------------------|
| `'00'`  | Secure state is not implemented.                                           |
| `'10'`  | Implemented and disabled. `ExternalSecureInvasiveDebugEnabled()` == FALSE. |
| `'11'`  | Implemented and enabled. `ExternalSecureInvasiveDebugEnabled()` == TRUE.   |

All other values are reserved.

<!-- -->

<span id="fieldset_ext_dbgauthstatus_el1_fieldset_0_nsnid">NSNID, bits \[3:2\]</span>  
<span id="field_ext_dbgauthstatus_el1_fieldset_0_nsnid_nsnid">When FEAT_Debugv8p4 is implemented:</span>  
Non-secure non-invasive debug.

| **NSNID** | **Meaning**                                                           |
|-----------|-----------------------------------------------------------------------|
| `'00'`    | Non-secure state is not implemented.                                  |
| `'11'`    | Implemented and enabled. `ExternalNoninvasiveDebugEnabled()` == TRUE. |

All other values are reserved.

<span id="field_ext_DBGAUTHSTATUS_EL1_fieldset_0_NSNID_NSNID">Otherwise:</span>  
Non-secure non-invasive debug.

| **NSNID** | **Meaning**                                                             |
|-----------|-------------------------------------------------------------------------|
| `'00'`    | Non-secure state is not implemented.                                    |
| `'10'`    | Implemented and disabled. `ExternalNoninvasiveDebugEnabled()` == FALSE. |
| `'11'`    | Implemented and enabled. `ExternalNoninvasiveDebugEnabled()` == TRUE.   |

All other values are reserved.

<!-- -->

<span id="field_ext_dbgauthstatus_el1_fieldset_0_nsid">NSID, bits \[1:0\]</span>  
Non-secure invasive debug.

| **NSID** | **Meaning**                                                          |
|----------|----------------------------------------------------------------------|
| `'00'`   | Non-secure state is not implemented.                                 |
| `'10'`   | Implemented and disabled. `ExternalInvasiveDebugEnabled()` == FALSE. |
| `'11'`   | Implemented and enabled. `ExternalInvasiveDebugEnabled()` == TRUE.   |

All other values are reserved.

###### Accessing DBGAUTHSTATUS_EL1

DBGAUTHSTATUS_EL1 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance**      |
|---------------|------------|-------------------|
| Debug         | `0xFB8`    | DBGAUTHSTATUS_EL1 |

Accessible as follows:

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
