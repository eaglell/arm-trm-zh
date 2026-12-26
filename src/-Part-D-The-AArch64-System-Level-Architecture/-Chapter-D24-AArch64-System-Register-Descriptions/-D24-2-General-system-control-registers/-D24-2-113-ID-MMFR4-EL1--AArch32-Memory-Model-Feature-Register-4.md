##### ​D24.2.113
ID_MMFR4_EL1, AArch32 Memory Model Feature Register 4

##### D24.2.113 ID_MMFR4_EL1, AArch32 Memory Model Feature Register 4

The ID_MMFR4_EL1 characteristics are:

Purpose  
Provides information about the implemented memory model and memory management support in AArch32 state.

For general information about the interpretation of the ID registers see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
AArch64 System register ID_MMFR4_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-97-ID-MMFR4--Memory-Model-Feature-Register-4?lang=en#reg_aarch32_id_mmfr4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-97-ID-MMFR4--Memory-Model-Feature-Register-4?lang=en#reg_aarch32_id_mmfr4">ID_MMFR4[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_MMFR4_EL1 are <span class="small">UNDEFINED</span>.

> #### Note
>
> Prior to the introduction of the features described by this register, this register was unnamed and reserved, <span class="small">RES0</span> from EL1, EL2, and EL3.

<!-- -->

Attributes  
ID_MMFR4_EL1 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_id_mmfr4_el1_fieldset_0">When FEAT_AA32 is implemented:</span>  
<div id="aarch64_id_mmfr4_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a3c8?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a3c8" />

</div>

<span id="field_aarch64_id_mmfr4_el1_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_id_mmfr4_el1_fieldset_0_evt">EVT, bits \[31:28\]</span>  
Enhanced Virtualization Traps. If EL2 is implemented, indicates support for the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-66-HCR2--Hyp-Configuration-Register-2?lang=en#reg_aarch32_hcr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-66-HCR2--Hyp-Configuration-Register-2?lang=en#reg_aarch32_hcr2">HCR2</a>.{TTLBIS, TOCU, TICAB, TID4} traps.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **EVT**  | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'` | <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-66-HCR2--Hyp-Configuration-Register-2?lang=en#reg_aarch32_hcr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-66-HCR2--Hyp-Configuration-Register-2?lang=en#reg_aarch32_hcr2">HCR2</a>.{TTLBIS, TOCU, TICAB, TID4} traps are not supported. |
| `'0001'` | <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-66-HCR2--Hyp-Configuration-Register-2?lang=en#reg_aarch32_hcr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-66-HCR2--Hyp-Configuration-Register-2?lang=en#reg_aarch32_hcr2">HCR2</a>.{TOCU, TICAB, TID4} traps are supported.             |
| `'0010'` | As `'0001'`, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-66-HCR2--Hyp-Configuration-Register-2?lang=en#reg_aarch32_hcr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-66-HCR2--Hyp-Configuration-Register-2?lang=en#reg_aarch32_hcr2">HCR2</a>.TTLBIS trap is supported.           |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_evt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_evt">FEAT_EVT</a> implements the functionality identified by the value `'0001'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_evt2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_evt2">FEAT_EVT2</a> implements the functionality identified by the value `'0010'`.

If EL2 is not implemented or does not support AArch32, the only permitted value is `'0000'`.

From Armv8.5, if EL2 is supported and supports AArch32, the value `'0001'` is not permitted.

Access to this field is RO.

<span id="field_aarch64_id_mmfr4_el1_fieldset_0_ccidx">CCIDX, bits \[27:24\]</span>  
Support for use of the revised CCSIDR format and the presence of the CCSIDR2 is indicated.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **CCIDX** | **Meaning**                                                                                          |
|-----------|------------------------------------------------------------------------------------------------------|
| `'0000'`  | 32-bit format implemented for all levels of the CCSIDR, and the CCSIDR2 register is not implemented. |
| `'0001'`  | 64-bit format implemented for all levels of the CCSIDR, and the CCSIDR2 register is implemented.     |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_ccidx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_ccidx">FEAT_CCIDX</a> implements the functionality identified by `'0001'`.

From Armv8.3, the permitted values are `'0000'` and `'0001'`.

Access to this field is RO.

<span id="field_aarch64_id_mmfr4_el1_fieldset_0_lsm">LSM, bits \[23:20\]</span>  
Indicates support for LSMAOE and nTLSMD bits in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-73-HSCTLR--Hyp-System-Control-Register?lang=en#reg_aarch32_hsctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-73-HSCTLR--Hyp-System-Control-Register?lang=en#reg_aarch32_hsctlr">HSCTLR</a> and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr">SCTLR</a>.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **LSM**  | **Meaning**                           |
|----------|---------------------------------------|
| `'0000'` | LSMAOE and nTLSMD bits not supported. |
| `'0001'` | LSMAOE and nTLSMD bits supported.     |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lsmaoc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lsmaoc">FEAT_LSMAOC</a> implements the functionality identified by the value `'0001'`.

From Armv8.2, the permitted values are `'0000'` and `'0001'`.

Access to this field is RO.

<span id="field_aarch64_id_mmfr4_el1_fieldset_0_hpds">HPDS, bits \[19:16\]</span>  
Hierarchical permission disables bits in translation tables.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **HPDS** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'` | Disabling of hierarchical controls not supported.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `'0001'` | Supports disabling of hierarchical controls using the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-166-TTBCR2--Translation-Table-Base-Control-Register-2?lang=en#reg_aarch32_ttbcr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-166-TTBCR2--Translation-Table-Base-Control-Register-2?lang=en#reg_aarch32_ttbcr2">TTBCR2</a>.HPD0, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-166-TTBCR2--Translation-Table-Base-Control-Register-2?lang=en#reg_aarch32_ttbcr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-166-TTBCR2--Translation-Table-Base-Control-Register-2?lang=en#reg_aarch32_ttbcr2">TTBCR2</a>.HPD1, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-76-HTCR--Hyp-Translation-Control-Register?lang=en#reg_aarch32_htcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-76-HTCR--Hyp-Translation-Control-Register?lang=en#reg_aarch32_htcr">HTCR</a>.HPD bits. |
| `'0010'` | As for value `'0001'`, and adds possible hardware allocation of bits\[62:59\] of the Translation table descriptors from the final lookup level for <span class="small">IMPLEMENTATION DEFINED</span> use.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_aa32hpd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_aa32hpd">FEAT_AA32HPD</a> implements the functionality identified by the value `'0001'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_hpds2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_hpds2">FEAT_HPDS2</a> implements the functionality added by the value `'0010'`.

> #### Note
>
> The value `'0000'` implies that the encoding for <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-166-TTBCR2--Translation-Table-Base-Control-Register-2?lang=en#reg_aarch32_ttbcr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-166-TTBCR2--Translation-Table-Base-Control-Register-2?lang=en#reg_aarch32_ttbcr2">TTBCR2</a> is <span class="small">UNDEFINED</span>.

Access to this field is RO.

<span id="field_aarch64_id_mmfr4_el1_fieldset_0_cnp">CnP, bits \[15:12\]</span>  
Common not Private translations.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **CnP**  | **Meaning**                                    |
|----------|------------------------------------------------|
| `'0000'` | Common not Private translations not supported. |
| `'0001'` | Common not Private translations supported.     |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_ttcnp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_ttcnp">FEAT_TTCNP</a> implements the functionality identified by the value `'0001'`.

From Armv8.2, the value `'0000'` is not permitted.

Access to this field is RO.

<span id="field_aarch64_id_mmfr4_el1_fieldset_0_xnx">XNX, bits \[11:8\]</span>  
Support for execute-never control distinction by Exception level at stage 2.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **XNX**  | **Meaning**                                                                     |
|----------|---------------------------------------------------------------------------------|
| `'0000'` | Distinction between EL0 and EL1 execute-never control at stage 2 not supported. |
| `'0001'` | Distinction between EL0 and EL1 execute-never control at stage 2 supported.     |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_xnx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_xnx">FEAT_XNX</a> implements the functionality identified by the value `'0001'`.

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_xnx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_xnx">FEAT_XNX</a> is implemented:

- If all of the following conditions are true, it is <span class="small">IMPLEMENTATION DEFINED</span> whether the value of ID_MMFR4_EL1.XNX is `'0000'` or `'0001'`:
  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-90-ID-AA64MMFR1-EL1--AArch64-Memory-Model-Feature-Register-1?lang=en#reg_aarch64_id_aa64mmfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-90-ID-AA64MMFR1-EL1--AArch64-Memory-Model-Feature-Register-1?lang=en#reg_aarch64_id_aa64mmfr1_el1">ID_AA64MMFR1_EL1</a>.XNX ==1.
  - EL2 cannot use AArch32.
  - EL1 can use AArch32.
- If EL2 can use AArch32 then the value `'0000'` is not permitted.

Access to this field is RO.

<span id="field_aarch64_id_mmfr4_el1_fieldset_0_ac2">AC2, bits \[7:4\]</span>  
Indicates the extension of the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-1-ACTLR--Auxiliary-Control-Register?lang=en#reg_aarch32_actlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-1-ACTLR--Auxiliary-Control-Register?lang=en#reg_aarch32_actlr">ACTLR</a> and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-58-HACTLR--Hyp-Auxiliary-Control-Register?lang=en#reg_aarch32_hactlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-58-HACTLR--Hyp-Auxiliary-Control-Register?lang=en#reg_aarch32_hactlr">HACTLR</a> registers using <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-2-ACTLR2--Auxiliary-Control-Register-2?lang=en#reg_aarch32_actlr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-2-ACTLR2--Auxiliary-Control-Register-2?lang=en#reg_aarch32_actlr2">ACTLR2</a> and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-59-HACTLR2--Hyp-Auxiliary-Control-Register-2?lang=en#reg_aarch32_hactlr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-59-HACTLR2--Hyp-Auxiliary-Control-Register-2?lang=en#reg_aarch32_hactlr2">HACTLR2</a>.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **AC2**  | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'` | <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-2-ACTLR2--Auxiliary-Control-Register-2?lang=en#reg_aarch32_actlr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-2-ACTLR2--Auxiliary-Control-Register-2?lang=en#reg_aarch32_actlr2">ACTLR2</a> and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-59-HACTLR2--Hyp-Auxiliary-Control-Register-2?lang=en#reg_aarch32_hactlr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-59-HACTLR2--Hyp-Auxiliary-Control-Register-2?lang=en#reg_aarch32_hactlr2">HACTLR2</a> are not implemented. |
| `'0001'` | <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-2-ACTLR2--Auxiliary-Control-Register-2?lang=en#reg_aarch32_actlr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-2-ACTLR2--Auxiliary-Control-Register-2?lang=en#reg_aarch32_actlr2">ACTLR2</a> and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-59-HACTLR2--Hyp-Auxiliary-Control-Register-2?lang=en#reg_aarch32_hactlr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-59-HACTLR2--Hyp-Auxiliary-Control-Register-2?lang=en#reg_aarch32_hactlr2">HACTLR2</a> are implemented.     |

All other values are reserved.

In Armv8.0 and Armv8.1 the permitted values are `'0000'` and `'0001'`.

From Armv8.2, the only permitted value is `'0001'`.

Access to this field is RO.

<span id="fieldset_aarch64_id_mmfr4_el1_fieldset_0_specsei">SpecSEI, bits \[3:0\]</span>  
<span id="field_aarch64_id_mmfr4_el1_fieldset_0_specsei_specsei">When FEAT_RAS is implemented:</span>  
Describes whether the PE can generate SError exceptions from speculative reads of memory, including speculative instruction fetches.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SpecSEI** | **Meaning**                                                                                |
|-------------|--------------------------------------------------------------------------------------------|
| `'0000'`    | The PE never generates an SError exception due to an External abort on a speculative read. |
| `'0001'`    | The PE might generate an SError exception due to an External abort on a speculative read.  |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_specsei" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_specsei">FEAT_SpecSEI</a> implements the functionality identified by the value `'0001'`.

Access to this field is RO.

<span id="field_aarch64_id_mmfr4_el1_fieldset_0_specsei_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_id_mmfr4_el1_fieldset_1">Otherwise:</span>  
<div id="aarch64_id_mmfr4_el1_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af4c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af4c" />

</div>

<span id="field_aarch64_id_mmfr4_el1_fieldset_1_reserved">Bits \[63:0\]</span>  
Reserved, <span class="small">UNKNOWN</span>.

###### Accessing ID_MMFR4_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, ID_MMFR4_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0000'` | `'0010'` | `'110'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        UnimplementedIDRegister();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_IDST) then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && (IsFeatureImplemented(FEAT_FGT) || !IsZero(ID_MMFR4_EL1()) || ImpDefBool("ID_MMFR4_EL1 trapped by HCR_EL2.TID3")) && HCR_EL2().TID3 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadID_MMFR4_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadID_MMFR4_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadID_MMFR4_EL1();
    end;
