##### ​I5.3.1
PMAUTHSTATUS, Performance Monitors Authentication Status
register

##### I5.3.1 PMAUTHSTATUS, Performance Monitors Authentication Status register

The PMAUTHSTATUS characteristics are:

Purpose  
Provides information about the state of the <span class="small">IMPLEMENTATION DEFINED</span> authentication interface for Performance Monitors.

<!-- -->

Configuration  
This register is present only when FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented. Otherwise, direct accesses to PMAUTHSTATUS are <span class="small">RES0</span>.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd">FEAT_DoPD</a> is implemented, this register is in the Core power domain. If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_dopd">FEAT_DoPD</a> is not implemented, this register is in the Debug power domain.

This register is <span class="small">OPTIONAL</span> and is required for CoreSight compliance. Arm recommends that this register is implemented.

<!-- -->

Attributes  
PMAUTHSTATUS is a 32-bit register.

###### Field descriptions

<div id="pmu_pmauthstatus_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab2e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab2e" />

</div>

<span id="field_pmu_pmauthstatus_fieldset_0_reserved">Bits \[31:28\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_pmu_pmauthstatus_fieldset_0_rtnid">RTNID, bits \[27:26\]</span>  
Root non-invasive debug.

This field has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_aarch64_dbgauthstatus_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_aarch64_dbgauthstatus_el1">DBGAUTHSTATUS_EL1</a>.RTNID.

<!-- -->

<span id="field_pmu_pmauthstatus_fieldset_0_rtid">RTID, bits \[25:24\]</span>  
Root invasive debug.

| **RTID** | **Meaning**      |
|----------|------------------|
| `'00'`   | Not implemented. |

<!-- -->

<span id="field_PMU_PMAUTHSTATUS_fieldset_0_Reserved">Bits \[23:16\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_pmu_pmauthstatus_fieldset_0_rlnid">RLNID, bits \[15:14\]</span>  
Realm non-invasive debug.

This field has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_aarch64_dbgauthstatus_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_aarch64_dbgauthstatus_el1">DBGAUTHSTATUS_EL1</a>.RLNID.

<!-- -->

<span id="field_pmu_pmauthstatus_fieldset_0_rlid">RLID, bits \[13:12\]</span>  
Realm invasive debug.

| **RLID** | **Meaning**      |
|----------|------------------|
| `'00'`   | Not implemented. |

<!-- -->

Bits \[11:8\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_pmu_pmauthstatus_fieldset_0_snid">SNID, bits \[7:6\]</span>  
Holds the same value as <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_ext_dbgauthstatus_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_ext_dbgauthstatus_el1">DBGAUTHSTATUS_EL1</a>.SNID.

<!-- -->

<span id="field_pmu_pmauthstatus_fieldset_0_sid">SID, bits \[5:4\]</span>  
Secure invasive debug.

| **SID** | **Meaning**      |
|---------|------------------|
| `'00'`  | Not implemented. |

All other values are reserved.

Access to this field is RO.

<!-- -->

<span id="field_pmu_pmauthstatus_fieldset_0_nsnid">NSNID, bits \[3:2\]</span>  
Holds the same value as <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_ext_dbgauthstatus_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-1-DBGAUTHSTATUS-EL1--Debug-Authentication-Status-Register?lang=en#reg_ext_dbgauthstatus_el1">DBGAUTHSTATUS_EL1</a>.NSNID.

<!-- -->

<span id="field_pmu_pmauthstatus_fieldset_0_nsid">NSID, bits \[1:0\]</span>  
Non-secure invasive debug.

| **NSID** | **Meaning**      |
|----------|------------------|
| `'00'`   | Not implemented. |

All other values are reserved.

Access to this field is RO.

###### Accessing PMAUTHSTATUS

Accesses to this register use the following encodings:

Accessible at offset `0xFB8` from the PMU block

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
