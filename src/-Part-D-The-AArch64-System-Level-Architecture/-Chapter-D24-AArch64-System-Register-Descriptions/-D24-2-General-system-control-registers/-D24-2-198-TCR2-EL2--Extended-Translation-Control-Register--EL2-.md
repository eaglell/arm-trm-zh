##### ​D24.2.198
TCR2_EL2, Extended Translation Control Register (EL2)

##### D24.2.198 TCR2_EL2, Extended Translation Control Register (EL2)

The TCR2_EL2 characteristics are:

Purpose  
The control register for stage 1 of the EL2&0 translation regime.

<!-- -->

Configuration  
This register is present only when FEAT_TCR2 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to TCR2_EL2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

<!-- -->

Attributes  
TCR2_EL2 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_tcr2_el2_fieldset_0">When EffectiveHCR_EL2_E2H() == `'0'`:</span>  
<div id="aarch64_tcr2_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b26a?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b26a" />

</div>

Unless stated otherwise, all the bits in TCR2_EL2 are permitted to be cached in a TLB.

<span id="field_aarch64_tcr2_el2_fieldset_0_reserved">Bits \[63:13\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_tcr2_el2_fieldset_0_amec0">AMEC0, bit \[12\]</span>  
<span id="field_aarch64_tcr2_el2_fieldset_0_amec0_amec0">When FEAT_MEC is implemented:</span>  
This field controls the enabling of the Alternate MECID translations for the EL2 translation regime.

TCR2_EL2.AMEC0 is provided to enable the safe update of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-132-MECID-A0-EL2--Alternate-MECID-for-EL2-and-EL2-0-translation-regimes?lang=en#reg_aarch64_mecid_a0_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-132-MECID-A0-EL2--Alternate-MECID-for-EL2-and-EL2-0-translation-regimes?lang=en#reg_aarch64_mecid_a0_el2">MECID_A0_EL2</a>, by disabling access and speculation to AMEC==1 Block or Page descriptors during the update.

| **AMEC0** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | Use of a Block or Page descriptor containing AMEC == 1 generates a Translation fault.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `'1'`     | Accesses translated by a Block or Page descriptor containing AMEC == 1 are associated with the MECID configured in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-132-MECID-A0-EL2--Alternate-MECID-for-EL2-and-EL2-0-translation-regimes?lang=en#reg_aarch64_mecid_a0_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-132-MECID-A0-EL2--Alternate-MECID-for-EL2-and-EL2-0-translation-regimes?lang=en#reg_aarch64_mecid_a0_el2">MECID_A0_EL2</a>. |

This bit is permitted to be cached in a TLB only if it is 1.

When EL3 is implemented and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.TCR2En == 0, this field is ignored by the PE and treated as zero.

When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-178-SCTLR2-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-178-SCTLR2-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr2_el2">SCTLR2_EL2</a>.EMEC is 0, this field is ignored by the PE and the bit position of AMEC is <span class="small">RES0</span> in Block and Page descriptors.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When IsCurrentSecurityState(SS_Secure), access to this field is <span class="small">RES0</span>.
- When IsCurrentSecurityState(SS_NonSecure), access to this field is <span class="small">RES0</span>.

<span id="field_aarch64_tcr2_el2_fieldset_0_amec0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_tcr2_el2_fieldset_0_haft">HAFT, bit \[11\]</span>  
<span id="field_aarch64_tcr2_el2_fieldset_0_haft_haft">When FEAT_HAFT is implemented:</span>  
Hardware managed Access Flag for Table descriptors.

Enables the Hardware managed Access Flag for Table descriptors.

| **HAFT** | **Meaning**                                                     |
|----------|-----------------------------------------------------------------|
| `'0'`    | Hardware managed Access Flag for Table descriptors is disabled. |
| `'1'`    | Hardware managed Access Flag for Table descriptors is enabled.  |

When EL3 is implemented and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.TCR2En == 0, this field is ignored by the PE and treated as zero.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_tcr2_el2_fieldset_0_haft_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_tcr2_el2_fieldset_0_pttwi">PTTWI, bit \[10\]</span>  
<span id="field_aarch64_tcr2_el2_fieldset_0_pttwi_pttwi">When FEAT_THE is implemented:</span>  
Permit Translation table walk Incoherence.

Permits RCWS instructions to generate writes that have the Reduced Coherence property.

| **PTTWI** | **Meaning**                                                                                  |
|-----------|----------------------------------------------------------------------------------------------|
| `'0'`     | Write accesses generated by RCWS at EL2 or EL2&0 do not have the Reduced Coherence property. |
| `'1'`     | Write accesses generated by RCWS at EL2 or EL2&0 have the Reduced Coherence property.        |

This bit is permitted to be implemented as a read-only bit with a fixed value of 0.

When EL3 is implemented and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.TCR2En == 0, this field is ignored by the PE and treated as zero.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_tcr2_el2_fieldset_0_pttwi_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_AArch64_TCR2_EL2_fieldset_0_Reserved">Bits \[9:5\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_tcr2_el2_fieldset_0_aie">AIE, bit \[4\]</span>  
<span id="field_aarch64_tcr2_el2_fieldset_0_aie_aie">When FEAT_AIE is implemented:</span>  
Enable Attribute Indexing Extension.

| **AIE** | **Meaning**                            |
|---------|----------------------------------------|
| `'0'`   | Attribute Indexing Extension Disabled. |
| `'1'`   | Attribute Indexing Extension Enabled.  |

When EL3 is implemented and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.TCR2En == 0, this field is ignored by the PE and treated as zero.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_tcr2_el2_fieldset_0_aie_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_tcr2_el2_fieldset_0_poe">POE, bit \[3\]</span>  
<span id="field_aarch64_tcr2_el2_fieldset_0_poe_poe">When FEAT_S1POE is implemented:</span>  
Enables Permission Overlay for EL2 accesses.

| **POE** | **Meaning**                                                                      |
|---------|----------------------------------------------------------------------------------|
| `'0'`   | Permission overlay disabled for EL2 access in stage 1 of EL2 translation regime. |
| `'1'`   | Permission overlay enabled for EL2 access in stage 1 of EL2 translation regime.  |

This bit is not permitted to be cached in a TLB.

When EL3 is implemented and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.TCR2En == 0, this field is ignored by the PE and treated as zero.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_tcr2_el2_fieldset_0_poe_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

Bit \[2\]  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_tcr2_el2_fieldset_0_pie">PIE, bit \[1\]</span>  
<span id="field_aarch64_tcr2_el2_fieldset_0_pie_pie">When FEAT_S1PIE is implemented:</span>  
Enables usage of Indirect Permission Scheme.

| **PIE** | **Meaning**                |
|---------|----------------------------|
| `'0'`   | Direct permission model.   |
| `'1'`   | Indirect permission model. |

When EL3 is implemented and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.TCR2En == 0, this field is ignored by the PE and treated as zero.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_tcr2_el2_fieldset_0_pie_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_tcr2_el2_fieldset_0_pnch">PnCH, bit \[0\]</span>  
<span id="field_aarch64_tcr2_el2_fieldset_0_pnch_pnch">When FEAT_THE is implemented:</span>  
Protected attribute enable. Enables use of bit\[52\] of stage 1 translation table entries as the Protected bit, for translations using TTBR0_EL2 when HCR_EL2.E2H is 0.

| **PnCH** | **Meaning**                                                                                                   |
|----------|---------------------------------------------------------------------------------------------------------------|
| `'0'`    | For translations using TTBRn_EL2, bit\[52\] of each stage 1 translation table entry is not the Protected bit. |
| `'1'`    | For translations using TTBR0_EL2, bit\[52\] of each stage 1 translation table entry is the Protected bit.     |

If bit\[52\] is used as the Protected bit, it is not used as the Contiguous bit.

This field is <span class="small">RES0</span> when TCR2_EL2.D128 is 1.

When EL3 is implemented and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.TCR2En == 0, this field is ignored by the PE and treated as zero.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_tcr2_el2_fieldset_0_pnch_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_tcr2_el2_fieldset_1">When EffectiveHCR_EL2_E2H() == `'1'`:</span>  
<div id="aarch64_tcr2_el2_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e74?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e74" />

</div>

Unless stated otherwise, all the bits in TCR2_EL2 are permitted to be cached in a TLB.

<span id="field_aarch64_tcr2_el2_fieldset_1_reserved">Bits \[63:19\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_tcr2_el2_fieldset_1_fng1">FNG1, bit \[18\]</span>  
<span id="field_aarch64_tcr2_el2_fieldset_1_fng1_fng1">When FEAT_ASID2 is implemented:</span>  
Force non-global translations for <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-219-TTBR1-EL2--Translation-Table-Base-Register-1--EL2-?lang=en#reg_aarch64_ttbr1_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-219-TTBR1-EL2--Translation-Table-Base-Register-1--EL2-?lang=en#reg_aarch64_ttbr1_el2">TTBR1_EL2</a>.

| **FNG1** | **Meaning**                                                                   |
|----------|-------------------------------------------------------------------------------|
| `'0'`    | This bit has no effect on the interpretation of the nG bit.                   |
| `'1'`    | Translations are treated as non-global regardless of the value of the nG bit. |

This bit is permitted to be cached in a TLB.

When EL3 is implemented and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.TCR2En == 0, this field is ignored by the PE and treated as zero.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCR2MASK_EL2.FNG1 == `'1'`.

<span id="field_aarch64_tcr2_el2_fieldset_1_fng1_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_tcr2_el2_fieldset_1_fng0">FNG0, bit \[17\]</span>  
<span id="field_aarch64_tcr2_el2_fieldset_1_fng0_fng0">When FEAT_ASID2 is implemented:</span>  
Force non-global translations for <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-216-TTBR0-EL2--Translation-Table-Base-Register-0--EL2-?lang=en#reg_aarch64_ttbr0_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-216-TTBR0-EL2--Translation-Table-Base-Register-0--EL2-?lang=en#reg_aarch64_ttbr0_el2">TTBR0_EL2</a>.

| **FNG0** | **Meaning**                                                                   |
|----------|-------------------------------------------------------------------------------|
| `'0'`    | This bit has no effect on the interpretation of the nG bit.                   |
| `'1'`    | Translations are treated as non-global regardless of the value of the nG bit. |

This bit is permitted to be cached in a TLB.

When EL3 is implemented and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.TCR2En == 0, this field is ignored by the PE and treated as zero.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCR2MASK_EL2.FNG0 == `'1'`.

<span id="field_aarch64_tcr2_el2_fieldset_1_fng0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_tcr2_el2_fieldset_1_a2">A2, bit \[16\]</span>  
<span id="field_aarch64_tcr2_el2_fieldset_1_a2_a2">When FEAT_ASID2 is implemented:</span>  
Enable use of two ASIDs.

| **A2** | **Meaning**                   |
|--------|-------------------------------|
| `'0'`  | Use of two ASIDs is disabled. |
| `'1'`  | Use of two ASIDs is enabled.  |

This bit is permitted to be cached in a TLB.

When EL3 is implemented and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.TCR2En == 0, this field is ignored by the PE and treated as zero.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCR2MASK_EL2.A2 == `'1'`.

<span id="field_aarch64_tcr2_el2_fieldset_1_a2_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_tcr2_el2_fieldset_1_disch1">DisCH1, bit \[15\]</span>  
<span id="field_aarch64_tcr2_el2_fieldset_1_disch1_disch1">When FEAT_D128 is implemented and TCR2_EL2.D128 == `'1'`:</span>  
Disable the Contiguous bit for the Start Table for <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-219-TTBR1-EL2--Translation-Table-Base-Register-1--EL2-?lang=en#reg_aarch64_ttbr1_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-219-TTBR1-EL2--Translation-Table-Base-Register-1--EL2-?lang=en#reg_aarch64_ttbr1_el2">TTBR1_EL2</a>.

| **DisCH1** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`      | The Contiguous bit of Block or Page descriptors of the Start Table for <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-219-TTBR1-EL2--Translation-Table-Base-Register-1--EL2-?lang=en#reg_aarch64_ttbr1_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-219-TTBR1-EL2--Translation-Table-Base-Register-1--EL2-?lang=en#reg_aarch64_ttbr1_el2">TTBR1_EL2</a> is not affected by this field. |
| `'1'`      | The Contiguous bit of Block or Page descriptors of the Start Table for <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-219-TTBR1-EL2--Translation-Table-Base-Register-1--EL2-?lang=en#reg_aarch64_ttbr1_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-219-TTBR1-EL2--Translation-Table-Base-Register-1--EL2-?lang=en#reg_aarch64_ttbr1_el2">TTBR1_EL2</a> is treated as 0.               |

When EL3 is implemented and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.TCR2En == 0, this field is ignored by the PE and treated as zero.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCR2MASK_EL2.DisCH1 == `'1'`.

<span id="field_aarch64_tcr2_el2_fieldset_1_disch1_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_tcr2_el2_fieldset_1_disch0">DisCH0, bit \[14\]</span>  
<span id="field_aarch64_tcr2_el2_fieldset_1_disch0_disch0">When FEAT_D128 is implemented and TCR2_EL2.D128 == `'1'`:</span>  
Disable the Contiguous bit for the Start Table for <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-216-TTBR0-EL2--Translation-Table-Base-Register-0--EL2-?lang=en#reg_aarch64_ttbr0_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-216-TTBR0-EL2--Translation-Table-Base-Register-0--EL2-?lang=en#reg_aarch64_ttbr0_el2">TTBR0_EL2</a>.

| **DisCH0** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`      | The Contiguous bit of Block or Page descriptors of the Start Table for <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-216-TTBR0-EL2--Translation-Table-Base-Register-0--EL2-?lang=en#reg_aarch64_ttbr0_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-216-TTBR0-EL2--Translation-Table-Base-Register-0--EL2-?lang=en#reg_aarch64_ttbr0_el2">TTBR0_EL2</a> is not affected by this field. |
| `'1'`      | The Contiguous bit of Block or Page descriptors of the Start Table for <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-216-TTBR0-EL2--Translation-Table-Base-Register-0--EL2-?lang=en#reg_aarch64_ttbr0_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-216-TTBR0-EL2--Translation-Table-Base-Register-0--EL2-?lang=en#reg_aarch64_ttbr0_el2">TTBR0_EL2</a> is treated as 0.               |

When EL3 is implemented and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.TCR2En == 0, this field is ignored by the PE and treated as zero.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCR2MASK_EL2.DisCH0 == `'1'`.

<span id="field_aarch64_tcr2_el2_fieldset_1_disch0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_tcr2_el2_fieldset_1_amec1">AMEC1, bit \[13\]</span>  
<span id="field_aarch64_tcr2_el2_fieldset_1_amec1_amec1">When FEAT_MEC is implemented:</span>  
This field controls the enabling of the Alternate MECID translations for accesses in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-219-TTBR1-EL2--Translation-Table-Base-Register-1--EL2-?lang=en#reg_aarch64_ttbr1_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-219-TTBR1-EL2--Translation-Table-Base-Register-1--EL2-?lang=en#reg_aarch64_ttbr1_el2">TTBR1_EL2</a> half of the VA range, for the EL2&0 translation regime.

TCR2_EL2.AMEC1 is provided to enable the safe update of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-133-MECID-A1-EL2--Alternate-MECID-for-EL2-0-translation-regimes?lang=en#reg_aarch64_mecid_a1_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-133-MECID-A1-EL2--Alternate-MECID-for-EL2-0-translation-regimes?lang=en#reg_aarch64_mecid_a1_el2">MECID_A1_EL2</a>, by disabling access and speculation to AMEC == 1 Block or Page descriptors during the update.

| **AMEC1** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|-----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | Use of a Block or Page descriptor containing AMEC == 1 generates a Translation fault.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `'1'`     | Accesses translated by a Block or Page descriptor containing AMEC == 1 are associated with the MECID configured in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-133-MECID-A1-EL2--Alternate-MECID-for-EL2-0-translation-regimes?lang=en#reg_aarch64_mecid_a1_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-133-MECID-A1-EL2--Alternate-MECID-for-EL2-0-translation-regimes?lang=en#reg_aarch64_mecid_a1_el2">MECID_A1_EL2</a>. |

This bit is permitted to be cached in a TLB only if it is 1.

When EL3 is implemented and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.TCR2En == 0, this field is ignored by the PE and treated as zero.

When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-178-SCTLR2-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-178-SCTLR2-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr2_el2">SCTLR2_EL2</a>.EMEC is 0, this field is ignored by the PE and the bit position of AMEC is <span class="small">RES0</span> in Block and Page descriptors.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When IsCurrentSecurityState(SS_Secure), access to this field is <span class="small">RES0</span>.
- When IsCurrentSecurityState(SS_NonSecure), access to this field is <span class="small">RES0</span>.
- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCR2MASK_EL2.AMEC1 == `'1'`.

<span id="field_aarch64_tcr2_el2_fieldset_1_amec1_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_tcr2_el2_fieldset_1_amec0">AMEC0, bit \[12\]</span>  
<span id="field_aarch64_tcr2_el2_fieldset_1_amec0_amec0">When FEAT_MEC is implemented:</span>  
This field controls the enabling of the Alternate MECID translations for accesses in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-216-TTBR0-EL2--Translation-Table-Base-Register-0--EL2-?lang=en#reg_aarch64_ttbr0_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-216-TTBR0-EL2--Translation-Table-Base-Register-0--EL2-?lang=en#reg_aarch64_ttbr0_el2">TTBR0_EL2</a> half of the VA range, for the EL2&0 translation regime.

TCR2_EL2.AMEC0 is provided to enable the safe update of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-132-MECID-A0-EL2--Alternate-MECID-for-EL2-and-EL2-0-translation-regimes?lang=en#reg_aarch64_mecid_a0_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-132-MECID-A0-EL2--Alternate-MECID-for-EL2-and-EL2-0-translation-regimes?lang=en#reg_aarch64_mecid_a0_el2">MECID_A0_EL2</a>, by disabling access and speculation to AMEC==1 Block or Page descriptors during the update.

| **AMEC0** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | Use of a Block or Page descriptor containing AMEC == 1 generates a Translation fault.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `'1'`     | Accesses translated by a Block or Page descriptor containing AMEC == 1 are associated with the MECID configured in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-132-MECID-A0-EL2--Alternate-MECID-for-EL2-and-EL2-0-translation-regimes?lang=en#reg_aarch64_mecid_a0_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-132-MECID-A0-EL2--Alternate-MECID-for-EL2-and-EL2-0-translation-regimes?lang=en#reg_aarch64_mecid_a0_el2">MECID_A0_EL2</a>. |

This bit is permitted to be cached in a TLB only if it is 1.

When EL3 is implemented and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.TCR2En == 0, this field is ignored by the PE and treated as zero.

When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-178-SCTLR2-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-178-SCTLR2-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr2_el2">SCTLR2_EL2</a>.EMEC is 0, this field is ignored by the PE and the bit position of AMEC is <span class="small">RES0</span> in Block and Page descriptors.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When IsCurrentSecurityState(SS_Secure), access to this field is <span class="small">RES0</span>.
- When IsCurrentSecurityState(SS_NonSecure), access to this field is <span class="small">RES0</span>.
- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCR2MASK_EL2.AMEC0 == `'1'`.

<span id="field_aarch64_tcr2_el2_fieldset_1_amec0_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_tcr2_el2_fieldset_1_haft">HAFT, bit \[11\]</span>  
<span id="field_aarch64_tcr2_el2_fieldset_1_haft_haft">When FEAT_HAFT is implemented:</span>  
Hardware managed Access Flag for Table descriptors.

Enables the Hardware managed Access Flag for Table descriptors.

| **HAFT** | **Meaning**                                                     |
|----------|-----------------------------------------------------------------|
| `'0'`    | Hardware managed Access Flag for Table descriptors is disabled. |
| `'1'`    | Hardware managed Access Flag for Table descriptors is enabled.  |

When EL3 is implemented and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.TCR2En == 0, this field is ignored by the PE and treated as zero.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCR2MASK_EL2.HAFT == `'1'`.

<span id="field_aarch64_tcr2_el2_fieldset_1_haft_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_tcr2_el2_fieldset_1_pttwi">PTTWI, bit \[10\]</span>  
<span id="field_aarch64_tcr2_el2_fieldset_1_pttwi_pttwi">When FEAT_THE is implemented:</span>  
Permit Translation table walk Incoherence.

Permits RCWS instructions to generate writes that have the Reduced Coherence property.

| **PTTWI** | **Meaning**                                                                  |
|-----------|------------------------------------------------------------------------------|
| `'0'`     | Write accesses generated by RCWS do not have the Reduced Coherence property. |
| `'1'`     | Write accesses generated by RCWS have the Reduced Coherence property.        |

This bit is permitted to be implemented as a read-only bit with a fixed value of 0.

When EL3 is implemented and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.TCR2En == 0, this field is ignored by the PE and treated as zero.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCR2MASK_EL2.PTTWI == `'1'`.

<span id="field_aarch64_tcr2_el2_fieldset_1_pttwi_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_AArch64_TCR2_EL2_fieldset_1_Reserved">Bits \[9:6\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_tcr2_el2_fieldset_1_d128">D128, bit \[5\]</span>  
<span id="field_aarch64_tcr2_el2_fieldset_1_d128_d128">When FEAT_D128 is implemented:</span>  
Enables VMSAv9-128 translation system.

| **D128** | **Meaning**                                                |
|----------|------------------------------------------------------------|
| `'0'`    | Translation system follows VMSAv8-64 translation process.  |
| `'1'`    | Translation system follows VMSAv9-128 translation process. |

When EL3 is implemented and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.TCR2En == 0, this field is ignored by the PE and treated as zero.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCR2MASK_EL2.D128 == `'1'`.

<span id="field_aarch64_tcr2_el2_fieldset_1_d128_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_tcr2_el2_fieldset_1_aie">AIE, bit \[4\]</span>  
<span id="field_aarch64_tcr2_el2_fieldset_1_aie_aie">When FEAT_AIE is implemented:</span>  
Enable Attribute Indexing Extension.

| **AIE** | **Meaning**                            |
|---------|----------------------------------------|
| `'0'`   | Attribute Indexing Extension Disabled. |
| `'1'`   | Attribute Indexing Extension Enabled.  |

This field is <span class="small">RES1</span> when TCR2_EL2.D128 is 1.

When EL3 is implemented and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.TCR2En == 0, this field is ignored by the PE and treated as zero.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCR2MASK_EL2.AIE == `'1'`.

<span id="field_aarch64_tcr2_el2_fieldset_1_aie_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_tcr2_el2_fieldset_1_poe">POE, bit \[3\]</span>  
<span id="field_aarch64_tcr2_el2_fieldset_1_poe_poe">When FEAT_S1POE is implemented:</span>  
Enables Permission Overlay for privileged accesses from EL2&0 translation regime.

| **POE** | **Meaning**                                                                        |
|---------|------------------------------------------------------------------------------------|
| `'0'`   | Permission overlay disabled for EL2 access in stage 1 of EL2&0 translation regime. |
| `'1'`   | Permission overlay enabled for EL2 access in stage 1 of EL2&0 translation regime.  |

This bit is not permitted to be cached in a TLB.

When EL3 is implemented and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.TCR2En == 0, this field is ignored by the PE and treated as zero.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCR2MASK_EL2.POE == `'1'`.

<span id="field_aarch64_tcr2_el2_fieldset_1_poe_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_tcr2_el2_fieldset_1_e0poe">E0POE, bit \[2\]</span>  
<span id="field_aarch64_tcr2_el2_fieldset_1_e0poe_e0poe">When FEAT_S1POE is implemented:</span>  
Enables Permission Overlay for unprivileged accesses from EL2&0 translation regime.

| **E0POE** | **Meaning**                                                                        |
|-----------|------------------------------------------------------------------------------------|
| `'0'`     | Permission overlay disabled for EL0 access in stage 1 of EL2&0 translation regime. |
| `'1'`     | Permission overlay enabled for EL0 access in stage 1 of EL2&0 translation regime.  |

This bit is not permitted to be cached in a TLB.

When EL3 is implemented and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.TCR2En == 0, this field is ignored by the PE and treated as zero.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCR2MASK_EL2.E0POE == `'1'`.

<span id="field_aarch64_tcr2_el2_fieldset_1_e0poe_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_tcr2_el2_fieldset_1_pie">PIE, bit \[1\]</span>  
<span id="field_aarch64_tcr2_el2_fieldset_1_pie_pie">When FEAT_S1PIE is implemented:</span>  
Enables usage of Indirect Permission Scheme.

| **PIE** | **Meaning**                |
|---------|----------------------------|
| `'0'`   | Direct permission model.   |
| `'1'`   | Indirect permission model. |

This field is <span class="small">RES1</span> when TCR2_EL2.D128 is 1.

When EL3 is implemented and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.TCR2En == 0, this field is ignored by the PE and treated as zero.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCR2MASK_EL2.PIE == `'1'`.

<span id="field_aarch64_tcr2_el2_fieldset_1_pie_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_tcr2_el2_fieldset_1_pnch">PnCH, bit \[0\]</span>  
<span id="field_aarch64_tcr2_el2_fieldset_1_pnch_pnch">When FEAT_THE is implemented:</span>  
Protected attribute enable. Enables use of bit\[52\] of stage 1 translation table entries as the Protected bit, for translations using TTBRn_EL2 when HCR_EL2.E2H is 1.

| **PnCH** | **Meaning**                                                                                                   |
|----------|---------------------------------------------------------------------------------------------------------------|
| `'0'`    | For translations using TTBRn_EL2, bit\[52\] of each stage 1 translation table entry is not the Protected bit. |
| `'1'`    | For translations using TTBR0_EL2, bit\[52\] of each stage 1 translation table entry is the Protected bit.     |

If bit\[52\] is used as the Protected bit, it is not used as the Contiguous bit.

This field is <span class="small">RES0</span> when TCR2_EL2.D128 is 1.

When EL3 is implemented and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.TCR2En == 0, this field is ignored by the PE and treated as zero.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- Access to this field is RO if all of the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCR2MASK_EL2.PnCH == `'1'`.

<span id="field_aarch64_tcr2_el2_fieldset_1_pnch_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing TCR2_EL2

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.E2H is 1, without explicit synchronization, accesses from EL2 using the accessor name `TCR2_EL2` or `TCR2_EL1` are not guaranteed to be ordered with respect to accesses using the other accessor name.

If FEAT_SRMASK is implemented, accesses to TCR2_EL2 are masked by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-197-TCR2MASK-EL2--Extended-Translation-Control-Masking-Register--EL2-?lang=en#reg_aarch64_tcr2mask_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-197-TCR2MASK-EL2--Extended-Translation-Control-Masking-Register--EL2-?lang=en#reg_aarch64_tcr2mask_el2">TCR2MASK_EL2</a>.

Accesses to this register use the following encodings in the System register encoding space:

###### `When FEAT_VHE is implemented MRS <Xt>, TCR2_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0010'` | `'0000'` | `'011'` |

    if !(IsFeatureImplemented(FEAT_TCR2) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().TCR2En == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().TCR2En == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadTCR2_EL2();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadTCR2_EL2();
    end;

###### `MSR TCR2_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0010'` | `'0000'` | `'011'` |

    if !(IsFeatureImplemented(FEAT_TCR2) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().TCR2En == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().TCR2En == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteTCR2_EL2(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteTCR2_EL2(X{64}(t));
    end;

###### `MRS <Xt>, TCR2_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0010'` | `'0000'` | `'011'` |

    if !(IsFeatureImplemented(FEAT_TCR2) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().TCR2En == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TRVM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().TCR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && (!IsHCRXEL2Enabled() || HCRX_EL2().TCR2En == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().TCR2En == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            X{64}(t) = NVMem(0x270);
        else
            X{64}(t) = DirectReadTCR2_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().TCR2En == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif ELIsInHost(EL2) then
            X{64}(t) = DirectReadTCR2_EL2();
        else
            X{64}(t) = DirectReadTCR2_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadTCR2_EL1();
    end;

###### `MSR TCR2_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0010'` | `'0000'` | `'011'` |

    if !(IsFeatureImplemented(FEAT_TCR2) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().TCR2En == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TVM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().TCR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && (!IsHCRXEL2Enabled() || HCRX_EL2().TCR2En == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().TCR2En == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            NVMem(0x270) = X{64}(t);
        else
            DirectWriteTCR2_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().TCR2En == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif ELIsInHost(EL2) then
            DirectWriteTCR2_EL2(X{64}(t));
        else
            DirectWriteTCR2_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteTCR2_EL1(X{64}(t));
    end;
