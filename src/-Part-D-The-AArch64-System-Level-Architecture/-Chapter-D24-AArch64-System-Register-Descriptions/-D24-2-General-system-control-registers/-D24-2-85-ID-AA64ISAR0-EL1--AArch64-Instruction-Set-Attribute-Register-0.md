##### ​D24.2.85 ID_AA64ISAR0_EL1, AArch64
Instruction Set Attribute Register 0

##### D24.2.85 ID_AA64ISAR0_EL1, AArch64 Instruction Set Attribute Register 0

The ID_AA64ISAR0_EL1 characteristics are:

Purpose  
Provides information about the instructions implemented in AArch64 state.

For general information about the interpretation of the ID registers, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_AA64ISAR0_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
ID_AA64ISAR0_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_id_aa64isar0_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b316?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b316" />

</div>

<span id="field_aarch64_id_aa64isar0_el1_fieldset_0_rndr">RNDR, bits \[63:60\]</span>  
Indicates support for Random Number instructions in AArch64 state.

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_rng_trap" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_rng_trap">FEAT_RNG_TRAP</a> is implemented, the value returned by a direct read of ID_AA64ISAR0_EL1.RNDR is further controlled by the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.TRNDR.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **RNDR** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'` | No Random Number instructions are implemented.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `'0001'` | <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-165-RNDR--Random-Number?lang=en#reg_aarch64_rndr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-165-RNDR--Random-Number?lang=en#reg_aarch64_rndr">RNDR</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-166-RNDRRS--Random-Number-Full-Entropy?lang=en#reg_aarch64_rndrrs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-166-RNDRRS--Random-Number-Full-Entropy?lang=en#reg_aarch64_rndrrs">RNDRRS</a> registers are implemented. |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_rng" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_rng">FEAT_RNG</a> implements the functionality identified by the value `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64isar0_el1_fieldset_0_tlb">TLB, bits \[59:56\]</span>  
Indicates support for Outer Shareable and TLB range maintenance instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TLB**  | **Meaning**                                                                 |
|----------|-----------------------------------------------------------------------------|
| `'0000'` | Outer Shareable and TLB range maintenance instructions are not implemented. |
| `'0001'` | Outer Shareable TLB maintenance instructions are implemented.               |
| `'0010'` | Outer Shareable and TLB range maintenance instructions are implemented.     |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_tlbios" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_tlbios">FEAT_TLBIOS</a> implements the functionality identified by the values `'0001'` and `'0010'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_tlbirange" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_tlbirange">FEAT_TLBIRANGE</a> implements the functionality identified by the value `'0010'`.

From Armv8.4, the values `'0000'` and `'0001'` are not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64isar0_el1_fieldset_0_ts">TS, bits \[55:52\]</span>  
Indicates support for flag manipulation instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **TS**   | **Meaning**                                                                              |
|----------|------------------------------------------------------------------------------------------|
| `'0000'` | No flag manipulation instructions are implemented.                                       |
| `'0001'` | `CFINV`, `RMIF`, `SETF16`, and `SETF8` instructions are implemented.                     |
| `'0010'` | `CFINV`, `RMIF`, `SETF16`, `SETF8`, `AXFLAG`, and `XAFLAG` instructions are implemented. |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_flagm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_flagm">FEAT_FlagM</a> implements the functionality identified by the value `'0001'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_flagm2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_flagm2">FEAT_FlagM2</a> implements the functionality identified by the value `'0010'`.

In Armv8.4, the value `'0000'` is not permitted.

From Armv8.5, the value `'0001'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64isar0_el1_fieldset_0_fhm">FHM, bits \[51:48\]</span>  
Indicates support for the Advanced SIMD half-precision to single-precision multiply instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **FHM**  | **Meaning**                                                                                              |
|----------|----------------------------------------------------------------------------------------------------------|
| `'0000'` | The Advanced SIMD half-precision to single-precision multiply instructions are not implemented.          |
| `'0001'` | `FMLAL` and `FMLSL` instructions are implemented.                                                        |
| `'0010'` | As `'0001'`, and adds half-precision to single-precision dot product `FDOT` instructions.                |
| `'0011'` | As `'0010'`, and adds half-precision to single-precision matrix multiply-accumulate `FMMLA` instruction. |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_fhm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_fhm">FEAT_FHM</a> implements the functionality identified by the value `'0001'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_f16f32dot" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_f16f32dot">FEAT_F16F32DOT</a> implements the functionality identified by the value `'0010'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_f16f32mm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-8-The-Armv9-7-architecture-extension?lang=en#feat_feat_f16f32mm">FEAT_F16F32MM</a> implements the functionality identified by the value `'0011'`.

From Armv8.4, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_fp16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_fp16">FEAT_FP16</a> is implemented, the value `'0000'` is not permitted.

From Armv9.7, the value `'0001'` is not permitted.

From Armv9.7, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_sve_f16f32mm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_sve_f16f32mm">FEAT_SVE_F16F32MM</a> is implemented, the value `'0010'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64isar0_el1_fieldset_0_dp">DP, bits \[47:44\]</span>  
Indicates support for Dot Product instructions in AArch64 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **DP**   | **Meaning**                                 |
|----------|---------------------------------------------|
| `'0000'` | No Dot Product instructions implemented.    |
| `'0001'` | `UDOT` and `SDOT` instructions implemented. |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_dotprod" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_dotprod">FEAT_DotProd</a> implements the functionality identified by the value `'0001'`.

From Armv8.4, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_advsimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_advsimd">FEAT_AdvSIMD</a> is implemented, the value `'0000'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64isar0_el1_fieldset_0_sm4">SM4, bits \[43:40\]</span>  
Indicates support for SM4 instructions in AArch64 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SM4**  | **Meaning**                                    |
|----------|------------------------------------------------|
| `'0000'` | No SM4 instructions implemented.               |
| `'0001'` | `SM4E` and `SM4EKEY` instructions implemented. |

All other values are reserved.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sm4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sm4">FEAT_SM4</a> is not implemented, the value `'0001'` is reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sm4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sm4">FEAT_SM4</a> implements the functionality identified by the value `'0001'`.

This field must have the same value as ID_AA64ISAR0_EL1.SM3.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64isar0_el1_fieldset_0_sm3">SM3, bits \[39:36\]</span>  
Indicates support for the following SM3 instructions `SM3SS1`, `SM3TT1A`, `SM3TT1B`, `SM3TT2A`, `SM3TT2B`, `SM3PARTW1`, and `SM3PARTW2` in AArch64 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SM3**  | **Meaning**                                     |
|----------|-------------------------------------------------|
| `'0000'` | The specified instructions are not implemented. |
| `'0001'` | The specified instructions are implemented.     |

All other values are reserved.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sm3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sm3">FEAT_SM3</a> is not implemented, the value `'0001'` is reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sm3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sm3">FEAT_SM3</a> implements the functionality identified by the value `'0001'`.

This field must have the same value as ID_AA64ISAR0_EL1.SM4.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64isar0_el1_fieldset_0_sha3">SHA3, bits \[35:32\]</span>  
Indicates support for the following SHA3 instructions `EOR3`, `RAX1`, `XAR`, and `BCAX` in AArch64 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SHA3** | **Meaning**                                     |
|----------|-------------------------------------------------|
| `'0000'` | The specified instructions are not implemented. |
| `'0001'` | The specified instructions are implemented.     |

All other values are reserved.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sha3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sha3">FEAT_SHA3</a> is not implemented, the value `'0001'` is reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sha3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sha3">FEAT_SHA3</a> implements the functionality identified by the value `'0001'`.

If the value of ID_AA64ISAR0_EL1.SHA1 is `'0000'`, this field must have the value `'0000'`.

If the value of this field is `'0001'`, ID_AA64ISAR0_EL1.SHA2 must have the value `'0010'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64isar0_el1_fieldset_0_rdm">RDM, bits \[31:28\]</span>  
Indicates support for `SQRDMLAH` and `SQRDMLSH` instructions in AArch64 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **RDM**  | **Meaning**                                         |
|----------|-----------------------------------------------------|
| `'0000'` | No `RDMA` instructions implemented.                 |
| `'0001'` | `SQRDMLAH` and `SQRDMLSH` instructions implemented. |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_rdm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_rdm">FEAT_RDM</a> implements the functionality identified by the value `'0001'`.

From Armv8.1, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_advsimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_advsimd">FEAT_AdvSIMD</a> is implemented, the value `'0000'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64isar0_el1_fieldset_0_reserved">Bits \[27:24\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_id_aa64isar0_el1_fieldset_0_atomic">Atomic, bits \[23:20\]</span>  
Indicates support for Atomic instructions in AArch64 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **Atomic** | **Meaning**                                                                                                                    |
|------------|--------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`   | No Atomic instructions implemented.                                                                                            |
| `'0010'`   | `LDADD`, `LDCLR`, `LDEOR`, `LDSET`, `LDSMAX`, `LDSMIN`, `LDUMAX`, `LDUMIN`, `CAS`, `CASP`, and `SWP` instructions implemented. |
| `'0011'`   | As for `'0010'`, plus 128-bit instructions `LDCLRP`, `LDSETP`, and `SWPP`.                                                     |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_lse" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_lse">FEAT_LSE</a> implements the functionality identified by the value `'0010'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lse128" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lse128">FEAT_LSE128</a> implements the functionality identified by the value `'0011'`.

From Armv8.1, the value `'0000'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64isar0_el1_fieldset_0_crc32">CRC32, bits \[19:16\]</span>  
Indicates support for the following CRC32 instructions `CRC32B`, `CRC32H`, `CRC32W`, `CRC32X`, `CRC32CB`, `CRC32CH`, `CRC32CW`, and `CRC32CX` in AArch64 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **CRC32** | **Meaning**                                     |
|-----------|-------------------------------------------------|
| `'0000'`  | The specified instructions are not implemented. |
| `'0001'`  | The specified instructions are implemented.     |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_crc32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_crc32">FEAT_CRC32</a> implements the functionality identified by the value `'0001'`.

From Armv8.1, the value `'0000'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64isar0_el1_fieldset_0_sha2">SHA2, bits \[15:12\]</span>  
Indicates support for SHA2 instructions in AArch64 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

<table>
<thead>
<tr class="header">
<th><strong>SHA2</strong></th>
<th><strong>Meaning</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td><p><code>'0000'</code></p></td>
<td><p>No SHA2 instructions implemented.</p></td>
</tr>
<tr class="even">
<td><p><code>'0001'</code></p></td>
<td><p>Implements instructions: <code>SHA256H</code>, <code>SHA256H2</code>, <code>SHA256SU0</code>, and <code>SHA256SU1</code>.</p></td>
</tr>
<tr class="odd">
<td><p><code>'0010'</code></p></td>
<td><p>Implements instructions:</p>
<ul>
<li><p><code>SHA256H</code>, <code>SHA256H2</code>, <code>SHA256SU0</code>, and <code>SHA256SU1</code>.</p></li>
<li><p><code>SHA512H</code>, <code>SHA512H2</code>, <code>SHA512SU0</code>, and <code>SHA512SU1</code>.</p></li>
</ul></td>
</tr>
</tbody>
</table>

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_sha256" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_sha256">FEAT_SHA256</a> implements the functionality identified by the value `'0001'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sha512" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_sha512">FEAT_SHA512</a> implements the functionality identified by the value `'0010'`.

If the value of ID_AA64ISAR0_EL1.SHA1 is `'0000'`, this field must have the value `'0000'`.

If the value of this field is `'0010'`, ID_AA64ISAR0_EL1.SHA3 must have the value `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64isar0_el1_fieldset_0_sha1">SHA1, bits \[11:8\]</span>  
Indicates support for the following SHA1 instructions `SHA1C`, `SHA1P`, `SHA1M`, `SHA1H`, `SHA1SU0`, and `SHA1SU1` in AArch64 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SHA1** | **Meaning**                                     |
|----------|-------------------------------------------------|
| `'0000'` | The specified instructions are not implemented. |
| `'0001'` | The specified instructions are implemented.     |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_sha1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_sha1">FEAT_SHA1</a> implements the functionality identified by the value `'0001'`.

If the value of ID_AA64ISAR0_EL1.SHA2 is `'0000'`, this field must have the value `'0000'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch64_id_aa64isar0_el1_fieldset_0_aes">AES, bits \[7:4\]</span>  
Indicates support for AES instructions in AArch64 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **AES**  | **Meaning**                                                                                  |
|----------|----------------------------------------------------------------------------------------------|
| `'0000'` | No AES instructions implemented.                                                             |
| `'0001'` | `AESE`, `AESD`, `AESMC`, and `AESIMC` instructions implemented.                              |
| `'0010'` | As for `'0001'`, plus `PMULL` and `PMULL2` instructions operating on 64-bit source elements. |

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_aes" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_aes">FEAT_AES</a> implements the functionality identified by the value `'0001'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmull" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmull">FEAT_PMULL</a> implements the functionality identified by the value `'0010'`.

All other values are reserved.

Access to this field is RO.

<!-- -->

<span id="field_AArch64_ID_AA64ISAR0_EL1_fieldset_0_Reserved">Bits \[3:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing ID_AA64ISAR0_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, ID_AA64ISAR0_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0000'` | `'0110'` | `'000'` |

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
        if EL2Enabled() && HCR_EL2().TID3 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadID_AA64ISAR0_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadID_AA64ISAR0_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadID_AA64ISAR0_EL1();
    end;
