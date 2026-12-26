##### ​G8.2.92
ID_ISAR6, Instruction Set Attribute Register 6

##### G8.2.92 ID_ISAR6, Instruction Set Attribute Register 6

The ID_ISAR6 characteristics are:

Purpose  
Provides information about the instruction sets implemented by the PE in AArch32 state.

Must be interpreted with <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-86-ID-ISAR0--Instruction-Set-Attribute-Register-0?lang=en#reg_aarch32_id_isar0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-86-ID-ISAR0--Instruction-Set-Attribute-Register-0?lang=en#reg_aarch32_id_isar0">ID_ISAR0</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-87-ID-ISAR1--Instruction-Set-Attribute-Register-1?lang=en#reg_aarch32_id_isar1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-87-ID-ISAR1--Instruction-Set-Attribute-Register-1?lang=en#reg_aarch32_id_isar1">ID_ISAR1</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-88-ID-ISAR2--Instruction-Set-Attribute-Register-2?lang=en#reg_aarch32_id_isar2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-88-ID-ISAR2--Instruction-Set-Attribute-Register-2?lang=en#reg_aarch32_id_isar2">ID_ISAR2</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-89-ID-ISAR3--Instruction-Set-Attribute-Register-3?lang=en#reg_aarch32_id_isar3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-89-ID-ISAR3--Instruction-Set-Attribute-Register-3?lang=en#reg_aarch32_id_isar3">ID_ISAR3</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-90-ID-ISAR4--Instruction-Set-Attribute-Register-4?lang=en#reg_aarch32_id_isar4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-90-ID-ISAR4--Instruction-Set-Attribute-Register-4?lang=en#reg_aarch32_id_isar4">ID_ISAR4</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-91-ID-ISAR5--Instruction-Set-Attribute-Register-5?lang=en#reg_aarch32_id_isar5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-91-ID-ISAR5--Instruction-Set-Attribute-Register-5?lang=en#reg_aarch32_id_isar5">ID_ISAR5</a>.

For general information about the interpretation of the ID registers, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
AArch32 System register ID_ISAR6 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-108-ID-ISAR6-EL1--AArch32-Instruction-Set-Attribute-Register-6?lang=en#reg_aarch64_id_isar6_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-108-ID-ISAR6-EL1--AArch32-Instruction-Set-Attribute-Register-6?lang=en#reg_aarch64_id_isar6_el1">ID_ISAR6_EL1[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to ID_ISAR6 are <span class="small">UNDEFINED</span>.

> #### Note
>
> Prior to the introduction of the features described by this register, this register was unnamed and reserved, <span class="small">RES0</span> from EL1, EL2, and EL3.

<!-- -->

Attributes  
ID_ISAR6 is a 32-bit register.

###### Field descriptions

<div id="aarch32_id_isar6_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d56?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d56" />

</div>

<span id="field_aarch32_id_isar6_fieldset_0_clrbhb">CLRBHB, bits \[31:28\]</span>  
Indicates support for the `CLRBHB` instruction in AArch32 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **CLRBHB** | **Meaning**                              |
|------------|------------------------------------------|
| `'0000'`   | `CLRBHB` instruction is not implemented. |
| `'0001'`   | `CLRBHB` instruction is implemented.     |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_clrbhb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_clrbhb">FEAT_CLRBHB</a> implements the functionality identified by `'0001'`.

From Armv8.9, the value `'0000'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar6_fieldset_0_i8mm">I8MM, bits \[27:24\]</span>  
Indicates support for Advanced SIMD and floating-point Int8 matrix multiplication instructions `VSMMLA`, `VSUDOT`, `VUMMLA`, `VUSMMLA`, and `VUSDOT` in AArch32 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **I8MM** | **Meaning**                                                  |
|----------|--------------------------------------------------------------|
| `'0000'` | Int8 matrix multiplication instructions are not implemented. |
| `'0001'` | The specified instructions are implemented.                  |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_aa32i8mm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_aa32i8mm">FEAT_AA32I8MM</a> implements the functionality identified by `'0001'`.

From Armv8.2, the permitted values are `'0000'` and `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar6_fieldset_0_bf16">BF16, bits \[23:20\]</span>  
Indicates support for Advanced SIMD and floating-point BFloat16 instructions `VCVT`, `VCVTB`, `VCVTT`, `VDOT`, `VFMAB`, `VFMAT`, and `VMMLA` instructions with BFloat16 operand or result types in AArch32 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **BF16** | **Meaning**                                 |
|----------|---------------------------------------------|
| `'0000'` | BFloat16 instructions are not implemented.  |
| `'0001'` | The specified instructions are implemented. |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_aa32bf16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_aa32bf16">FEAT_AA32BF16</a> implements the functionality identified by `'0001'`.

From Armv8.2, the permitted values are `'0000'` and `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar6_fieldset_0_specres">SPECRES, bits \[19:16\]</span>  
Indicates support for prediction invalidation instructions in AArch32 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SPECRES** | **Meaning**                                                       |
|-------------|-------------------------------------------------------------------|
| `'0000'`    | Prediction invalidation instructions are not implemented.         |
| `'0001'`    | `CFPRCTX`, `DVPRCTX`, and `CPPRCTX` instructions are implemented. |
| `'0010'`    | As `'0001'`, and the `COSPRCTX` instruction is implemented.       |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_specres" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_specres">FEAT_SPECRES</a> implements the functionality identified by `'0001'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_specres2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_specres2">FEAT_SPECRES2</a> implements the functionality identified by `'0010'`.

From Armv8.5, the value `'0000'` is not permitted.

From Armv8.9, the value `'0001'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar6_fieldset_0_sb">SB, bits \[15:12\]</span>  
Indicates support for `SB` instruction in AArch32 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SB**   | **Meaning**                          |
|----------|--------------------------------------|
| `'0000'` | `SB` instruction is not implemented. |
| `'0001'` | `SB` instruction is implemented.     |

All other values are reserved.

From Armv8.5, the value `'0000'` is not permitted.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar6_fieldset_0_fhm">FHM, bits \[11:8\]</span>  
Indicates support for Advanced SIMD and floating-point `VFMAL` and `VFMSL` instructions in AArch32 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **FHM**  | **Meaning**                                       |
|----------|---------------------------------------------------|
| `'0000'` | `VFMAL` and `VFMSL` instructions not implemented. |
| `'0001'` | `VFMAL` and `VFMSL` instructions implemented.     |

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_fhm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_fhm">FEAT_FHM</a> implements the functionality identified by the value `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar6_fieldset_0_dp">DP, bits \[7:4\]</span>  
Indicates support for dot product instructions in AArch32 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **DP**   | **Meaning**                                   |
|----------|-----------------------------------------------|
| `'0000'` | No dot product instructions implemented.      |
| `'0001'` | `VUDOT` and `VSDOT` instructions implemented. |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_dotprod" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_dotprod">FEAT_DotProd</a> implements the functionality identified by the value `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_id_isar6_fieldset_0_jscvt">JSCVT, bits \[3:0\]</span>  
Indicates support for the JavaScript conversion instruction in AArch32 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **JSCVT** | **Meaning**                                 |
|-----------|---------------------------------------------|
| `'0000'`  | The `VJCVT` instruction is not implemented. |
| `'0001'`  | The `VJCVT` instruction is implemented.     |

All other values are reserved.

In Armv8.0, the only permitted value is `'0000'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_jscvt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_jscvt">FEAT_JSCVT</a> implements the functionality identified by `'0001'`.

From Armv8.3, if Advanced SIMD or Floating-point is implemented, the value `'0000'` is not permitted.

From Armv8.3, if Advanced SIMD or Floating-point is not implemented, the only permitted value is `'0000'`.

Access to this field is RO.

###### Accessing ID_ISAR6

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0000'` | `'0010'` | `'111'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T0 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T0 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && (IsFeatureImplemented(FEAT_FGT) || !IsZero(ID_ISAR6()) || ImpDefBool("ID_ISAR6 trapped by HCR_EL2.TID3")) && HCR_EL2().TID3 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && (IsFeatureImplemented(FEAT_FGT) || !IsZero(ID_ISAR6()) || ImpDefBool("ID_ISAR6 trapped by HCR.TID3")) && HCR().TID3 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            R(t) = DirectReadID_ISAR6();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadID_ISAR6();
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadID_ISAR6();
    end;
