##### ​D24.2.50
FGWTE3_EL3, Fine-Grained Write Traps EL3

##### D24.2.50 FGWTE3_EL3, Fine-Grained Write Traps EL3

The FGWTE3_EL3 characteristics are:

Purpose  
Provides controls for traps of `MSR` and `MSRR` writes to specified EL3 System registers.

<!-- -->

Configuration  
This register is present only when EL3 is implemented, FEAT_FGWTE3 is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to FGWTE3_EL3 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
FGWTE3_EL3 is a 64-bit register.

###### Field descriptions

<div id="aarch64_fgwte3_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a265?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a265" />

</div>

`MSR` accesses are trapped to EL3 and reported with EC syndrome value `0x18`.

`MSRR` accesses are trapped to EL3 and reported with EC syndrome value `0x14`.

The bits in this register are sticky. Writes to these bits have the following properties:

- A write of `'0'` is ignored.
- A write of `'1'` updates the bit to 1.

<span id="field_aarch64_fgwte3_el3_fieldset_0_reserved">Bits \[63:23\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_fgwte3_el3_fieldset_0_gpcbw_el3">GPCBW_EL3, bit \[22\]</span>  
<span id="field_aarch64_fgwte3_el3_fieldset_0_gpcbw_el3_gpcbw_el3">When FEAT_RME_GPC3 is implemented:</span>  
Traps accesses of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-54-GPCBW-EL3--Granule-Protection-Check-Bypass-Window-Register--EL3-?lang=en#reg_aarch64_gpcbw_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-54-GPCBW-EL3--Granule-Protection-Check-Bypass-Window-Register--EL3-?lang=en#reg_aarch64_gpcbw_el3">GPCBW_EL3</a> to EL3.

| **GPCBW_EL3** | **Meaning**                                                                                      |
|---------------|--------------------------------------------------------------------------------------------------|
| `'0'`         | This control does not cause any instructions to be trapped.                                      |
| `'1'`         | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is W1S.

<span id="field_aarch64_fgwte3_el3_fieldset_0_gpcbw_el3_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_fgwte3_el3_fieldset_0_vbar_el3">VBAR_EL3, bit \[21\]</span>  
Traps accesses of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-222-VBAR-EL3--Vector-Base-Address-Register--EL3-?lang=en#reg_aarch64_vbar_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-222-VBAR-EL3--Vector-Base-Address-Register--EL3-?lang=en#reg_aarch64_vbar_el3">VBAR_EL3</a> to EL3.

| **VBAR_EL3** | **Meaning**                                                                                      |
|--------------|--------------------------------------------------------------------------------------------------|
| `'0'`        | This control does not cause any instructions to be trapped.                                      |
| `'1'`        | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is W1S.

<!-- -->

<span id="field_aarch64_fgwte3_el3_fieldset_0_ttbr0_el3">TTBR0_EL3, bit \[20\]</span>  
Traps accesses of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-217-TTBR0-EL3--Translation-Table-Base-Register-0--EL3-?lang=en#reg_aarch64_ttbr0_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-217-TTBR0-EL3--Translation-Table-Base-Register-0--EL3-?lang=en#reg_aarch64_ttbr0_el3">TTBR0_EL3</a> to EL3.

| **TTBR0_EL3** | **Meaning**                                                                                      |
|---------------|--------------------------------------------------------------------------------------------------|
| `'0'`         | This control does not cause any instructions to be trapped.                                      |
| `'1'`         | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is W1S.

<!-- -->

<span id="field_aarch64_fgwte3_el3_fieldset_0_tpidr_el3">TPIDR_EL3, bit \[19\]</span>  
Traps accesses of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-213-TPIDR-EL3--EL3-Software-Thread-ID-Register?lang=en#reg_aarch64_tpidr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-213-TPIDR-EL3--EL3-Software-Thread-ID-Register?lang=en#reg_aarch64_tpidr_el3">TPIDR_EL3</a> to EL3.

| **TPIDR_EL3** | **Meaning**                                                                                      |
|---------------|--------------------------------------------------------------------------------------------------|
| `'0'`         | This control does not cause any instructions to be trapped.                                      |
| `'1'`         | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is W1S.

<!-- -->

<span id="field_aarch64_fgwte3_el3_fieldset_0_tcr_el3">TCR_EL3, bit \[18\]</span>  
Traps accesses of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-203-TCR-EL3--Translation-Control-Register--EL3-?lang=en#reg_aarch64_tcr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-203-TCR-EL3--Translation-Control-Register--EL3-?lang=en#reg_aarch64_tcr_el3">TCR_EL3</a> to EL3.

| **TCR_EL3** | **Meaning**                                                                                      |
|-------------|--------------------------------------------------------------------------------------------------|
| `'0'`       | This control does not cause any instructions to be trapped.                                      |
| `'1'`       | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is W1S.

<!-- -->

<span id="fieldset_aarch64_fgwte3_el3_fieldset_0_spmrootcr_el3">SPMROOTCR_EL3, bit \[17\]</span>  
<span id="field_aarch64_fgwte3_el3_fieldset_0_spmrootcr_el3_spmrootcr_el3">When FEAT_RME is implemented and FEAT_SPMU is implemented:</span>  
Traps accesses of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-48-SPMROOTCR-EL3--System-Performance-Monitors-Root-and-Realm-Control-Register?lang=en#reg_aarch64_spmrootcr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-48-SPMROOTCR-EL3--System-Performance-Monitors-Root-and-Realm-Control-Register?lang=en#reg_aarch64_spmrootcr_el3">SPMROOTCR_EL3</a> to EL3.

| **SPMROOTCR_EL3** | **Meaning**                                                                                      |
|-------------------|--------------------------------------------------------------------------------------------------|
| `'0'`             | This control does not cause any instructions to be trapped.                                      |
| `'1'`             | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is W1S.

<span id="field_aarch64_fgwte3_el3_fieldset_0_spmrootcr_el3_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_fgwte3_el3_fieldset_0_sctlr2_el3">SCTLR2_EL3, bit \[16\]</span>  
<span id="field_aarch64_fgwte3_el3_fieldset_0_sctlr2_el3_sctlr2_el3">When FEAT_SCTLR2 is implemented:</span>  
Traps accesses of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-179-SCTLR2-EL3--System-Control-Register--EL3-?lang=en#reg_aarch64_sctlr2_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-179-SCTLR2-EL3--System-Control-Register--EL3-?lang=en#reg_aarch64_sctlr2_el3">SCTLR2_EL3</a> to EL3.

| **SCTLR2_EL3** | **Meaning**                                                                                      |
|----------------|--------------------------------------------------------------------------------------------------|
| `'0'`          | This control does not cause any instructions to be trapped.                                      |
| `'1'`          | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is W1S.

<span id="field_aarch64_fgwte3_el3_fieldset_0_sctlr2_el3_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_fgwte3_el3_fieldset_0_sctlr_el3">SCTLR_EL3, bit \[15\]</span>  
Traps accesses of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-184-SCTLR-EL3--System-Control-Register--EL3-?lang=en#reg_aarch64_sctlr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-184-SCTLR-EL3--System-Control-Register--EL3-?lang=en#reg_aarch64_sctlr_el3">SCTLR_EL3</a> to EL3.

| **SCTLR_EL3** | **Meaning**                                                                                      |
|---------------|--------------------------------------------------------------------------------------------------|
| `'0'`         | This control does not cause any instructions to be trapped.                                      |
| `'1'`         | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is W1S.

<!-- -->

<span id="fieldset_aarch64_fgwte3_el3_fieldset_0_pir_el3">PIR_EL3, bit \[14\]</span>  
<span id="field_aarch64_fgwte3_el3_fieldset_0_pir_el3_pir_el3">When FEAT_S1PIE is implemented:</span>  
Traps accesses of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-152-PIR-EL3--Permission-Indirection-Register-3--EL3-?lang=en#reg_aarch64_pir_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-152-PIR-EL3--Permission-Indirection-Register-3--EL3-?lang=en#reg_aarch64_pir_el3">PIR_EL3</a> to EL3.

| **PIR_EL3** | **Meaning**                                                                                      |
|-------------|--------------------------------------------------------------------------------------------------|
| `'0'`       | This control does not cause any instructions to be trapped.                                      |
| `'1'`       | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is W1S.

<span id="field_aarch64_fgwte3_el3_fieldset_0_pir_el3_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_fgwte3_el3_fieldset_0_mpam3_el3">MPAM3_EL3, bit \[13\]</span>  
<span id="field_aarch64_fgwte3_el3_fieldset_0_mpam3_el3_mpam3_el3">When FEAT_MPAM is implemented:</span>  
Traps accesses of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-12-MPAM-registers/-D24-12-4-MPAM3-EL3--MPAM3-Register--EL3-?lang=en#reg_aarch64_mpam3_el3">MPAM3_EL3</a> to EL3.

| **MPAM3_EL3** | **Meaning**                                                                                      |
|---------------|--------------------------------------------------------------------------------------------------|
| `'0'`         | This control does not cause any instructions to be trapped.                                      |
| `'1'`         | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is W1S.

<span id="field_aarch64_fgwte3_el3_fieldset_0_mpam3_el3_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_fgwte3_el3_fieldset_0_mecid_rl_a_el3">MECID_RL_A_EL3, bit \[12\]</span>  
<span id="field_aarch64_fgwte3_el3_fieldset_0_mecid_rl_a_el3_mecid_rl_a_el3">When FEAT_MEC is implemented:</span>  
Traps accesses of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-136-MECID-RL-A-EL3--Realm-PA-space-Alternate-MECID-for-EL3-stage-1-translation-regime?lang=en#reg_aarch64_mecid_rl_a_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-136-MECID-RL-A-EL3--Realm-PA-space-Alternate-MECID-for-EL3-stage-1-translation-regime?lang=en#reg_aarch64_mecid_rl_a_el3">MECID_RL_A_EL3</a> to EL3.

| **MECID_RL_A_EL3** | **Meaning**                                                                                      |
|--------------------|--------------------------------------------------------------------------------------------------|
| `'0'`              | This control does not cause any instructions to be trapped.                                      |
| `'1'`              | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is W1S.

<span id="field_aarch64_fgwte3_el3_fieldset_0_mecid_rl_a_el3_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_fgwte3_el3_fieldset_0_mdcr_el3">MDCR_EL3, bit \[11\]</span>  
Traps accesses of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-18-MDCR-EL3--Monitor-Debug-Configuration-Register--EL3-?lang=en#reg_aarch64_mdcr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-18-MDCR-EL3--Monitor-Debug-Configuration-Register--EL3-?lang=en#reg_aarch64_mdcr_el3">MDCR_EL3</a> to EL3.

| **MDCR_EL3** | **Meaning**                                                                                      |
|--------------|--------------------------------------------------------------------------------------------------|
| `'0'`        | This control does not cause any instructions to be trapped.                                      |
| `'1'`        | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is W1S.

<!-- -->

<span id="fieldset_aarch64_fgwte3_el3_fieldset_0_mair2_el3">MAIR2_EL3, bit \[10\]</span>  
<span id="field_aarch64_fgwte3_el3_fieldset_0_mair2_el3_mair2_el3">When FEAT_AIE is implemented:</span>  
Traps accesses of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-127-MAIR2-EL3--Extended-Memory-Attribute-Indirection-Register--EL3-?lang=en#reg_aarch64_mair2_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-127-MAIR2-EL3--Extended-Memory-Attribute-Indirection-Register--EL3-?lang=en#reg_aarch64_mair2_el3">MAIR2_EL3</a> to EL3.

| **MAIR2_EL3** | **Meaning**                                                                                      |
|---------------|--------------------------------------------------------------------------------------------------|
| `'0'`         | This control does not cause any instructions to be trapped.                                      |
| `'1'`         | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is W1S.

<span id="field_aarch64_fgwte3_el3_fieldset_0_mair2_el3_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_fgwte3_el3_fieldset_0_mair_el3">MAIR_EL3, bit \[9\]</span>  
Traps accesses of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-130-MAIR-EL3--Memory-Attribute-Indirection-Register--EL3-?lang=en#reg_aarch64_mair_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-130-MAIR-EL3--Memory-Attribute-Indirection-Register--EL3-?lang=en#reg_aarch64_mair_el3">MAIR_EL3</a> to EL3.

| **MAIR_EL3** | **Meaning**                                                                                      |
|--------------|--------------------------------------------------------------------------------------------------|
| `'0'`        | This control does not cause any instructions to be trapped.                                      |
| `'1'`        | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is W1S.

<!-- -->

<span id="fieldset_aarch64_fgwte3_el3_fieldset_0_gptbr_el3">GPTBR_EL3, bit \[8\]</span>  
<span id="field_aarch64_fgwte3_el3_fieldset_0_gptbr_el3_gptbr_el3">When FEAT_RME is implemented:</span>  
Traps accesses of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-56-GPTBR-EL3--Granule-Protection-Table-Base-Register?lang=en#reg_aarch64_gptbr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-56-GPTBR-EL3--Granule-Protection-Table-Base-Register?lang=en#reg_aarch64_gptbr_el3">GPTBR_EL3</a> to EL3.

| **GPTBR_EL3** | **Meaning**                                                                                      |
|---------------|--------------------------------------------------------------------------------------------------|
| `'0'`         | This control does not cause any instructions to be trapped.                                      |
| `'1'`         | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is W1S.

<span id="field_aarch64_fgwte3_el3_fieldset_0_gptbr_el3_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_fgwte3_el3_fieldset_0_gpccr_el3">GPCCR_EL3, bit \[7\]</span>  
<span id="field_aarch64_fgwte3_el3_fieldset_0_gpccr_el3_gpccr_el3">When FEAT_RME is implemented:</span>  
Traps accesses of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-55-GPCCR-EL3--Granule-Protection-Check-Control-Register--EL3-?lang=en#reg_aarch64_gpccr_el3">GPCCR_EL3</a> to EL3.

| **GPCCR_EL3** | **Meaning**                                                                                      |
|---------------|--------------------------------------------------------------------------------------------------|
| `'0'`         | This control does not cause any instructions to be trapped.                                      |
| `'1'`         | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is W1S.

<span id="field_aarch64_fgwte3_el3_fieldset_0_gpccr_el3_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_fgwte3_el3_fieldset_0_gcspr_el3">GCSPR_EL3, bit \[6\]</span>  
<span id="field_aarch64_fgwte3_el3_fieldset_0_gcspr_el3_gcspr_el3">When FEAT_GCS is implemented:</span>  
Traps accesses of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-11-Guarded-Control-Stack-registers/-D24-11-8-GCSPR-EL3--Guarded-Control-Stack-Pointer-Register--EL3-?lang=en#reg_aarch64_gcspr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-11-Guarded-Control-Stack-registers/-D24-11-8-GCSPR-EL3--Guarded-Control-Stack-Pointer-Register--EL3-?lang=en#reg_aarch64_gcspr_el3">GCSPR_EL3</a> to EL3.

| **GCSPR_EL3** | **Meaning**                                                                                      |
|---------------|--------------------------------------------------------------------------------------------------|
| `'0'`         | This control does not cause any instructions to be trapped.                                      |
| `'1'`         | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is W1S.

<span id="field_aarch64_fgwte3_el3_fieldset_0_gcspr_el3_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_fgwte3_el3_fieldset_0_gcscr_el3">GCSCR_EL3, bit \[5\]</span>  
<span id="field_aarch64_fgwte3_el3_fieldset_0_gcscr_el3_gcscr_el3">When FEAT_GCS is implemented:</span>  
Traps accesses of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-11-Guarded-Control-Stack-registers/-D24-11-3-GCSCR-EL3--Guarded-Control-Stack-Control-Register--EL3-?lang=en#reg_aarch64_gcscr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-11-Guarded-Control-Stack-registers/-D24-11-3-GCSCR-EL3--Guarded-Control-Stack-Control-Register--EL3-?lang=en#reg_aarch64_gcscr_el3">GCSCR_EL3</a> to EL3.

| **GCSCR_EL3** | **Meaning**                                                                                      |
|---------------|--------------------------------------------------------------------------------------------------|
| `'0'`         | This control does not cause any instructions to be trapped.                                      |
| `'1'`         | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is W1S.

<span id="field_aarch64_fgwte3_el3_fieldset_0_gcscr_el3_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_fgwte3_el3_fieldset_0_amair2_el3">AMAIR2_EL3, bit \[4\]</span>  
<span id="field_aarch64_fgwte3_el3_fieldset_0_amair2_el3_amair2_el3">When FEAT_AIE is implemented:</span>  
Traps accesses of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-16-AMAIR2-EL3--Extended-Auxiliary-Memory-Attribute-Indirection-Register--EL3-?lang=en#reg_aarch64_amair2_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-16-AMAIR2-EL3--Extended-Auxiliary-Memory-Attribute-Indirection-Register--EL3-?lang=en#reg_aarch64_amair2_el3">AMAIR2_EL3</a> to EL3.

| **AMAIR2_EL3** | **Meaning**                                                                                      |
|----------------|--------------------------------------------------------------------------------------------------|
| `'0'`          | This control does not cause any instructions to be trapped.                                      |
| `'1'`          | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is W1S.

<span id="field_aarch64_fgwte3_el3_fieldset_0_amair2_el3_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_fgwte3_el3_fieldset_0_amair_el3">AMAIR_EL3, bit \[3\]</span>  
Traps accesses of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-19-AMAIR-EL3--Auxiliary-Memory-Attribute-Indirection-Register--EL3-?lang=en#reg_aarch64_amair_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-19-AMAIR-EL3--Auxiliary-Memory-Attribute-Indirection-Register--EL3-?lang=en#reg_aarch64_amair_el3">AMAIR_EL3</a> to EL3.

| **AMAIR_EL3** | **Meaning**                                                                                      |
|---------------|--------------------------------------------------------------------------------------------------|
| `'0'`         | This control does not cause any instructions to be trapped.                                      |
| `'1'`         | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is W1S.

<!-- -->

<span id="field_aarch64_fgwte3_el3_fieldset_0_afsr1_el3">AFSR1_EL3, bit \[2\]</span>  
Traps accesses of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-12-AFSR1-EL3--Auxiliary-Fault-Status-Register-1--EL3-?lang=en#reg_aarch64_afsr1_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-12-AFSR1-EL3--Auxiliary-Fault-Status-Register-1--EL3-?lang=en#reg_aarch64_afsr1_el3">AFSR1_EL3</a> to EL3.

| **AFSR1_EL3** | **Meaning**                                                                                      |
|---------------|--------------------------------------------------------------------------------------------------|
| `'0'`         | This control does not cause any instructions to be trapped.                                      |
| `'1'`         | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is W1S.

<!-- -->

<span id="field_aarch64_fgwte3_el3_fieldset_0_afsr0_el3">AFSR0_EL3, bit \[1\]</span>  
Traps accesses of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-9-AFSR0-EL3--Auxiliary-Fault-Status-Register-0--EL3-?lang=en#reg_aarch64_afsr0_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-9-AFSR0-EL3--Auxiliary-Fault-Status-Register-0--EL3-?lang=en#reg_aarch64_afsr0_el3">AFSR0_EL3</a> to EL3.

| **AFSR0_EL3** | **Meaning**                                                                                      |
|---------------|--------------------------------------------------------------------------------------------------|
| `'0'`         | This control does not cause any instructions to be trapped.                                      |
| `'1'`         | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is W1S.

<!-- -->

<span id="field_aarch64_fgwte3_el3_fieldset_0_actlr_el3">ACTLR_EL3, bit \[0\]</span>  
Traps accesses of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-6-ACTLR-EL3--Auxiliary-Control-Register--EL3-?lang=en#reg_aarch64_actlr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-6-ACTLR-EL3--Auxiliary-Control-Register--EL3-?lang=en#reg_aarch64_actlr_el3">ACTLR_EL3</a> to EL3.

| **ACTLR_EL3** | **Meaning**                                                                                      |
|---------------|--------------------------------------------------------------------------------------------------|
| `'0'`         | This control does not cause any instructions to be trapped.                                      |
| `'1'`         | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is W1S.

###### Accessing FGWTE3_EL3

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, FGWTE3_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0001'` | `'0001'` | `'101'` |

    if !(HaveEL(EL3) && IsFeatureImplemented(FEAT_FGWTE3) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadFGWTE3_EL3();
    end;

###### `MSR FGWTE3_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0001'` | `'0001'` | `'101'` |

    if !(HaveEL(EL3) && IsFeatureImplemented(FEAT_FGWTE3) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        DirectWriteFGWTE3_EL3(X{64}(t));
    end;
