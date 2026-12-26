##### ​D24.12.3
MPAM2_EL2, MPAM2 Register (EL2)

##### D24.12.3 MPAM2_EL2, MPAM2 Register (EL2)

The MPAM2_EL2 characteristics are:

Purpose  
Holds information to generate MPAM labels for memory requests when executing at EL2.

<!-- -->

Configuration  
AArch64 System register MPAM2_EL2 bit \[63\] is architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3[63]</a> when (FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p0 is implemented), EL3 is implemented, and EL2 is implemented.

AArch64 System register MPAM2_EL2 bit \[63\] is architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1">MPAM1_EL1[63]</a> when (FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p0 is implemented), EL2 is implemented, and EL1 is implemented.

This register is present only when FEAT_MPAM is implemented and FEAT_AA64EL2 is implemented. Otherwise, direct accesses to MPAM2_EL2 are <span class="small">UNDEFINED</span>.

This register has no effect on execution at EL1 and EL0, if EL2 is not enabled in the current Security state.

<!-- -->

Attributes  
MPAM2_EL2 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_mpam2_el2_fieldset_0">When FEAT_MPAMv2 is implemented:</span>  
<div id="aarch64_mpam2_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a442?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a442" />

</div>

<span id="fieldset_aarch64_mpam2_el2_fieldset_0_altpmg">altPMG, bits \[63:48\]</span>  
<span id="field_aarch64_mpam2_el2_fieldset_0_altpmg_altpmg">When MPAMIDR_EL1.HAS_ALT_ID == `'1'`:</span>  
Alternative performance monitoring group for accesses made from EL2.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mpam2_el2_fieldset_0_altpmg_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_mpam2_el2_fieldset_0_pmg">PMG, bits \[47:32\]</span>  
Performance monitoring group for accesses made from EL2.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch64_mpam2_el2_fieldset_0_altpartid">altPARTID, bits \[31:16\]</span>  
<span id="field_aarch64_mpam2_el2_fieldset_0_altpartid_altpartid">When MPAMIDR_EL1.HAS_ALT_ID == `'1'`:</span>  
Alternative Partition ID for accesses made from EL2.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mpam2_el2_fieldset_0_altpartid_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_mpam2_el2_fieldset_0_partid">PARTID, bits \[15:0\]</span>  
Partition ID for accesses made from EL2.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch64_mpam2_el2_fieldset_1">Otherwise:</span>  
<div id="aarch64_mpam2_el2_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8acf2?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8acf2" />

</div>

<span id="field_aarch64_mpam2_el2_fieldset_1_mpamen">MPAMEN, bit \[63\]</span>  
MPAM Enable. MPAM is enabled when MPAMEN == 1. When disabled, all PARTIDs and PMGs are output as their default value in the corresponding ID space.

| **MPAMEN** | **Meaning**                                                                                             |
|------------|---------------------------------------------------------------------------------------------------------|
| `'0'`      | The default PARTID and default PMG are output in MPAM information from all Exception levels.            |
| `'1'`      | MPAM information is output based on the MPAMn_ELx register for ELn according to the MPAM configuration. |

If EL3 is implemented, this field is read-only and reads the current value of the read/write <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.MPAMEN bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- Access to this field is RAZ/WI if all of the following are true:
  - EL3 is implemented.
  - MPAM3_EL3.MPAMEN == `'0'`.
- Access to this field is RAO/WI if all of the following are true:
  - EL3 is implemented.
  - MPAM3_EL3.MPAMEN == `'1'`.
- Otherwise, access to this field is RW.

<span id="field_aarch64_mpam2_el2_fieldset_1_reserved">Bits \[62:59\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_mpam2_el2_fieldset_1_tidr">TIDR, bit \[58\]</span>  
<span id="field_aarch64_mpam2_el2_fieldset_1_tidr_tidr">When (FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented) and MPAMIDR_EL1.HAS_TIDR == `'1'`:</span>  
TIDR traps accesses to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-16-MPAMIDR-EL1--MPAM-ID-Register--EL1-?lang=en#reg_aarch64_mpamidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-16-MPAMIDR-EL1--MPAM-ID-Register--EL1-?lang=en#reg_aarch64_mpamidr_el1">MPAMIDR_EL1</a> from EL1 to EL2.

| **TIDR** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | This control does not cause any instructions to be trapped.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `'1'`    | Trap accesses to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-16-MPAMIDR-EL1--MPAM-ID-Register--EL1-?lang=en#reg_aarch64_mpamidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-16-MPAMIDR-EL1--MPAM-ID-Register--EL1-?lang=en#reg_aarch64_mpamidr_el1">MPAMIDR_EL1</a> from EL1 to EL2. |

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-15-MPAMHCR-EL2--MPAM-Hypervisor-Control-Register--EL2-?lang=en#reg_aarch64_mpamhcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-15-MPAMHCR-EL2--MPAM-Hypervisor-Control-Register--EL2-?lang=en#reg_aarch64_mpamhcr_el2">MPAMHCR_EL2</a>.TRAP_MPAMIDR_EL1 == 1 also traps <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-16-MPAMIDR-EL1--MPAM-ID-Register--EL1-?lang=en#reg_aarch64_mpamidr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-16-MPAMIDR-EL1--MPAM-ID-Register--EL1-?lang=en#reg_aarch64_mpamidr_el1">MPAMIDR_EL1</a> accesses from EL1 to EL2. If either TIDR or TRAP_MPAMIDR_EL1 are 1, accesses are trapped.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mpam2_el2_fieldset_1_tidr_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_AArch64_MPAM2_EL2_fieldset_1_Reserved">Bit \[57\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_mpam2_el2_fieldset_1_altsp_hfc">ALTSP_HFC, bit \[56\]</span>  
<span id="field_aarch64_mpam2_el2_fieldset_1_altsp_hfc_altsp_hfc">When FEAT_RME is implemented and MPAMIDR_EL1.HAS_ALTSP == `'1'`:</span>  
Hierarchical force of alternative PARTID space controls. When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.ALTSP_HEN is 0, ALTSP controls in MPAM2_EL2 have no effect. When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.ALTSP_HEN is 1, this bit selects whether the PARTIDs in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1">MPAM1_EL1</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-1-MPAM0-EL1--MPAM0-Register--EL1-?lang=en#reg_aarch64_mpam0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-1-MPAM0-EL1--MPAM0-Register--EL1-?lang=en#reg_aarch64_mpam0_el1">MPAM0_EL1</a> are in the primary (0) or alternative (1) PARTID space for the security state.

| **ALTSP_HFC** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|---------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`         | When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.ALTSP_HEN is 1, the PARTID space of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1">MPAM1_EL1</a>.PARTID_I, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1">MPAM1_EL1</a>.PARTID_D, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-1-MPAM0-EL1--MPAM0-Register--EL1-?lang=en#reg_aarch64_mpam0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-1-MPAM0-EL1--MPAM0-Register--EL1-?lang=en#reg_aarch64_mpam0_el1">MPAM0_EL1</a>.PARTID_I, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-1-MPAM0-EL1--MPAM0-Register--EL1-?lang=en#reg_aarch64_mpam0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-1-MPAM0-EL1--MPAM0-Register--EL1-?lang=en#reg_aarch64_mpam0_el1">MPAM0_EL1</a>.PARTID_D are in the primary PARTID space for the Security state.     |
| `'1'`         | When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.ALTSP_HEN is 1, the PARTID space of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1">MPAM1_EL1</a>.PARTID_I, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1">MPAM1_EL1</a>.PARTID_D, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-1-MPAM0-EL1--MPAM0-Register--EL1-?lang=en#reg_aarch64_mpam0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-1-MPAM0-EL1--MPAM0-Register--EL1-?lang=en#reg_aarch64_mpam0_el1">MPAM0_EL1</a>.PARTID_I, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-1-MPAM0-EL1--MPAM0-Register--EL1-?lang=en#reg_aarch64_mpam0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-1-MPAM0-EL1--MPAM0-Register--EL1-?lang=en#reg_aarch64_mpam0_el1">MPAM0_EL1</a>.PARTID_D are in the alternative PARTID space for the Security state. |

This control has no effect when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.ALTSP_HEN is 0.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-4-In-an-MPAMv1-PE-with-FEAT-RME--selection-of-primary-or-alternative-PARTID-space?lang=en#chdjdiefg3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-4-In-an-MPAMv1-PE-with-FEAT-RME--selection-of-primary-or-alternative-PARTID-space?lang=en#chdjdiefg3">In a PE with FEAT_RME, selection of primary or alternative PARTID space</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mpam2_el2_fieldset_1_altsp_hfc_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_mpam2_el2_fieldset_1_altsp_el2">ALTSP_EL2, bit \[55\]</span>  
<span id="field_aarch64_mpam2_el2_fieldset_1_altsp_el2_altsp_el2">When FEAT_RME is implemented and MPAMIDR_EL1.HAS_ALTSP == `'1'`:</span>  
Select alternative PARTID space for PARTIDs in MPAM2_EL2 when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.ALTSP_HEN is 1.

| **ALTSP_EL2** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|---------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`         | When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.ALTSP_HEN is 1, selects the primary PARTID space for MPAM2_EL2.PARTID_I and MPAM2_EL2.PARTID_D.     |
| `'1'`         | When <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.ALTSP_HEN is 1, selects the alternative PARTID space for MPAM2_EL2.PARTID_I and MPAM2_EL2.PARTID_D. |

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-4-In-an-MPAMv1-PE-with-FEAT-RME--selection-of-primary-or-alternative-PARTID-space?lang=en#chdjdiefg3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-4-In-an-MPAMv1-PE-with-FEAT-RME--selection-of-primary-or-alternative-PARTID-space?lang=en#chdjdiefg3">In a PE with FEAT_RME, selection of primary or alternative PARTID space</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mpam2_el2_fieldset_1_altsp_el2_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_mpam2_el2_fieldset_1_altsp_frcd">ALTSP_FRCD, bit \[54\]</span>  
<span id="field_aarch64_mpam2_el2_fieldset_1_altsp_frcd_altsp_frcd">When FEAT_RME is implemented and MPAMIDR_EL1.HAS_ALTSP == `'1'`:</span>  
Alternative PARTID forced for PARTIDs in this register.

| **ALTSP_FRCD** | **Meaning**                                                          |
|----------------|----------------------------------------------------------------------|
| `'0'`          | The PARTIDs in this register are using the primary PARTID space.     |
| `'1'`          | The PARTIDs in this register are using the alternative PARTID space. |

This bit indicates that a higher Exception level has forced the PARTIDs in this register to use the alternative PARTID space defined for the current Security state. In EL2, it is also 1 when MPAM2_EL2.ALTSP_EL2 is 1.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-4-In-an-MPAMv1-PE-with-FEAT-RME--selection-of-primary-or-alternative-PARTID-space?lang=en#chdjdiefg3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-4-In-an-MPAMv1-PE-with-FEAT-RME--selection-of-primary-or-alternative-PARTID-space?lang=en#chdjdiefg3">In a PE with FEAT_RME, selection of primary or alternative PARTID space</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Accessing this field has the following behavior:

- When !UsePrimarySpaceEL2(), access to this field is RAO/WI.
- Otherwise, access to this field is RAZ/WI.

<span id="field_aarch64_mpam2_el2_fieldset_1_altsp_frcd_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

Bits \[53:51\]  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_mpam2_el2_fieldset_1_enmpamsm">EnMPAMSM, bit \[50\]</span>  
<span id="field_aarch64_mpam2_el2_fieldset_1_enmpamsm_enmpamsm">When FEAT_SME is implemented:</span>  
Traps execution at EL1 of instructions that directly access the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-17-MPAMSM-EL1--MPAM-Streaming-Mode-Register?lang=en#reg_aarch64_mpamsm_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-17-MPAMSM-EL1--MPAM-Streaming-Mode-Register?lang=en#reg_aarch64_mpamsm_el1">MPAMSM_EL1</a> register to EL2. The exception is reported using <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a>.EC syndrome value `0x18`.

| **EnMPAMSM** | **Meaning**                                                               |
|--------------|---------------------------------------------------------------------------|
| `'0'`        | This control causes execution of these instructions at EL1 to be trapped. |
| `'1'`        | This control does not cause execution of any instructions to be trapped.  |

This field has no effect on accesses to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-17-MPAMSM-EL1--MPAM-Streaming-Mode-Register?lang=en#reg_aarch64_mpamsm_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-17-MPAMSM-EL1--MPAM-Streaming-Mode-Register?lang=en#reg_aarch64_mpamsm_el1">MPAMSM_EL1</a> from EL2 or EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mpam2_el2_fieldset_1_enmpamsm_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_mpam2_el2_fieldset_1_trapmpam0el1">TRAPMPAM0EL1, bit \[49\]</span>  
Trap accesses from EL1 to the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-1-MPAM0-EL1--MPAM0-Register--EL1-?lang=en#reg_aarch64_mpam0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-1-MPAM0-EL1--MPAM0-Register--EL1-?lang=en#reg_aarch64_mpam0_el1">MPAM0_EL1</a> register trap to EL2.

| **TRAPMPAM0EL1** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`            | Accesses to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-1-MPAM0-EL1--MPAM0-Register--EL1-?lang=en#reg_aarch64_mpam0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-1-MPAM0-EL1--MPAM0-Register--EL1-?lang=en#reg_aarch64_mpam0_el1">MPAM0_EL1</a> from EL1 are not trapped.    |
| `'1'`            | Accesses to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-1-MPAM0-EL1--MPAM0-Register--EL1-?lang=en#reg_aarch64_mpam0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-1-MPAM0-EL1--MPAM0-Register--EL1-?lang=en#reg_aarch64_mpam0_el1">MPAM0_EL1</a> from EL1 are trapped to EL2. |

The reset behavior of this field is:

- On a Warm reset:
  - When EL3 is not implemented, this field resets to `'1'`.
  - When EL3 is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mpam2_el2_fieldset_1_trapmpam1el1">TRAPMPAM1EL1, bit \[48\]</span>  
Trap accesses from EL1 to the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1">MPAM1_EL1</a> register trap to EL2.

| **TRAPMPAM1EL1** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`            | Accesses to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1">MPAM1_EL1</a> from EL1 are not trapped.    |
| `'1'`            | Accesses to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1">MPAM1_EL1</a> from EL1 are trapped to EL2. |

The reset behavior of this field is:

- On a Warm reset:
  - When EL3 is not implemented, this field resets to `'1'`.
  - When EL3 is implemented, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mpam2_el2_fieldset_1_pmg_d">PMG_D, bits \[47:40\]</span>  
Performance monitoring group for data accesses.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mpam2_el2_fieldset_1_pmg_i">PMG_I, bits \[39:32\]</span>  
Performance monitoring group for instruction accesses.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mpam2_el2_fieldset_1_partid_d">PARTID_D, bits \[31:16\]</span>  
Partition ID for data accesses, including load and store accesses, made from EL2.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mpam2_el2_fieldset_1_partid_i">PARTID_I, bits \[15:0\]</span>  
Partition ID for instruction accesses made from EL2.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing MPAM2_EL2

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.E2H is 1, without explicit synchronization, accesses from EL2 using the accessor name `MPAM2_EL2` or `MPAM1_EL1` are not guaranteed to be ordered with respect to accesses using the other accessor name.

None of the fields in this register are permitted to be cached in a TLB.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, MPAM2_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1010'` | `'0101'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_MPAM) && IsFeatureImplemented(FEAT_AA64EL2)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'xx1'} then
            if HaveEL(EL3) && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
                if EL3SDDUndef() then
                    Undefined();
                else
                    AArch64_SystemAccessTrap(EL3, 0x18);
                end;
            elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
                if EL3SDDUndef() then
                    Undefined();
                else
                    AArch64_SystemAccessTrap(EL3, 0x18);
                end;
            else
                AArch64_SystemAccessTrap(EL2, 0x18);
            end;
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadMPAM2_EL2();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadMPAM2_EL2();
    end;

###### `MSR MPAM2_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1010'` | `'0101'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_MPAM) && IsFeatureImplemented(FEAT_AA64EL2)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'xx1'} then
            if HaveEL(EL3) && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
                if EL3SDDUndef() then
                    Undefined();
                else
                    AArch64_SystemAccessTrap(EL3, 0x18);
                end;
            elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
                if EL3SDDUndef() then
                    Undefined();
                else
                    AArch64_SystemAccessTrap(EL3, 0x18);
                end;
            else
                AArch64_SystemAccessTrap(EL2, 0x18);
            end;
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteMPAM2_EL2(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteMPAM2_EL2(X{64}(t));
    end;

###### `MRS <Xt>, MPAM1_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1010'` | `'0101'` | `'000'` |

    if !IsFeatureImplemented(FEAT_MPAM) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if HaveEL(EL3) && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif EL2Enabled() && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM2_EL2().TRAPMPAM1EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_MPAMv2) && MPAMHCR_EL2().nTRAPMPAM1EL1 == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            X{64}(t) = NVMem(0x900);
        else
            X{64}(t) = DirectReadMPAM1_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif ELIsInHost(EL2) then
            X{64}(t) = DirectReadMPAM2_EL2();
        else
            X{64}(t) = DirectReadMPAM1_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadMPAM1_EL1();
    end;

###### `MSR MPAM1_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1010'` | `'0101'` | `'000'` |

    if !IsFeatureImplemented(FEAT_MPAM) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if HaveEL(EL3) && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif EL2Enabled() && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM2_EL2().TRAPMPAM1EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_MPAMv2) && MPAMHCR_EL2().nTRAPMPAM1EL1 == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            NVMem(0x900) = X{64}(t);
        else
            DirectWriteMPAM1_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && (IsFeatureImplemented(FEAT_MPAMv0p1) || IsFeatureImplemented(FEAT_MPAMv1p0)) && MPAM3_EL3().TRAPLOWER == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif ELIsInHost(EL2) then
            DirectWriteMPAM2_EL2(X{64}(t));
        else
            DirectWriteMPAM1_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteMPAM1_EL1(X{64}(t));
    end;
