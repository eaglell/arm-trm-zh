##### ​D24.12.4
MPAM3_EL3, MPAM3 Register (EL3)

##### D24.12.4 MPAM3_EL3, MPAM3 Register (EL3)

The MPAM3_EL3 characteristics are:

Purpose  
Holds information to generate MPAM labels for memory requests when executing at EL3.

<!-- -->

Configuration  
AArch64 System register MPAM3_EL3 bit \[63\] is architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-3-MPAM2-EL2--MPAM2-Register--EL2-?lang=en#reg_aarch64_mpam2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-3-MPAM2-EL2--MPAM2-Register--EL2-?lang=en#reg_aarch64_mpam2_el2">MPAM2_EL2[63]</a> when (FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p0 is implemented), EL3 is implemented, and EL2 is implemented.

AArch64 System register MPAM3_EL3 bit \[63\] is architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1">MPAM1_EL1[63]</a> when (FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p0 is implemented), EL3 is implemented, and EL1 is implemented.

This register is present only when FEAT_MPAM is implemented. Otherwise, direct accesses to MPAM3_EL3 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
MPAM3_EL3 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_mpam3_el3_fieldset_0">When FEAT_MPAMv2 is implemented:</span>  
<div id="aarch64_mpam3_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89bf6?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89bf6" />

</div>

<span id="fieldset_aarch64_mpam3_el3_fieldset_0_altpmg">altPMG, bits \[63:48\]</span>  
<span id="field_aarch64_mpam3_el3_fieldset_0_altpmg_altpmg">When MPAMIDR_EL1.HAS_ALT_ID == `'1'`:</span>  
Alternative performance monitoring group for accesses made from EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mpam3_el3_fieldset_0_altpmg_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_mpam3_el3_fieldset_0_pmg">PMG, bits \[47:32\]</span>  
Performance monitoring group for accesses made from EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch64_mpam3_el3_fieldset_0_altpartid">altPARTID, bits \[31:16\]</span>  
<span id="field_aarch64_mpam3_el3_fieldset_0_altpartid_altpartid">When MPAMIDR_EL1.HAS_ALT_ID == `'1'`:</span>  
Alternative Partition ID for accesses made from EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mpam3_el3_fieldset_0_altpartid_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_mpam3_el3_fieldset_0_partid">PARTID, bits \[15:0\]</span>  
Partition ID for accesses made from EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_aarch64_mpam3_el3_fieldset_1">Otherwise:</span>  
<div id="aarch64_mpam3_el3_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b197?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b197" />

</div>

<span id="field_aarch64_mpam3_el3_fieldset_1_mpamen">MPAMEN, bit \[63\]</span>  
MPAM Enable. MPAM is enabled when MPAMEN == 1. When disabled, all PARTIDs and PMGs are output as their default value in the corresponding ID space.

Values of this field are:

| **MPAMEN** | **Meaning**                                                                                          |
|------------|------------------------------------------------------------------------------------------------------|
| `'0'`      | The default PARTID and default PMG are output in MPAM information when executing at any ELn.         |
| `'1'`      | MPAM information is output based on the MPAMn_ELx register for ELn according the MPAM configuration. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is RW.

<span id="field_aarch64_mpam3_el3_fieldset_1_traplower">TRAPLOWER, bit \[62\]</span>  
Trap direct accesses to MPAM System registers that are not <span class="small">UNDEFINED</span> from all ELn lower than EL3.

| **TRAPLOWER** | **Meaning**                                                               |
|---------------|---------------------------------------------------------------------------|
| `'0'`         | Do not force trapping of direct accesses of MPAM System registers to EL3. |
| `'1'`         | Force direct accesses of MPAM System registers to trap to EL3.            |

> #### Note
>
> This trap is higher priority than any of the traps controlled by MPAM \_EL2 registers.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'1'`.

<span id="fieldset_aarch64_mpam3_el3_fieldset_1_sdeflt">SDEFLT, bit \[61\]</span>  
<span id="field_aarch64_mpam3_el3_fieldset_1_sdeflt_sdeflt">When (FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented) and MPAMIDR_EL1.HAS_SDEFLT == `'1'`:</span>  
SDEFLT overrides the PARTID and PMG with the default PARTID and default PMG when executing in the Secure state.

| **SDEFLT** | **Meaning**                                                                                     |
|------------|-------------------------------------------------------------------------------------------------|
| `'0'`      | The PARTID and PMG are determined normally in the Secure state.                                 |
| `'1'`      | When executing in the Secure state, the PARTID is always PARTID 0, and the PMG is always PMG 0. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mpam3_el3_fieldset_1_sdeflt_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_mpam3_el3_fieldset_1_force_ns">FORCE_NS, bit \[60\]</span>  
<span id="field_aarch64_mpam3_el3_fieldset_1_force_ns_force_ns">When FEAT_MPAMv0p1 is implemented and MPAMIDR_EL1.HAS_FORCE_NS == `'1'`:</span>  
FORCE_NS forces MPAM_NS to always be 1 in the Secure state.

| **FORCE_NS** | **Meaning**                                      |
|--------------|--------------------------------------------------|
| `'0'`        | MPAM_NS is 0 when executing in the Secure state. |
| `'1'`        | MPAM_NS is 1 when executing in the Secure state. |

An implementation is permitted to have this field as RAO if the implementation does not support generating MPAM_NS as 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mpam3_el3_fieldset_1_force_ns_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_mpam3_el3_fieldset_1_reserved">Bits \[59:58\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_mpam3_el3_fieldset_1_altsp_hen">ALTSP_HEN, bit \[57\]</span>  
<span id="field_aarch64_mpam3_el3_fieldset_1_altsp_hen_altsp_hen">When FEAT_RME is implemented and MPAMIDR_EL1.HAS_ALTSP == `'1'`:</span>  
Hierarchical enable for alternative PARTID space controls. Alternative PARTID space controls in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-3-MPAM2-EL2--MPAM2-Register--EL2-?lang=en#reg_aarch64_mpam2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-3-MPAM2-EL2--MPAM2-Register--EL2-?lang=en#reg_aarch64_mpam2_el2">MPAM2_EL2</a> have no effect when this field is zero.

| **ALTSP_HEN** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|---------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`         | Disable alternative PARTID space controls in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-3-MPAM2-EL2--MPAM2-Register--EL2-?lang=en#reg_aarch64_mpam2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-3-MPAM2-EL2--MPAM2-Register--EL2-?lang=en#reg_aarch64_mpam2_el2">MPAM2_EL2</a>. The PARTID space for PARTIDs in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-3-MPAM2-EL2--MPAM2-Register--EL2-?lang=en#reg_aarch64_mpam2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-3-MPAM2-EL2--MPAM2-Register--EL2-?lang=en#reg_aarch64_mpam2_el2">MPAM2_EL2</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1">MPAM1_EL1</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-1-MPAM0-EL1--MPAM0-Register--EL1-?lang=en#reg_aarch64_mpam0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-1-MPAM0-EL1--MPAM0-Register--EL1-?lang=en#reg_aarch64_mpam0_el1">MPAM0_EL1</a> is selected by MPAM3_EL3.ALTSP_HFC. |
| `'1'`         | Enable alternative PARTID space controls in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-3-MPAM2-EL2--MPAM2-Register--EL2-?lang=en#reg_aarch64_mpam2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-3-MPAM2-EL2--MPAM2-Register--EL2-?lang=en#reg_aarch64_mpam2_el2">MPAM2_EL2</a> to control the PARTID space used for PARTIDs in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-3-MPAM2-EL2--MPAM2-Register--EL2-?lang=en#reg_aarch64_mpam2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-3-MPAM2-EL2--MPAM2-Register--EL2-?lang=en#reg_aarch64_mpam2_el2">MPAM2_EL2</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1">MPAM1_EL1</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-1-MPAM0-EL1--MPAM0-Register--EL1-?lang=en#reg_aarch64_mpam0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-1-MPAM0-EL1--MPAM0-Register--EL1-?lang=en#reg_aarch64_mpam0_el1">MPAM0_EL1</a>.                      |

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-4-In-an-MPAMv1-PE-with-FEAT-RME--selection-of-primary-or-alternative-PARTID-space?lang=en#chdjdiefg3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-4-In-an-MPAMv1-PE-with-FEAT-RME--selection-of-primary-or-alternative-PARTID-space?lang=en#chdjdiefg3">In a PE with FEAT_RME, selection of primary or alternative PARTID space</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mpam3_el3_fieldset_1_altsp_hen_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_mpam3_el3_fieldset_1_altsp_hfc">ALTSP_HFC, bit \[56\]</span>  
<span id="field_aarch64_mpam3_el3_fieldset_1_altsp_hfc_altsp_hfc">When FEAT_RME is implemented and MPAMIDR_EL1.HAS_ALTSP == `'1'`:</span>  
Hierarchical force of alternative PARTID space controls. When MPAM3_EL3.ALTSP_HEN is 0, the PARTID space for PARTIDs in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-3-MPAM2-EL2--MPAM2-Register--EL2-?lang=en#reg_aarch64_mpam2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-3-MPAM2-EL2--MPAM2-Register--EL2-?lang=en#reg_aarch64_mpam2_el2">MPAM2_EL2</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1">MPAM1_EL1</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-1-MPAM0-EL1--MPAM0-Register--EL1-?lang=en#reg_aarch64_mpam0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-1-MPAM0-EL1--MPAM0-Register--EL1-?lang=en#reg_aarch64_mpam0_el1">MPAM0_EL1</a> is selected by the value of this bit.

| **ALTSP_HFC** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|---------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`         | When MPAM3_EL3.ALTSP_HEN is 0, the PARTID space of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-3-MPAM2-EL2--MPAM2-Register--EL2-?lang=en#reg_aarch64_mpam2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-3-MPAM2-EL2--MPAM2-Register--EL2-?lang=en#reg_aarch64_mpam2_el2">MPAM2_EL2</a>.PARTID, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1">MPAM1_EL1</a>.PARTID and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-1-MPAM0-EL1--MPAM0-Register--EL1-?lang=en#reg_aarch64_mpam0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-1-MPAM0-EL1--MPAM0-Register--EL1-?lang=en#reg_aarch64_mpam0_el1">MPAM0_EL1</a>.PARTID are the primary PARTID space for the security state.        |
| `'1'`         | When MPAM3_EL3.ALTSP_HEN is 0, the PARTID space of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-3-MPAM2-EL2--MPAM2-Register--EL2-?lang=en#reg_aarch64_mpam2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-3-MPAM2-EL2--MPAM2-Register--EL2-?lang=en#reg_aarch64_mpam2_el2">MPAM2_EL2</a>.PARTID and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-2-MPAM1-EL1--MPAM1-Register--EL1-?lang=en#reg_aarch64_mpam1_el1">MPAM1_EL1</a>.PARTID and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-1-MPAM0-EL1--MPAM0-Register--EL1-?lang=en#reg_aarch64_mpam0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-1-MPAM0-EL1--MPAM0-Register--EL1-?lang=en#reg_aarch64_mpam0_el1">MPAM0_EL1</a>.PARTID are the alternative PARTID space for the security state. |

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-4-In-an-MPAMv1-PE-with-FEAT-RME--selection-of-primary-or-alternative-PARTID-space?lang=en#chdjdiefg3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-4-In-an-MPAMv1-PE-with-FEAT-RME--selection-of-primary-or-alternative-PARTID-space?lang=en#chdjdiefg3">In a PE with FEAT_RME, selection of primary or alternative PARTID space</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mpam3_el3_fieldset_1_altsp_hfc_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_mpam3_el3_fieldset_1_altsp_el3">ALTSP_EL3, bit \[55\]</span>  
<span id="field_aarch64_mpam3_el3_fieldset_1_altsp_el3_altsp_el3">When FEAT_RME is implemented and MPAMIDR_EL1.HAS_ALTSP == `'1'`:</span>  
Select alternative PARTID space for PARTIDs in MPAM3_EL3.

| **ALTSP_EL3** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|---------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`         | Selects the primary PARTID space of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.PARTID_I and MPAM3_EL3.PARTID_D.     |
| `'1'`         | Selects the alternative PARTID space of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.PARTID_I and MPAM3_EL3.PARTID_D. |

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-4-In-an-MPAMv1-PE-with-FEAT-RME--selection-of-primary-or-alternative-PARTID-space?lang=en#chdjdiefg3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D21-MPAM-PE-Architecture/-D21-2-PARTID-spaces/-D21-2-4-In-an-MPAMv1-PE-with-FEAT-RME--selection-of-primary-or-alternative-PARTID-space?lang=en#chdjdiefg3">In a PE with FEAT_RME, selection of primary or alternative PARTID space</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an <span class="small">IMPLEMENTATION DEFINED</span> value.

<span id="field_aarch64_mpam3_el3_fieldset_1_altsp_el3_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_AArch64_MPAM3_EL3_fieldset_1_Reserved">Bits \[54:53\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_mpam3_el3_fieldset_1_rt_altsp_ns">RT_ALTSP_NS, bit \[52\]</span>  
<span id="field_aarch64_mpam3_el3_fieldset_1_rt_altsp_ns_rt_altsp_ns">When FEAT_RME is implemented and MPAMIDR_EL1.HAS_ALTSP == `'1'`:</span>  
Selects whether the alternative PARTID space for the Root security state is the Secure PARTID space or the Non-secure PARTID space. <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.RT_ALTSP_NS selects the alternative PARTID space for the Root Security state when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a>.ALTSP_EL3 == 1.

| **RT_ALTSP_NS** | **Meaning**                                                                             |
|-----------------|-----------------------------------------------------------------------------------------|
| `'0'`           | The alternative PARTID space in the Root security state is the Secure PARTID space.     |
| `'1'`           | The alternative PARTID space in the Root security state is the Non-secure PARTID space. |

This field has no effect except in the Root security state (EL3).

The reset behavior of this field is:

- On a Warm reset, this field resets to an <span class="small">IMPLEMENTATION DEFINED</span> value.

<span id="field_aarch64_mpam3_el3_fieldset_1_rt_altsp_ns_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

Bits \[51:48\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_mpam3_el3_fieldset_1_pmg_d">PMG_D, bits \[47:40\]</span>  
Performance monitoring group for data accesses.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mpam3_el3_fieldset_1_pmg_i">PMG_I, bits \[39:32\]</span>  
Performance monitoring group for instruction accesses.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mpam3_el3_fieldset_1_partid_d">PARTID_D, bits \[31:16\]</span>  
Partition ID for data accesses, including load and store accesses, made from EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mpam3_el3_fieldset_1_partid_i">PARTID_I, bits \[15:0\]</span>  
Partition ID for instruction accesses made from EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing MPAM3_EL3

None of the fields in this register are permitted to be cached in a TLB.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, MPAM3_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'1010'` | `'0101'` | `'000'` |

    if !IsFeatureImplemented(FEAT_MPAM) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadMPAM3_EL3();
    end;

###### `MSR MPAM3_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'1010'` | `'0101'` | `'000'` |

    if !IsFeatureImplemented(FEAT_MPAM) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_FGWTE3) && FGWTE3_EL3().MPAM3_EL3 == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        else
            DirectWriteMPAM3_EL3(X{64}(t));
        end;
    end;
