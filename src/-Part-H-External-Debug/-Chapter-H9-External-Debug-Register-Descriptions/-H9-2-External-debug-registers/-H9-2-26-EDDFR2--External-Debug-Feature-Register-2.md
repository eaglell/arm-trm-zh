##### ​H9.2.26
EDDFR2, External Debug Feature Register 2

##### H9.2.26 EDDFR2, External Debug Feature Register 2

The EDDFR2 characteristics are:

Purpose  
Provides top-level information about the debug system in AArch64.

<!-- -->

Configuration  
There are no configuration notes.

<!-- -->

Attributes  
EDDFR2 is a 64-bit register.

###### Field descriptions

<div id="ext_eddfr2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b5b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b5b" />

</div>

<span id="field_ext_eddfr2_fieldset_0_reserved">Bits \[63:28\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_eddfr2_fieldset_0_trbe_exc">TRBE_EXC, bits \[27:24\]</span>  
This field either has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-83-ID-AA64DFR2-EL1--AArch64-Debug-Feature-Register-2?lang=en#reg_aarch64_id_aa64dfr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-83-ID-AA64DFR2-EL1--AArch64-Debug-Feature-Register-2?lang=en#reg_aarch64_id_aa64dfr2_el1">ID_AA64DFR2_EL1</a>.TRBE_EXC or reads as zero.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_ext_eddfr2_fieldset_0_spe_nvm">SPE_nVM, bits \[23:20\]</span>  
This field either has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-83-ID-AA64DFR2-EL1--AArch64-Debug-Feature-Register-2?lang=en#reg_aarch64_id_aa64dfr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-83-ID-AA64DFR2-EL1--AArch64-Debug-Feature-Register-2?lang=en#reg_aarch64_id_aa64dfr2_el1">ID_AA64DFR2_EL1</a>.SPE_nVM or reads as zero.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_ext_eddfr2_fieldset_0_spe_exc">SPE_EXC, bits \[19:16\]</span>  
This field either has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-83-ID-AA64DFR2-EL1--AArch64-Debug-Feature-Register-2?lang=en#reg_aarch64_id_aa64dfr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-83-ID-AA64DFR2-EL1--AArch64-Debug-Feature-Register-2?lang=en#reg_aarch64_id_aa64dfr2_el1">ID_AA64DFR2_EL1</a>.SPE_EXC or reads as zero.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

<!-- -->

<span id="field_ext_EDDFR2_fieldset_0_Reserved">Bits \[15:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_eddfr2_fieldset_0_bwe">BWE, bits \[7:4\]</span>  
Breakpoints and watchpoint enhancements.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **BWE**  | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'` | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-2-DBGBCR-n--EL1--Debug-Breakpoint-Control-Registers--n---0---63?lang=en#reg_aarch64_dbgbcrn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-2-DBGBCR-n--EL1--Debug-Breakpoint-Control-Registers--n---0---63?lang=en#reg_aarch64_dbgbcrn_el1">DBGBCR&lt;n&gt;_EL1</a>.MASK and address mismatch breakpoints are not implemented. |
| `'0001'` | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-2-DBGBCR-n--EL1--Debug-Breakpoint-Control-Registers--n---0---63?lang=en#reg_aarch64_dbgbcrn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-2-DBGBCR-n--EL1--Debug-Breakpoint-Control-Registers--n---0---63?lang=en#reg_aarch64_dbgbcrn_el1">DBGBCR&lt;n&gt;_EL1</a>.MASK and address mismatch breakpoints are implemented.     |
| `'0010'` | As `'0001'`, and address mismatch watchpoints are implemented.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_bwe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_bwe">FEAT_BWE</a> implements the functionality identified by the value `'0001'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_bwe2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_bwe2">FEAT_BWE2</a> implements the functionality identified by the value `'0010'`.

From Armv9.5, the value `'0001'` is not permitted.

In an implementation that supports AArch64, this field has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-83-ID-AA64DFR2-EL1--AArch64-Debug-Feature-Register-2?lang=en#reg_aarch64_id_aa64dfr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-83-ID-AA64DFR2-EL1--AArch64-Debug-Feature-Register-2?lang=en#reg_aarch64_id_aa64dfr2_el1">ID_AA64DFR2_EL1</a>.BWE.

Access to this field is RO.

<!-- -->

<span id="field_ext_eddfr2_fieldset_0_step">STEP, bits \[3:0\]</span>  
This field either has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-83-ID-AA64DFR2-EL1--AArch64-Debug-Feature-Register-2?lang=en#reg_aarch64_id_aa64dfr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-83-ID-AA64DFR2-EL1--AArch64-Debug-Feature-Register-2?lang=en#reg_aarch64_id_aa64dfr2_el1">ID_AA64DFR2_EL1</a>.STEP or reads as zero.

This field has an <span class="small">IMPLEMENTATION DEFINED</span> value.

Access to this field is RO.

###### Accessing EDDFR2

EDDFR2 can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** |
|---------------|------------|--------------|
| Debug         | `0xD50`    | EDDFR2       |

Accessible as follows:

- When IsCorePowered(), !DoubleLockStatus(), and (!IsZero(EDDFR2()) or !OSLockStatus()), accesses to this register are RO.
- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are <span class="small">IMPLEMENTATION DEFINED</span>.
