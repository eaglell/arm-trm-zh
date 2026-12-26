##### ​D24.2.97 ID_AA64SMFR0_EL1, SME Feature ID
Register 0

##### D24.2.97 ID_AA64SMFR0_EL1, SME Feature ID Register 0

The ID_AA64SMFR0_EL1 characteristics are:

Purpose  
Provides information about the implemented features of the AArch64 Scalable Matrix Extension.

The fields in this register do not follow the standard ID scheme. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babcegghg6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babcegghg6">Alternative ID scheme used for ID_AA64SMFR0_EL1 and ID_AA64FPFR0_EL1</a>.

<!-- -->

Configuration  
> #### Note
>
> Prior to the introduction of the features described by this register, this register was unnamed and reserved, <span class="small">RES0</span> from EL1, EL2, and EL3.

<!-- -->

Attributes  
ID_AA64SMFR0_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_id_aa64smfr0_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac6e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac6e" />

</div>

<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_fa64">FA64, bit \[63\]</span>  
Indicates support at each Exception Level for execution of the full AArch64 Advanced SIMD and SVE instruction sets when the PE is in Streaming SVE mode.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **FA64** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | Only those AArch64 instructions defined as being legal can be executed in streaming SVE mode.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `'1'`    | All implemented AArch64 instructions are legal for execution in Streaming SVE mode, when enabled by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-189-SMCR-EL1--SME-Control-Register--EL1-?lang=en#reg_aarch64_smcr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-189-SMCR-EL1--SME-Control-Register--EL1-?lang=en#reg_aarch64_smcr_el1">SMCR_EL1</a>.FA64, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-190-SMCR-EL2--SME-Control-Register--EL2-?lang=en#reg_aarch64_smcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-190-SMCR-EL2--SME-Control-Register--EL2-?lang=en#reg_aarch64_smcr_el2">SMCR_EL2</a>.FA64, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-191-SMCR-EL3--SME-Control-Register--EL3-?lang=en#reg_aarch64_smcr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-191-SMCR-EL3--SME-Control-Register--EL3-?lang=en#reg_aarch64_smcr_el3">SMCR_EL3</a>.FA64. |

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_fa64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_fa64">FEAT_SME_FA64</a> implements the functionality identified by the value 1.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_reserved">Bit \[62\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_id_aa64smfr0_el1_fieldset_0_lut6">LUT6, bit \[61\]</span>  
<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_lut6_lut6">When FEAT_SME2p3 is implemented:</span>  
Indicates support for SME lookup table instructions with 6-bit indices.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **LUT6** | **Meaning**                                                      |
|----------|------------------------------------------------------------------|
| `'0'`    | SME `LUTI6` instructions with 6-bit indices are not implemented. |
| `'1'`    | SME `LUTI6` instructions with 6-bit indices are implemented.     |

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_sme2p3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_sme2p3">FEAT_SME2p3</a> is implemented, the value 0 is not permitted.

Access to this field is RO.

<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_lut6_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_lutv2">LUTv2, bit \[60\]</span>  
Indicates support for the following additional variants of SME2 lookup table `LUTI4` and `MOVT` instructions:

- A `LUTI4` instruction with 8-bit result elements, two consecutively numbered source vectors, and four consecutively numbered destination vectors.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_sme2p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_sme2p1">FEAT_SME2p1</a> is implemented, a `LUTI4` instruction with 8-bit result elements, two consecutively numbered source vectors, and four destination vectors with strided register numbering.
- A `MOVT` instruction that copies a single Z source vector to ZT0.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **LUTv2** | **Meaning**                                                     |
|-----------|-----------------------------------------------------------------|
| `'0'`     | The specified instructions are not implemented by this control. |
| `'1'`     | The specified instructions are implemented.                     |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_sme_lutv2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_sme_lutv2">FEAT_SME_LUTv2</a> implements the functionality identified by the value 1.

Access to this field is RO.

<!-- -->

<span id="fieldset_aarch64_id_aa64smfr0_el1_fieldset_0_smever">SMEver, bits \[59:56\]</span>  
<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_smever_smever">When FEAT_SME is implemented:</span>  
Indicates support for SME instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SMEver** | **Meaning**                                              |
|------------|----------------------------------------------------------|
| `'0000'`   | The mandatory SME instructions are implemented.          |
| `'0001'`   | As `'0000'`, and adds the mandatory SME2 instructions.   |
| `'0010'`   | As `'0001'`, and adds the mandatory SME2.1 instructions. |
| `'0011'`   | As `'0010'`, and adds the mandatory SME2.2 instructions. |
| `'0100'`   | As `'0011'`, and adds the mandatory SME2.3 instructions. |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a> implements the functionality identified by the value `'0001'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_sme2p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_sme2p1">FEAT_SME2p1</a> implements the functionality identified by the value `'0010'`.

From Armv9.4, the value `'0001'` is not permitted.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_sme2p2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_sme2p2">FEAT_SME2p2</a> implements the functionality identified by `'0011'`.

From Armv9.6, the values `'0000'` and `'0010'` are not permitted.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_sme2p3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_sme2p3">FEAT_SME2p3</a> implements the functionality identified by `'0100'`.

From Armv9.7, the value `'0011'` is not permitted.

Access to this field is RO.

<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_smever_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_i16i64">I16I64, bits \[55:52\]</span>  
Indicates support for the following SME instructions that accumulate into 64-bit integer elements in the ZA array:

- The variants of the `ADDHA`, `ADDVA`, `SMOPA`, `SMOPS`, `SUMOPA`, `SUMOPS`, `UMOPA`, `UMOPS`, `USMOPA`, and `USMOPS` instructions that accumulate into 64-bit integer tiles.
- When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a> is implemented, the variants of the `ADD`, `ADDA`, `SDOT`, `SMLALL`, `SMLSLL`, `SUB`, `SUBA`, `SVDOT`, `UDOT`, `UMLALL`, `UMLSLL`, and `UVDOT` instructions that accumulate into 64-bit integer elements in ZA array vectors.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **I16I64** | **Meaning**                                                     |
|------------|-----------------------------------------------------------------|
| `'0000'`   | The specified instructions are not implemented by this control. |
| `'1111'`   | The specified instructions are implemented.                     |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_i16i64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_i16i64">FEAT_SME_I16I64</a> implements the functionality identified by the value `'1111'`.

Access to this field is RO.

<!-- -->

<span id="field_AArch64_ID_AA64SMFR0_EL1_fieldset_0_Reserved">Bits \[51:49\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_f64f64">F64F64, bit \[48\]</span>  
Indicates support for the following SME instructions that accumulate into double-precision floating-point elements in the ZA array:

- The variants of the `FMOPA` and `FMOPS` instructions that accumulate into double-precision tiles.
- When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a> is implemented, the variants of the `FADD`, `FMLA`, `FMLS`, and `FSUB` instructions that accumulate into double-precision elements in ZA array vectors.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **F64F64** | **Meaning**                                                     |
|------------|-----------------------------------------------------------------|
| `'0'`      | The specified instructions are not implemented by this control. |
| `'1'`      | The specified instructions are implemented.                     |

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_f64f64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_f64f64">FEAT_SME_F64F64</a> implements the functionality identified by the value 1.

Access to this field is RO.

<!-- -->

<span id="fieldset_aarch64_id_aa64smfr0_el1_fieldset_0_i16i32">I16I32, bits \[47:44\]</span>  
<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_i16i32_i16i32">When FEAT_SME2 is implemented:</span>  
Indicates support for SME2 `SMOPA` (2-way), `SMOPS` (2-way), `UMOPA` (2-way), and `UMOPS` (2-way) instructions that accumulate 16-bit outer products into 32-bit integer tiles.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **I16I32** | **Meaning**                                                     |
|------------|-----------------------------------------------------------------|
| `'0000'`   | The specified instructions are not implemented by this control. |
| `'0101'`   | The specified instructions are implemented.                     |

All other values are reserved.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a> is implemented, the value `'0000'` is not permitted.

Access to this field is RO.

<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_i16i32_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_b16b16">B16B16, bit \[43\]</span>  
Indicates support for the SME ZA-targeting non-widening BFloat16 `BFADD`, `BFMLA`, `BFMLS`, `BFMOPA`, `BFMOPS`, and `BFSUB` instructions with BFloat16 operands and results.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **B16B16** | **Meaning**                                                     |
|------------|-----------------------------------------------------------------|
| `'0'`      | The specified instructions are not implemented by this control. |
| `'1'`      | The specified instructions are implemented.                     |

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_sme_b16b16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_sme_b16b16">FEAT_SME_B16B16</a> implements the functionality identified by the value 1.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_f16f16">F16F16, bit \[42\]</span>  
Indicates support for the following SME2 half-precision floating-point instructions:

- `FMOPA` and `FMOPS` instructions that accumulate half-precision outer-products into half-precision tiles.
- Multi-vector `FADD`, `FMLA`, `FMLS`, and `FSUB` instructions with half-precision operands and results.
- Multi-vector `FCVT` and `FCVTL` instructions that convert half-precision inputs to single-precision results.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **F16F16** | **Meaning**                                                     |
|------------|-----------------------------------------------------------------|
| `'0'`      | The specified instructions are not implemented by this control. |
| `'1'`      | The specified instructions are implemented.                     |

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_sme_f16f16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_sme_f16f16">FEAT_SME_F16F16</a> implements the functionality identified by the value 1.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_f8f16">F8F16, bit \[41\]</span>  
Indicates support for the following SME2 instructions:

- The ZA-targeting FP8 instructions `FDOT` (2-way), `FMLAL`, `FMOPA` (2-way), and `FVDOT` that accumulate into half-precision floating-point elements.
- ZA-targeting non-widening half-precision `FADD` and `FSUB` instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **F8F16** | **Meaning**                                                     |
|-----------|-----------------------------------------------------------------|
| `'0'`     | The specified instructions are not implemented by this control. |
| `'1'`     | The specified instructions are implemented.                     |

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_sme_f8f16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_sme_f8f16">FEAT_SME_F8F16</a> implements the functionality identified by the value 1.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_f8f32">F8F32, bit \[40\]</span>  
Indicates support for the SME2 ZA-targeting FP8 `FDOT` (4-way), `FMLALL`, `FMOPA` (4-way), `FVDOTB`, and `FVDOTT` instructions that accumulate into single-precision floating-point elements.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **F8F32** | **Meaning**                                                     |
|-----------|-----------------------------------------------------------------|
| `'0'`     | The specified instructions are not implemented by this control. |
| `'1'`     | The specified instructions are implemented.                     |

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_sme_f8f32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_sme_f8f32">FEAT_SME_F8F32</a> implements the functionality identified by the value 1.

Access to this field is RO.

<!-- -->

<span id="fieldset_aarch64_id_aa64smfr0_el1_fieldset_0_i8i32">I8I32, bits \[39:36\]</span>  
<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_i8i32_i8i32">When FEAT_SME is implemented:</span>  
Indicates support for SME `SMOPA`, `SMOPS`, `SUMOPA`, `SUMOPS`, `UMOPA`, `UMOPS`, `USMOPA`, and `USMOPS` instructions that accumulate 8-bit outer products into 32-bit tiles

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **I8I32** | **Meaning**                                                     |
|-----------|-----------------------------------------------------------------|
| `'0000'`  | The specified instructions are not implemented by this control. |
| `'1111'`  | The specified instructions are implemented.                     |

All other values are reserved.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme">FEAT_SME</a> is implemented, the value `'0000'` is not permitted.

Access to this field is RO.

<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_i8i32_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_id_aa64smfr0_el1_fieldset_0_f16f32">F16F32, bit \[35\]</span>  
<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_f16f32_f16f32">When FEAT_SME is implemented:</span>  
Indicates support for SME `FMOPA` and `FMOPS` instructions that accumulate half-precision floating-point outer products into single-precision floating-point tiles.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **F16F32** | **Meaning**                                                     |
|------------|-----------------------------------------------------------------|
| `'0'`      | The specified instructions are not implemented by this control. |
| `'1'`      | The specified instructions are implemented.                     |

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme">FEAT_SME</a> is implemented, the value 0 is not permitted.

Access to this field is RO.

<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_f16f32_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_id_aa64smfr0_el1_fieldset_0_b16f32">B16F32, bit \[34\]</span>  
<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_b16f32_b16f32">When FEAT_SME is implemented:</span>  
Indicates support for SME `BFMOPA` and `BFMOPS` instructions that accumulate BFloat16 outer products into single-precision floating-point tiles.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **B16F32** | **Meaning**                                                     |
|------------|-----------------------------------------------------------------|
| `'0'`      | The specified instructions are not implemented by this control. |
| `'1'`      | The specified instructions are implemented.                     |

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme">FEAT_SME</a> is implemented, the value 0 is not permitted.

Access to this field is RO.

<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_b16f32_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_id_aa64smfr0_el1_fieldset_0_bi32i32">BI32I32, bit \[33\]</span>  
<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_bi32i32_bi32i32">When FEAT_SME2 is implemented:</span>  
Indicates support for SME `BMOPA` and `BMOPS` instructions that accumulate thirty-two 1-bit binary outer products into 32-bit integer tiles.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **BI32I32** | **Meaning**                                                     |
|-------------|-----------------------------------------------------------------|
| `'0'`       | The specified instructions are not implemented by this control. |
| `'1'`       | The specified instructions are implemented.                     |

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a> is implemented, the value 0 is not permitted.

Access to this field is RO.

<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_bi32i32_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_id_aa64smfr0_el1_fieldset_0_f32f32">F32F32, bit \[32\]</span>  
<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_f32f32_f32f32">When FEAT_SME is implemented:</span>  
Indicates support for SME `FMOPA` and `FMOPS` instructions that accumulate single-precision floating-point outer products into single-precision floating-point tiles.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **F32F32** | **Meaning**                                                     |
|------------|-----------------------------------------------------------------|
| `'0'`      | The specified instructions are not implemented by this control. |
| `'1'`      | The specified instructions are implemented.                     |

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme">FEAT_SME</a> is implemented, the value 0 is not permitted.

Access to this field is RO.

<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_f32f32_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bit \[31\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_sf8fma">SF8FMA, bit \[30\]</span>  
Indicates support for the SVE2 FP8 to single-precision and half-precision multiply-accumulate `FMLALB`, `FMLALT`, `FMLALLBB`, `FMLALLBT`, `FMLALLTB`, and `FMLALLTT` instructions when the PE is in Streaming SVE mode.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SF8FMA** | **Meaning**                                                     |
|------------|-----------------------------------------------------------------|
| `'0'`      | This control has no effect on Streaming SVE mode behavior.      |
| `'1'`      | The specified instructions are supported in Streaming SVE mode. |

> #### Note
>
> Other features may support some of the specified instructions in Non-streaming SVE mode.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a> and <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_fp8fma" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_fp8fma">FEAT_FP8FMA</a> are implemented, the value 0 is not permitted.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_ssve_fp8fma" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_ssve_fp8fma">FEAT_SSVE_FP8FMA</a> implements the functionality identified by the value 1.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_sf8dp4">SF8DP4, bit \[29\]</span>  
Indicates support for the SVE2 FP8 to single-precision 4-way dot product `FDOT` (4-way) instructions when the PE is in Streaming SVE mode.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SF8DP4** | **Meaning**                                                     |
|------------|-----------------------------------------------------------------|
| `'0'`      | This control has no effect on Streaming SVE mode behavior.      |
| `'1'`      | The specified instructions are supported in Streaming SVE mode. |

> #### Note
>
> Other features may support some of the specified instructions in Non-streaming SVE mode.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a> and <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_fp8dot4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_fp8dot4">FEAT_FP8DOT4</a> are implemented, the value 0 is not permitted.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_ssve_fp8dot4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_ssve_fp8dot4">FEAT_SSVE_FP8DOT4</a> implements the functionality identified by the value 1.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_sf8dp2">SF8DP2, bit \[28\]</span>  
Indicates support for the SVE2 FP8 to half-precision 2-way dot product `FDOT` (2-way) instructions when the PE is in Streaming SVE mode.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SF8DP2** | **Meaning**                                                     |
|------------|-----------------------------------------------------------------|
| `'0'`      | This control has no effect on Streaming SVE mode behavior.      |
| `'1'`      | The specified instructions are supported in Streaming SVE mode. |

> #### Note
>
> Other features may support some of the specified instructions in Non-streaming SVE mode.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a> and <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_fp8dot2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_fp8dot2">FEAT_FP8DOT2</a> are implemented, the value 0 is not permitted.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_ssve_fp8dot2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_ssve_fp8dot2">FEAT_SSVE_FP8DOT2</a> implements the functionality identified by the value 1.

Access to this field is RO.

<!-- -->

Bits \[27:26\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_sbitperm">SBitPerm, bit \[25\]</span>  
Indicates support for the SVE bit permute instructions identified as implemented by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-98-ID-AA64ZFR0-EL1--SVE-Feature-ID-Register-0?lang=en#reg_aarch64_id_aa64zfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-98-ID-AA64ZFR0-EL1--SVE-Feature-ID-Register-0?lang=en#reg_aarch64_id_aa64zfr0_el1">ID_AA64ZFR0_EL1</a>.BitPerm, when the PE is in Streaming SVE mode.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SBitPerm** | **Meaning**                                                                      |
|--------------|----------------------------------------------------------------------------------|
| `'0'`        | This control has no effect on Streaming SVE mode behavior.                       |
| `'1'`        | The specified instructions are implemented when the PE is in Streaming SVE mode. |

> #### Note
>
> Other features may support some of the specified instructions in Non-streaming SVE mode.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_ssve_bitperm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_ssve_bitperm">FEAT_SSVE_BitPerm</a> implements the functionality identified by the value 1.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_aes">AES, bit \[24\]</span>  
Indicates support for the SVE AES and 128-bit polynomial multiply long instructions identified as implemented by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-98-ID-AA64ZFR0-EL1--SVE-Feature-ID-Register-0?lang=en#reg_aarch64_id_aa64zfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-98-ID-AA64ZFR0-EL1--SVE-Feature-ID-Register-0?lang=en#reg_aarch64_id_aa64zfr0_el1">ID_AA64ZFR0_EL1</a>.AES, when the PE is in Streaming SVE mode.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **AES** | **Meaning**                                                                    |
|---------|--------------------------------------------------------------------------------|
| `'0'`   | This control has no effect on Streaming SVE mode behavior.                     |
| `'1'`   | The specified instructions are supported when the PE is in Streaming SVE mode. |

> #### Note
>
> Other features may support some of the specified instructions in Non-streaming SVE mode.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_ssve_aes" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_ssve_aes">FEAT_SSVE_AES</a> implements the functionality identified by the value 1.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_sfexpa">SFEXPA, bit \[23\]</span>  
Indicates support for the SVE `FEXPA` instruction when the PE is in Streaming SVE mode.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SFEXPA** | **Meaning**                                                                  |
|------------|------------------------------------------------------------------------------|
| `'0'`      | This control has no effect on Streaming SVE mode behavior.                   |
| `'1'`      | The specified instruction is supported when the PE is in Streaming SVE mode. |

> #### Note
>
> Other features may support some of the specified instructions in Non-streaming SVE mode.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_ssve_fexpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_ssve_fexpa">FEAT_SSVE_FEXPA</a> implements the functionality identified by the value 1.

Access to this field is RO.

<!-- -->

Bits \[22:17\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_stmop">STMOP, bit \[16\]</span>  
Indicates support for the following SME Structured sparsity outer product instructions:

- `BFTMOPA` (non-widening), if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_sme_b16b16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_sme_b16b16">FEAT_SME_B16B16</a> is implemented.
- `BFTMOPA` (widening).
- `FTMOPA` (non-widening), if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_sme_f16f16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_sme_f16f16">FEAT_SME_F16F16</a> is implemented.
- `FTMOPA` (non-widening, FP32).
- `FTMOPA` (widening, 2-way, FP16 to FP32).
- `FTMOPA` (widening, 2-way, FP8 to FP16), if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_sme_f8f16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_sme_f8f16">FEAT_SME_F8F16</a> is implemented.
- `FTMOPA` (widening, 4-way) if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_sme_f8f32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_sme_f8f32">FEAT_SME_F8F32</a> is implemented.
- `STMOPA`, `SUTMOPA`, `USTMOPA`, `UTMOPA` (4-way). `STMOPA`, `UTMOPA` (2-way).

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **STMOP** | **Meaning**                                                     |
|-----------|-----------------------------------------------------------------|
| `'0'`     | The specified instructions are not implemented by this control. |
| `'1'`     | The specified instructions are implemented.                     |

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_sme_tmop" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_sme_tmop">FEAT_SME_TMOP</a> implements the functionality identified by the value 1.

Access to this field is RO.

<!-- -->

Bits \[15:1\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_id_aa64smfr0_el1_fieldset_0_smop4">SMOP4, bit \[0\]</span>  
Indicates support for the following SME Quarter-tile outer product instructions:

- `BFMOP4A`, `BFMOP4S` (non-widening, BFloat16), if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_sme_b16b16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_sme_b16b16">FEAT_SME_B16B16</a> is implemented.
- `BFMOP4A`, `BFMOP4S` (widening, 2-way, BFloat16 to FP32).
- `FMOP4A`, `FMOP4S` (non-widening, FP16), if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_sme_f16f16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_sme_f16f16">FEAT_SME_F16F16</a> is implemented.
- `FMOP4A`, `FMOP4S` (non-widening, FP32).
- `FMOP4A`, `FMOP4S` (non-widening, FP64), if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_f64f64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_f64f64">FEAT_SME_F64F64</a> is implemented.
- `FMOP4A`, `FMOP4S` (widening, 2-way, FP16 to FP32).
- `FMOP4A`(widening, 2-way, FP8 to FP16), if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_sme_f8f16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_sme_f8f16">FEAT_SME_F8F16</a> is implemented.
- `FMOP4A`(widening, 4-way, FP8 to FP32) instruction, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_sme_f8f32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_sme_f8f32">FEAT_SME_F8F32</a> is implemented.
- `SMOP4A`, `SMOP4S`, `SUMOP4A`, `SUMOP4S`, `UMOP4A`, `UMOP4S`, `USMOP4A`, `USMOP4S` (4-way, Int8 to Int32).
- `SMOP4A`, `SMOP4S`, `SUMOP4A`, `SUMOP4S`, `UMOP4A`, `UMOP4S`, `USMOP4A`, `USMOP4S` (4-way, Int16 to Int64), if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_i16i64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme_i16i64">FEAT_SME_I16I64</a> is implemented.
- `SMOP4A`, `SMOP4S`, `UMOP4A`, `UMOP4S` (2-way, Int16 to Int32).

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SMOP4** | **Meaning**                                                     |
|-----------|-----------------------------------------------------------------|
| `'0'`     | The specified instructions are not implemented by this control. |
| `'1'`     | The specified instructions are implemented.                     |

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_sme_mop4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_sme_mop4">FEAT_SME_MOP4</a> implements the functionality identified by the value 1.

Access to this field is RO.

###### Accessing ID_AA64SMFR0_EL1

This register is read-only and can be accessed from EL1 and higher.

This register is only accessible from the AArch64 state.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, ID_AA64SMFR0_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0000'` | `'0100'` | `'101'` |

    if HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_IDST) then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && (IsFeatureImplemented(FEAT_FGT) || !IsZero(ID_AA64SMFR0_EL1()) || ImpDefBool("ID_AA64SMFR0_EL1 trapped by HCR_EL2.TID3")) && HCR_EL2().TID3 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadID_AA64SMFR0_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadID_AA64SMFR0_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadID_AA64SMFR0_EL1();
    end;
