##### ​D24.2.98 ID_AA64ZFR0_EL1, SVE Feature ID
Register 0

##### D24.2.98 ID_AA64ZFR0_EL1, SVE Feature ID Register 0

The ID_AA64ZFR0_EL1 characteristics are:

Purpose  
Provides additional information about the implemented features of the AArch64 Scalable Vector Extension instruction set, when FEAT_SVE or FEAT_SME is implemented.

For general information about the interpretation of the ID registers, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi">Principles of the ID scheme for fields in ID registers</a>.

<!-- -->

Configuration  
> #### Note
>
> Prior to the introduction of the features described by this register, this register was unnamed and reserved, <span class="small">RES0</span> from EL1, EL2, and EL3.
>
> If FEAT_SME is implemented and FEAT_SVE is not implemented, then SVE instructions can only be executed when the PE is in Streaming SVE mode and the instructions are legal for execution in Streaming SVE mode.

<!-- -->

Attributes  
ID_AA64ZFR0_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_id_aa64zfr0_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89dec?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89dec" />

</div>

<span id="field_aarch64_id_aa64zfr0_el1_fieldset_0_reserved">Bits \[63:60\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_id_aa64zfr0_el1_fieldset_0_f64mm">F64MM, bits \[59:56\]</span>  
Indicates support for the SVE double-precision floating-point matrix multiply-accumulate instruction `FMMLA`, the `LD1RO*` instructions, the 128-bit element variants of the SVE `TRN1`, `TRN2`, `UZP1`, `UZP2`, `ZIP1`, and `ZIP2` instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **F64MM** | **Meaning**                                                          |
|-----------|----------------------------------------------------------------------|
| `'0000'`  | This field does not indicate support for the specified instructions. |
| `'0001'`  | The specified instructions are implemented.                          |

All other values are reserved.

FEAT_F64MM implements the functionality identified by `'0001'`.

The instructions described by nonzero values of this field might not be legal when the PE is in Streaming SVE mode.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64zfr0_el1_fieldset_0_f32mm">F32MM, bits \[55:52\]</span>  
Indicates support for the SVE single-precision floating-point matrix multiply-accumulate instruction `FMMLA`.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **F32MM** | **Meaning**                                                         |
|-----------|---------------------------------------------------------------------|
| `'0000'`  | This field does not indicate support for the specified instruction. |
| `'0001'`  | The specified instruction is implemented.                           |

All other values are reserved.

FEAT_F32MM implements the functionality identified by `'0001'`.

The instructions described by nonzero values of this field might not be legal when the PE is in Streaming SVE mode.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64zfr0_el1_fieldset_0_f16mm">F16MM, bits \[51:48\]</span>  
Indicates support for the SVE half-precision floating-point matrix multiply-accumulate to single-precision instruction `FMMLA` (widening, FP16 to FP32).

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **F16MM** | **Meaning**                                                         |
|-----------|---------------------------------------------------------------------|
| `'0000'`  | This field does not indicate support for the specified instruction. |
| `'0001'`  | The specified instruction is implemented.                           |

FEAT_SVE_F16F32MM implements the functionality identified by `'0001'`.

The instructions described by nonzero values of this field might not be legal when the PE is in Streaming SVE mode.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64zfr0_el1_fieldset_0_i8mm">I8MM, bits \[47:44\]</span>  
Indicates support for the following SVE 8-bit integer sum-of-products and accumulate to 32-bit integer instructions `SMMLA`, `SUDOT`, `UMMLA`, `USMMLA`, and `USDOT`.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **I8MM** | **Meaning**                                                          |
|----------|----------------------------------------------------------------------|
| `'0000'` | This field does not indicate support for the specified instructions. |
| `'0001'` | The specified instructions are implemented.                          |

All other values are reserved.

FEAT_I8MM implements the functionality identified by `'0001'`.

When Advanced SIMD and SVE are both implemented, this field must return the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-86-ID-AA64ISAR1-EL1--AArch64-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_aa64isar1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-86-ID-AA64ISAR1-EL1--AArch64-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_aa64isar1_el1">ID_AA64ISAR1_EL1</a>.I8MM.

From Armv8.6, if SVE is implemented, the value `'0000'` is not permitted.

SVE `SMMLA`, `UMMLA`, and `USMMLA` instructions might not be legal when the PE is in Streaming SVE mode.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64zfr0_el1_fieldset_0_sm4">SM4, bits \[43:40\]</span>  
Indicates support for SVE SM4 instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SM4**  | **Meaning**                                                          |
|----------|----------------------------------------------------------------------|
| `'0000'` | This field does not indicate support for the specified instructions. |
| `'0001'` | SVE `SM4E` and `SM4EKEY` instructions are implemented.               |

All other values are reserved.

FEAT_SVE_SM4 implements the functionality identified by `'0001'`.

The instructions described by nonzero values of this field might not be legal when the PE is in Streaming SVE mode.

Access to this field is RO.

<!-- -->

<span id="field_AArch64_ID_AA64ZFR0_EL1_fieldset_0_Reserved">Bits \[39:36\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_id_aa64zfr0_el1_fieldset_0_sha3">SHA3, bits \[35:32\]</span>  
Indicates support for the SVE SHA3 instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SHA3** | **Meaning**                                                          |
|----------|----------------------------------------------------------------------|
| `'0000'` | This field does not indicate support for the specified instructions. |
| `'0001'` | SVE `RAX1` instruction is implemented.                               |

All other values are reserved.

FEAT_SVE_SHA3 implements the functionality identified by `'0001'`.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_sme2p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_sme2p1">FEAT_SME2p1</a> is not implemented, then the instructions described by nonzero values of this field might not be legal when the PE is in Streaming SVE mode.

Access to this field is RO.

<!-- -->

Bits \[31:28\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_id_aa64zfr0_el1_fieldset_0_b16b16">B16B16, bits \[27:24\]</span>  
Indicates support for SVE non-widening BFloat16 instructions and SME multi-vector Z-targeting non-widening BFloat16 instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>B16B16</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0000'</code></p></td>
<td><p>This field does not indicate support for the specified instructions.</p></td>
</tr>
<tr class="even">
<td><p><code>'0001'</code></p></td>
<td><p>The following non-widening BFloat16 instructions are implemented:</p>
<ul>
<li>SVE instructions: <code>BFADD</code>, <code>BFCLAMP</code>, <code>BFMAX</code>, <code>BFMAXNM</code>, <code>BFMIN</code>, <code>BFMINNM</code>, <code>BFMLA</code>, <code>BFMLS</code>, <code>BFMUL</code>, and <code>BFSUB</code>.</li>
<li>If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a> is implemented, SME multi-vector Z-targeting instructions: <code>BFCLAMP</code>, <code>BFMAX</code>, <code>BFMAXNM</code>, <code>BFMIN</code>, and <code>BFMINNM</code>.</li>
</ul></td>
</tr>
<tr class="odd">
<td><p><code>'0010'</code></p></td>
<td><p>As <code>'0001'</code>, and adds the following non-widening BFloat16 instructions:</p>
<ul>
<li><p>SVE instruction <code>BFSCALE</code>.</p></li>
<li><p>If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a> is implemented, SME multi-vector Z-targeting instructions <code>BFMUL</code> and <code>BFSCALE</code>.</p></li>
</ul></td>
</tr>
<tr class="even">
<td><p><code>'0011'</code></p></td>
<td><p>As <code>'0010'</code>, and adds the SVE BFloat16 matrix multiply-accumulate instruction <code>BFMMLA</code>.</p></td>
</tr>
</tbody>
</table>

FEAT_SVE_B16B16 implements the functionality identified by `'0001'`.

FEAT_SVE_BFSCALE implements the functionality identified by `'0010'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_sve_b16mm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_sve_b16mm">FEAT_SVE_B16MM</a> implements the functionality identified by value `'0011'`.

SVE `BFMMLA` instructions might not be legal when the PE is in Streaming SVE mode.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64zfr0_el1_fieldset_0_bf16">BF16, bits \[23:20\]</span>  
Indicates support for SVE BFloat16 instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **BF16** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'` | SVE BFloat16 instructions are not implemented.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `'0001'` | SVE `BFCVT`, `BFCVTNT`, `BFDOT`, `BFMLALB`, `BFMLALT`, and `BFMMLA` instructions are implemented.                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `'0010'` | As `'0001'`, but the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>.EBF field is also supported. |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_bf16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_bf16">FEAT_BF16</a> implements the functionality identified by `'0001'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_ebf16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-8-The-Armv8-7-architecture-extension?lang=en#feat_feat_ebf16">FEAT_EBF16</a> implements the functionality identified by `'0010'`.

This field must return the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-86-ID-AA64ISAR1-EL1--AArch64-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_aa64isar1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-86-ID-AA64ISAR1-EL1--AArch64-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_aa64isar1_el1">ID_AA64ISAR1_EL1</a>.BF16.

SVE `BFMMLA` instructions might not be legal when the PE is in Streaming SVE mode.

From Armv8.6 and Armv9.1, the value `'0000'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64zfr0_el1_fieldset_0_bitperm">BitPerm, bits \[19:16\]</span>  
Indicates support for the SVE bit permute instructions `BDEP`, `BEXT`, and `BGRP`.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **BitPerm** | **Meaning**                                                          |
|-------------|----------------------------------------------------------------------|
| `'0000'`    | This field does not indicate support for the specified instructions. |
| `'0001'`    | The specified instructions are implemented.                          |

All other values are reserved.

FEAT_SVE_BitPerm implements the functionality identified by `'0001'` when the PE is not in Streaming SVE mode.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_ssve_bitperm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_ssve_bitperm">FEAT_SSVE_BitPerm</a> which is identified in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-97-ID-AA64SMFR0-EL1--SME-Feature-ID-Register-0?lang=en#reg_aarch64_id_aa64smfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-97-ID-AA64SMFR0-EL1--SME-Feature-ID-Register-0?lang=en#reg_aarch64_id_aa64smfr0_el1">ID_AA64SMFR0_EL1</a>.SBitPerm, indicates whether the FEAT_SVE_BitPerm functionality is implemented when the PE is in Streaming SVE mode.

Access to this field is RO.

<!-- -->

<span id="fieldset_aarch64_id_aa64zfr0_el1_fieldset_0_eltperm">EltPerm, bits \[15:12\]</span>  
<span id="field_aarch64_id_aa64zfr0_el1_fieldset_0_eltperm_eltperm">When FEAT_SVE2p2 is implemented or FEAT_SME2p2 is implemented:</span>  
Indicates support for the SVE element permute instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>EltPerm</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0000'</code></p></td>
<td><p>This field does not indicate support for the specified instructions.</p></td>
</tr>
<tr class="even">
<td><p><code>'0001'</code></p></td>
<td><p>If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_sve2p2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_sve2p2">FEAT_SVE2p2</a> is implemented, the following SVE instructions are implemented when the PE is not in Streaming SVE mode:</p>
<ul>
<li><p>8-bit and 16-bit element <code>COMPACT</code>.</p></li>
<li><p>8-bit, 16-bit, 32-bit, and 64-bit element <code>EXPAND</code>.</p></li>
</ul>
<p>If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_sme2p2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_sme2p2">FEAT_SME2p2</a> is implemented, all variants of the SVE <code>COMPACT</code> and <code>EXPAND</code> instructions are implemented when the PE is in Streaming SVE mode.</p></td>
</tr>
</tbody>
</table>

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_sve2p2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_sve2p2">FEAT_SVE2p2</a> or <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_sme2p2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_sme2p2">FEAT_SME2p2</a> is implemented, the value `'0000'` is not permitted.

Access to this field is RO.

<span id="field_aarch64_id_aa64zfr0_el1_fieldset_0_eltperm_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

Bits \[11:8\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_id_aa64zfr0_el1_fieldset_0_aes">AES, bits \[7:4\]</span>  
Indicates support for SVE Advanced Encryption Standard instructions and 128-bit polynomial multiply long instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>AES</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0000'</code></p></td>
<td><p>This field does not indicate support for the specified instructions.</p></td>
</tr>
<tr class="even">
<td><p><code>'0001'</code></p></td>
<td><p>The following instructions are implemented:</p>
<ul>
<li><p>SVE single-vector <code>AESD</code>, <code>AESE</code>, <code>AESIMC</code>, and <code>AESMC</code> instructions.</p></li>
<li><p>The 128-bit destination element variant of the SVE single-vector <code>PMULLB</code> and <code>PMULLT</code> instructions.</p></li>
</ul></td>
</tr>
<tr class="odd">
<td><p><code>'0010'</code></p></td>
<td><p>As <code>'0001'</code>.</p></td>
</tr>
<tr class="even">
<td><p><code>'0011'</code></p></td>
<td><p>As <code>'0010'</code>, and adds the following SVE instructions:</p>
<ul>
<li>Multi-vector <code>AESD</code>, <code>AESDIMC</code>, <code>AESE</code> and <code>AESEMC</code> instructions.</li>
<li>Multi-vector 128-bit destination element <code>PMULL</code> and <code>PMLAL</code> instructions.</li>
</ul></td>
</tr>
</tbody>
</table>

All other values are reserved.

FEAT_SVE_AES implements the functionality identified by the value `'0001'`.

FEAT_SVE_PMULL128 implements the functionality identified by the value `'0010'`.

FEAT_SVE_AES2 implements the functionality identified by `'0011'`.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_ssve_aes" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_ssve_aes">FEAT_SSVE_AES</a> is not implemented, then the instructions described by nonzero values of this field might not be legal when the PE is in Streaming SVE mode.

Access to this field is RO.

<!-- -->

<span id="fieldset_aarch64_id_aa64zfr0_el1_fieldset_0_svever">SVEver, bits \[3:0\]</span>  
<span id="field_aarch64_id_aa64zfr0_el1_fieldset_0_svever_svever">When FEAT_SVE is implemented or FEAT_SME is implemented:</span>  
Indicates support for SVE instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SVEver** | **Meaning**                                              |
|------------|----------------------------------------------------------|
| `'0000'`   | The SVE instructions are implemented.                    |
| `'0001'`   | As `'0000'`, and adds the mandatory SVE2 instructions.   |
| `'0010'`   | As `'0001'`, and adds the mandatory SVE2.1 instructions. |
| `'0011'`   | As `'0010'`, and adds the mandatory SVE2.2 instructions. |
| `'0100'`   | As `'0011'`, and adds the mandatory SVE2.3 instructions. |

All other values are reserved.

FEAT_SVE2 implements the functionality identified by `'0001'` when the PE is not in Streaming SVE mode.

FEAT_SME implements the functionality identified by `'0001'` when the PE is in Streaming SVE mode.

FEAT_SME2p1 implements the functionality identified by `'0010'` when the PE is in Streaming SVE mode.

FEAT_SVE2p1 implements the functionality identified by `'0010'` when the PE is not in Streaming SVE mode.

FEAT_SVE2p2 implements the functionality identified by `'0011'` when the PE is not in Streaming SVE mode.

FEAT_SME2p2 implements the functionality identified by `'0011'` when the PE is in Streaming SVE mode.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_sve2p3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_sve2p3">FEAT_SVE2p3</a> implements the functionality identified by `'0100'` when the PE is not in Streaming SVE mode.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_sme2p3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_sme2p3">FEAT_SME2p3</a> implements the functionality identified by `'0100'` when the PE is in Streaming SVE mode.

From Armv9, the value `'0000'` is not permitted.

From Armv9.4, the value `'0001'` is not permitted.

From Armv9.6, the value `'0010'` is not permitted.

From Armv9.7, the value `'0011'` is not permitted.

Access to this field is RO.

<span id="field_aarch64_id_aa64zfr0_el1_fieldset_0_svever_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing ID_AA64ZFR0_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, ID_AA64ZFR0_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0000'` | `'0100'` | `'100'` |

    if HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_IDST) then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && (IsFeatureImplemented(FEAT_FGT) || !IsZero(ID_AA64ZFR0_EL1()) || ImpDefBool("ID_AA64ZFR0_EL1 trapped by HCR_EL2.TID3")) && HCR_EL2().TID3 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadID_AA64ZFR0_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadID_AA64ZFR0_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadID_AA64ZFR0_EL1();
    end;
