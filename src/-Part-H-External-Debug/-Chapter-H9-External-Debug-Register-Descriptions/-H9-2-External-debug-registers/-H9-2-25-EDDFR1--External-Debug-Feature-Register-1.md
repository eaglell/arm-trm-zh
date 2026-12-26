##### ​H9.2.25
EDDFR1, External Debug Feature Register 1

##### H9.2.25 EDDFR1, External Debug Feature Register 1

The EDDFR1 characteristics are:

Purpose  
Provides top-level information about the debug system in AArch64.

<!-- -->

Configuration  
There are no configuration notes.

<!-- -->

Attributes  
EDDFR1 is a 64-bit register.

###### Field descriptions

<div id="ext_eddfr1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed89895?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed89895" />

</div>

<span id="fieldset_ext_eddfr1_fieldset_0_abl_cmps">ABL_CMPs, bits \[63:56\]</span>  
<span id="field_ext_eddfr1_fieldset_0_abl_cmps_abl_cmps">When FEAT_ABLE is implemented:</span>  
Number of breakpoints that support address linking, minus 1.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **ABL_CMPs** | **Meaning**                                                 |
|--------------|-------------------------------------------------------------|
| `0x00..0x3F` | Number of breakpoints that support address linking minus 1. |

All other values are reserved.

The number of breakpoints that support address linking is never more than either the number of breakpoints or the number of watchpoints.

In an implementation that supports AArch64, this field has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-82-ID-AA64DFR1-EL1--AArch64-Debug-Feature-Register-1?lang=en#reg_aarch64_id_aa64dfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-82-ID-AA64DFR1-EL1--AArch64-Debug-Feature-Register-1?lang=en#reg_aarch64_id_aa64dfr1_el1">ID_AA64DFR1_EL1</a>.ABL_CMPs.

Access to this field is RO.

<span id="field_ext_eddfr1_fieldset_0_abl_cmps_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_eddfr1_fieldset_0_dpfzs">DPFZS, bits \[55:52\]</span>  
This field either has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-82-ID-AA64DFR1-EL1--AArch64-Debug-Feature-Register-1?lang=en#reg_aarch64_id_aa64dfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-82-ID-AA64DFR1-EL1--AArch64-Debug-Feature-Register-1?lang=en#reg_aarch64_id_aa64dfr1_el1">ID_AA64DFR1_EL1</a>.DPFZS or reads as zero.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_ext_eddfr1_fieldset_0_ebep">EBEP, bits \[51:48\]</span>  
This field either has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-82-ID-AA64DFR1-EL1--AArch64-Debug-Feature-Register-1?lang=en#reg_aarch64_id_aa64dfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-82-ID-AA64DFR1-EL1--AArch64-Debug-Feature-Register-1?lang=en#reg_aarch64_id_aa64dfr1_el1">ID_AA64DFR1_EL1</a>.EBEP or reads as zero.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_ext_eddfr1_fieldset_0_ite">ITE, bits \[47:44\]</span>  
This field either has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-82-ID-AA64DFR1-EL1--AArch64-Debug-Feature-Register-1?lang=en#reg_aarch64_id_aa64dfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-82-ID-AA64DFR1-EL1--AArch64-Debug-Feature-Register-1?lang=en#reg_aarch64_id_aa64dfr1_el1">ID_AA64DFR1_EL1</a>.ITE or reads as zero.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_ext_eddfr1_fieldset_0_able">ABLE, bits \[43:40\]</span>  
Address Breakpoint Linking Extension.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **ABLE** | **Meaning**                                           |
|----------|-------------------------------------------------------|
| `'0000'` | Address Breakpoint Linking Extension not implemented. |
| `'0001'` | Address Breakpoint Linking Extension implemented.     |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_able" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_able">FEAT_ABLE</a> implements the functionality identified by the value `'0001'`.

In an implementation that supports AArch64, this field has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-82-ID-AA64DFR1-EL1--AArch64-Debug-Feature-Register-1?lang=en#reg_aarch64_id_aa64dfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-82-ID-AA64DFR1-EL1--AArch64-Debug-Feature-Register-1?lang=en#reg_aarch64_id_aa64dfr1_el1">ID_AA64DFR1_EL1</a>.ABLE.

Access to this field is RO.

<!-- -->

<span id="field_ext_eddfr1_fieldset_0_pmicntr">PMICNTR, bits \[39:36\]</span>  
This field either has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-82-ID-AA64DFR1-EL1--AArch64-Debug-Feature-Register-1?lang=en#reg_aarch64_id_aa64dfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-82-ID-AA64DFR1-EL1--AArch64-Debug-Feature-Register-1?lang=en#reg_aarch64_id_aa64dfr1_el1">ID_AA64DFR1_EL1</a>.PMICNTR or reads as zero.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_ext_eddfr1_fieldset_0_spmu">SPMU, bits \[35:32\]</span>  
This field either has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-82-ID-AA64DFR1-EL1--AArch64-Debug-Feature-Register-1?lang=en#reg_aarch64_id_aa64dfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-82-ID-AA64DFR1-EL1--AArch64-Debug-Feature-Register-1?lang=en#reg_aarch64_id_aa64dfr1_el1">ID_AA64DFR1_EL1</a>.SPMU or reads as zero.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_ext_eddfr1_fieldset_0_ctx_cmps">CTX_CMPs, bits \[31:24\]</span>  
Context-aware breakpoints.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **CTX_CMPs** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `0x00`       | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-24-EDDFR--External-Debug-Feature-Register?lang=en#reg_ext_eddfr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-24-EDDFR--External-Debug-Feature-Register?lang=en#reg_ext_eddfr">EDDFR</a>.CTX_CMPs is the number of context-aware breakpoints, minus 1. |
| `0x01..0x3F` | Number of context-aware breakpoints minus 1.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |

All other values are reserved.

The value of this field is never greater than EDDFR1.BRPs.

In an implementation that supports AArch64, this field has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-82-ID-AA64DFR1-EL1--AArch64-Debug-Feature-Register-1?lang=en#reg_aarch64_id_aa64dfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-82-ID-AA64DFR1-EL1--AArch64-Debug-Feature-Register-1?lang=en#reg_aarch64_id_aa64dfr1_el1">ID_AA64DFR1_EL1</a>.CTX_CMPs.

Access to this field is RO.

<!-- -->

<span id="field_ext_eddfr1_fieldset_0_wrps">WRPs, bits \[23:16\]</span>  
Watchpoints.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **WRPs**     | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `0x00`       | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-24-EDDFR--External-Debug-Feature-Register?lang=en#reg_ext_eddfr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-24-EDDFR--External-Debug-Feature-Register?lang=en#reg_ext_eddfr">EDDFR</a>.WRPs is the number of watchpoints, minus 1. |
| `0x01..0x3F` | Number of watchpoints minus 1.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |

All other values are reserved.

In an implementation that supports AArch64, this field has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-82-ID-AA64DFR1-EL1--AArch64-Debug-Feature-Register-1?lang=en#reg_aarch64_id_aa64dfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-82-ID-AA64DFR1-EL1--AArch64-Debug-Feature-Register-1?lang=en#reg_aarch64_id_aa64dfr1_el1">ID_AA64DFR1_EL1</a>.WRPs.

Access to this field is RO.

<!-- -->

<span id="field_ext_eddfr1_fieldset_0_brps">BRPs, bits \[15:8\]</span>  
Breakpoints.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **BRPs**     | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `0x00`       | <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-24-EDDFR--External-Debug-Feature-Register?lang=en#reg_ext_eddfr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-24-EDDFR--External-Debug-Feature-Register?lang=en#reg_ext_eddfr">EDDFR</a>.BRPs is the number of breakpoints, minus 1. |
| `0x01..0x3F` | Number of breakpoints minus 1.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |

All other values are reserved.

In an implementation that supports AArch64, this field has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-82-ID-AA64DFR1-EL1--AArch64-Debug-Feature-Register-1?lang=en#reg_aarch64_id_aa64dfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-82-ID-AA64DFR1-EL1--AArch64-Debug-Feature-Register-1?lang=en#reg_aarch64_id_aa64dfr1_el1">ID_AA64DFR1_EL1</a>.BRPs.

Access to this field is RO.

<!-- -->

<span id="field_ext_eddfr1_fieldset_0_syspmuid">SYSPMUID, bits \[7:0\]</span>  
This field either has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-82-ID-AA64DFR1-EL1--AArch64-Debug-Feature-Register-1?lang=en#reg_aarch64_id_aa64dfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-82-ID-AA64DFR1-EL1--AArch64-Debug-Feature-Register-1?lang=en#reg_aarch64_id_aa64dfr1_el1">ID_AA64DFR1_EL1</a>.SYSPMUID or reads as zero.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

###### Accessing EDDFR1

EDDFR1 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| Debug         | `0xD48`    | EDDFR1       |

Accessible as follows:

- When IsCorePowered(), !DoubleLockStatus(), and (!IsZero(EDDFR1()) or !OSLockStatus()), accesses to this register are RO.
- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are <span class="small">IMPLEMENTATION DEFINED</span>.
