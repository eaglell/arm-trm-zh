##### ​D24.2.88 ID_AA64ISAR3_EL1, AArch64
Instruction Set Attribute Register 3

##### D24.2.88 ID_AA64ISAR3_EL1, AArch64 Instruction Set Attribute Register 3

The ID_AA64ISAR3_EL1 characteristics are:

Purpose  
Provides information about the features and instructions implemented in AArch64 state.

For general information about the interpretation of the ID registers, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_AA64ISAR3_EL1 are <span class="small">UNDEFINED</span>.

> #### Note
>
> Prior to the introduction of the features described by this register, this register was unnamed and reserved, <span class="small">RES0</span> from EL1, EL2, and EL3.

<!-- -->

Attributes  
ID_AA64ISAR3_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_id_aa64isar3_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a083?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a083" />

</div>

<span id="field_aarch64_id_aa64isar3_el1_fieldset_0_reserved">Bits \[63:60\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_id_aa64isar3_el1_fieldset_0_hinte">HINTE, bits \[59:56\]</span>  
Indicates support for the A64 extended hint space.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **HINTE** | **Meaning**                                     |
|-----------|-------------------------------------------------|
| `'0000'`  | The A64 extended hint space is not implemented. |
| `'0001'`  | The A64 base `HINTE` is implemented.            |

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_hinte" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_hinte">FEAT_HINTE</a> implements the functionality identified by the value `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_AArch64_ID_AA64ISAR3_EL1_fieldset_0_Reserved">Bits \[55:48\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_id_aa64isar3_el1_fieldset_0_lscp">LSCP, bits \[47:44\]</span>  
Indicates support for Load and Store Consistency Pair instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>LSCP</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0000'</code></p></td>
<td><p>The specified instructions are not implemented.</p></td>
</tr>
<tr class="even">
<td><p><code>'0001'</code></p></td>
<td><p>The following instructions are implemented:</p>
<ul>
<li><p><code>LDAP</code>.</p></li>
<li><p><code>LDAPP</code>.</p></li>
<li><p><code>STLP</code>.</p></li>
</ul></td>
</tr>
</tbody>
</table>

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lscp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lscp">FEAT_LSCP</a> implements the functionality identified by the value `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64isar3_el1_fieldset_0_lscshint">LSCSHINT, bits \[43:40\]</span>  
Indicates support for the following hint instructions:

- `SHUH`.
- `STCPH`.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **LSCSHINT** | **Meaning**                                     |
|--------------|-------------------------------------------------|
| `'0000'`     | The specified instructions are not implemented. |
| `'0001'`     | The specified instructions are implemented.     |

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_cmh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_cmh">FEAT_CMH</a> implements the functionality identified by the value `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64isar3_el1_fieldset_0_mtetc">MTETC, bits \[39:36\]</span>  
Indicates support for the following store instructions:

- DC ZGBVA.
- DC GBVA.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **MTETC** | **Meaning**                                     |
|-----------|-------------------------------------------------|
| `'0000'`  | The specified instructions are not implemented. |
| `'0001'`  | The specified instructions are implemented.     |

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_mtetc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_mtetc">FEAT_MTETC</a> implements the functionality identified by the value `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64isar3_el1_fieldset_0_pac_frac2">PAC_frac2, bits \[35:32\]</span>  
Indicates support for the following pointer authentication controls:

- To independently control pointer authentication at EL0.
- To disable BTI landing pad behavior on pointer authentication instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **PAC_frac2** | **Meaning**                                                       |
|---------------|-------------------------------------------------------------------|
| `'0000'`      | The enhanced pointer authentication controls are not implemented. |
| `'0001'`      | The enhanced pointer authentication controls are implemented.     |

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_pauth_enhctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_pauth_enhctl">FEAT_PAuth_EnhCtl</a> implements the functionality identified by the value `'0001'`.

From Armv9.7, the value `'0000'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64isar3_el1_fieldset_0_fprcvt">FPRCVT, bits \[31:28\]</span>  
Indicates support for the following conversion between floating-point and integer instructions with only scalar SIMD&FP register operands and results, and with different input and output register sizes, when the PE is not in Streaming SVE mode:

- `FCVTAS` (scalar SIMD&FP), `FCVTAU` (scalar SIMD&FP).
- `FCVTMS` (scalar SIMD&FP), `FCVTMU` (scalar SIMD&FP).
- `FCVTNS` (scalar SIMD&FP), `FCVTNU` (scalar SIMD&FP).
- `FCVTPS` (scalar SIMD&FP), `FCVTPU` (scalar SIMD&FP).
- `FCVTZS` (scalar SIMD&FP), `FCVTZU` (scalar SIMD&FP).
- `SCVTF` (scalar SIMD&FP), `UCVTF` (scalar SIMD&FP).

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme">FEAT_SME</a> is implemented, indicates support for the above instructions, as well as the following conversion between floating-point and integer instructions with only scalar SIMD&FP register operands and results, and with the same input and output register sizes, when the PE is in Streaming SVE mode:

- `FCVTAS` (vector), `FCVTAU` (vector).
- `FCVTMS` (vector), `FCVTMU` (vector).
- `FCVTNS` (vector), `FCVTNU` (vector).
- `FCVTPS` (vector), `FCVTPU` (vector).
- `FCVTZS` (vector), `FCVTZU` (vector).
- `SCVTF` (vector), `UCVTF` (vector).

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **FPRCVT** | **Meaning**                                     |
|------------|-------------------------------------------------|
| `'0000'`   | The specified instructions are not implemented. |
| `'0001'`   | The specified instructions are implemented.     |

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_fprcvt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_fprcvt">FEAT_FPRCVT</a> implements the functionality identified by the value `'0001'`.

From Armv9.6, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_fp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_fp">FEAT_FP</a> is implemented, the value `'0000'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64isar3_el1_fieldset_0_lsui">LSUI, bits \[27:24\]</span>  
Support for the following load and store unprivileged instructions:

- `LDTXR`, `STTXR`.
- `LDATXR`, `STLTXR`.
- `CAST`, `CASAT`, `CASALT`, `CASLT`.
- `CASPT`, `CASPAT`, `CASPALT`, `CASPLT`.
- `LDTP`, `STTP`.
- `LDTP (SIMD&FP)`, `STTP (SIMD&FP)`.
- `LDTNP`, `STTNP`.
- `LDTNP (SIMD&FP)`, `STTNP (SIMD&FP)`.
- `SWPT`, `SWPTA`, `SWPTL`, `SWPTAL`.
- `LDTADD`, `LDTADDA`, `LDTADDAL`, `LDTADDL`.
- `LDTSET`, `LDTSETA`, `LDTSETAL`, `LDTSETL`.
- `LDTCLR`, `LDTCLRA`, `LDTCLRAL`, `LDTCLRL`.
- `STTADD`, `STTADDL`.
- `STTSET`, `STTSETL`.
- `STTCLR`, `STTCLRL`.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **LSUI** | **Meaning**                                     |
|----------|-------------------------------------------------|
| `'0000'` | The specified instructions are not implemented. |
| `'0001'` | The specified instructions are implemented.     |

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_lsui" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_lsui">FEAT_LSUI</a> implements the functionality identified by the value `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64isar3_el1_fieldset_0_occmo">OCCMO, bits \[23:20\]</span>  
Indicates support for the following cache maintenance operation to the Outer cache level instructions:

- `DC CIVAOC`.
- `DC CVAOC`.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte">FEAT_MTE</a> is implemented:

- `DC CIGDVAOC`.
- `DC CGDVAOC`.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **OCCMO** | **Meaning**                                     |
|-----------|-------------------------------------------------|
| `'0000'`  | The specified instructions are not implemented. |
| `'0001'`  | The specified instructions are implemented.     |

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_occmo" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_occmo">FEAT_OCCMO</a> implements the functionality identified by the value `'0001'`.

From Armv9.6, the value `'0000'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64isar3_el1_fieldset_0_lsfe">LSFE, bits \[19:16\]</span>  
Indicates support for the following A64 Base atomic floating-point in-memory instructions:

- Floating-point atomic add in memory: `LDFADD`, `LDFADDA`, `LDFADDAL`, and `LDFADDL`.
- BFloat16 atomic add in memory: `LDBFADD`, `LDBFADDA`, `LDBFADDAL`, and `LDBFADDL`.
- Floating-point atomic maximum in memory: `LDFMAX`, `LDFMAXA`, `LDFMAXAL`, and `LDFMAXL`.
- BFloat16 atomic maximum in memory: `LDBFMAX`, `LDBFMAXA`, `LDBFMAXAL`, and `LDBFMAXL`.
- Floating-point atomic maximum number in memory: `LDFMAXNM`, `LDFMAXNMA`, `LDFMAXNMAL`, and `LDFMAXNML`.
- BFloat16 atomic maximum number in memory: `LDBFMAXNM`, `LDBFMAXNMA`, `LDBFMAXNMAL`, and `LDBFMAXNML`.
- Floating-point atomic minimum in memory: `LDFMIN`, `LDFMINA`, `LDFMINAL`, and `LDFMINL`.
- BFloat16 atomic minimum in memory: `LDBFMIN`, `LDBFMINA`, `LDBFMINAL`, and `LDBFMINL`.
- Floating-point atomic minimum number in memory: `LDFMINNM`, `LDFMINNMA`, `LDFMINNMAL`, and `LDFMINNML`.
- BFloat16 atomic minimum number in memory: `LDBFMINNM`, `LDBFMINNMA`, `LDBFMINNMAL`, and `LDBFMINNML`.
- Floating-point atomic add in memory, without return: `STFADD` and `STFADDL`.
- BFloat16 atomic add in memory, without return: `STBFADD` and `STBFADDL`.
- Floating-point atomic maximum in memory, without return: `STFMAX` and `STFMAXL`.
- BFloat16 atomic maximum in memory, without return: `STBFMAX` and `STBFMAXL`.
- Floating-point atomic maximum number in memory, without return: `STFMAXNM` and `STFMAXNML`.
- BFloat16 atomic maximum number in memory, without return: `STBFMAXNM` and `STBFMAXNML`.
- Floating-point atomic minimum in memory, without return: `STFMIN` and `STFMINL`.
- BFloat16 atomic minimum in memory, without return: `STBFMIN` and `STBFMINL`.
- Floating-point atomic minimum number in memory, without return: `STFMINNM` and `STFMINNML`.
- BFloat16 atomic minimum number in memory, without return: `STBFMINNM` and `STBFMINNML`.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **LSFE** | **Meaning**                                                                 |
|----------|-----------------------------------------------------------------------------|
| `'0000'` | Atomic floating-point in-memory instructions are not implemented.           |
| `'0001'` | The specified Atomic floating-point in-memory instructions are implemented. |

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_lsfe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_lsfe">FEAT_LSFE</a> implements the functionality identified by the value `'0001'`

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64isar3_el1_fieldset_0_pacm">PACM, bits \[15:12\]</span>  
Indicates the implementation of PSTATE.PACM.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **PACM** | **Meaning**                            |
|----------|----------------------------------------|
| `'0000'` | PSTATE.PACM is not implemented.        |
| `'0001'` | Trivial implementation of PSTATE.PACM. |
| `'0010'` | Full implementation of PSTATE.PACM.    |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pauth_lr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pauth_lr">FEAT_PAuth_LR</a> implements the functionality identified by the values `'0001'` and `'0010'`.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pauth_lr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pauth_lr">FEAT_PAuth_LR</a> is implemented, the value `'0000'` is not permitted.

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-86-ID-AA64ISAR1-EL1--AArch64-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_aa64isar1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-86-ID-AA64ISAR1-EL1--AArch64-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_aa64isar1_el1">ID_AA64ISAR1_EL1</a>.API is `'0000'`, the value `'0001'` is not permitted.

If one of <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_pacqarma3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_pacqarma3">FEAT_PACQARMA3</a> or <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_pacqarma5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_pacqarma5">FEAT_PACQARMA5</a> are implemented, the value `'0001'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64isar3_el1_fieldset_0_tlbiw">TLBIW, bits \[11:8\]</span>  
Support for `TLBI VMALL` for Dirty state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TLBIW** | **Meaning**                                    |
|-----------|------------------------------------------------|
| `'0000'`  | `TLBI VMALL` for Dirty state is not supported. |
| `'0001'`  | `TLBI VMALL` for Dirty state is supported.     |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_tlbiw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_tlbiw">FEAT_TLBIW</a> implements the functionality identified by the value `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64isar3_el1_fieldset_0_faminmax">FAMINMAX, bits \[7:4\]</span>  
Indicates support for the following Advanced SIMD, SVE2, and SME2 instructions that calculate maximum and minimum absolute value:

- When Advanced SIMD is implemented, the Advanced SIMD instructions `FAMAX` and `FAMIN`.
- When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_sve2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_sve2">FEAT_SVE2</a> or <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a> is implemented, the SVE2 instructions `FAMAX` and `FAMIN`.
- When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a> is implemented, the SME2 instructions `FAMAX` (multiple and single vectors), `FAMIN` (multiple and single vectors), `FAMAX` (multiple vectors), and `FAMIN` (multiple vectors).

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **FAMINMAX** | **Meaning**                                     |
|--------------|-------------------------------------------------|
| `'0000'`     | The specified instructions are not implemented. |
| `'0001'`     | The specified instructions are implemented.     |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_faminmax" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_faminmax">FEAT_FAMINMAX</a> implements the functionality identified by the value `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64isar3_el1_fieldset_0_cpa">CPA, bits \[3:0\]</span>  
Indicates support for Checked Pointer Arithmetic instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **CPA**  | **Meaning**                                                                                             |
|----------|---------------------------------------------------------------------------------------------------------|
| `'0000'` | Checked Pointer Arithmetic instructions are not implemented.                                            |
| `'0001'` | Checked Pointer Arithmetic instructions are implemented.                                                |
| `'0010'` | Checked Pointer Arithmetic instructions are implemented, and Checked Pointer Arithmetic can be enabled. |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_cpa" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_cpa">FEAT_CPA</a> implements the functionality identified by the value `'0001'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_cpa2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_cpa2">FEAT_CPA2</a> implements the functionality identified by the value `'0010'`.

From Armv9.5, the value `'0000'` is not permitted.

Access to this field is RO.

###### Accessing ID_AA64ISAR3_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, ID_AA64ISAR3_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0000'` | `'0110'` | `'011'` |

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
        if EL2Enabled() && (IsFeatureImplemented(FEAT_FGT) || !IsZero(ID_AA64ISAR3_EL1()) || ImpDefBool("ID_AA64ISAR3_EL1 trapped by HCR_EL2.TID3")) && HCR_EL2().TID3 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadID_AA64ISAR3_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadID_AA64ISAR3_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadID_AA64ISAR3_EL1();
    end;
