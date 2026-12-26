##### ​D24.2.108
ID_ISAR6_EL1, AArch32 Instruction Set Attribute Register
6

##### D24.2.108 ID_ISAR6_EL1, AArch32 Instruction Set Attribute Register 6

The ID_ISAR6_EL1 characteristics are:

Purpose  
Provides information about the instruction sets implemented by the PE in AArch32 state.

Must be interpreted with <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-102-ID-ISAR0-EL1--AArch32-Instruction-Set-Attribute-Register-0?lang=en#reg_aarch64_id_isar0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-102-ID-ISAR0-EL1--AArch32-Instruction-Set-Attribute-Register-0?lang=en#reg_aarch64_id_isar0_el1">ID_ISAR0_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-103-ID-ISAR1-EL1--AArch32-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_isar1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-103-ID-ISAR1-EL1--AArch32-Instruction-Set-Attribute-Register-1?lang=en#reg_aarch64_id_isar1_el1">ID_ISAR1_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-104-ID-ISAR2-EL1--AArch32-Instruction-Set-Attribute-Register-2?lang=en#reg_aarch64_id_isar2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-104-ID-ISAR2-EL1--AArch32-Instruction-Set-Attribute-Register-2?lang=en#reg_aarch64_id_isar2_el1">ID_ISAR2_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-105-ID-ISAR3-EL1--AArch32-Instruction-Set-Attribute-Register-3?lang=en#reg_aarch64_id_isar3_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-105-ID-ISAR3-EL1--AArch32-Instruction-Set-Attribute-Register-3?lang=en#reg_aarch64_id_isar3_el1">ID_ISAR3_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-106-ID-ISAR4-EL1--AArch32-Instruction-Set-Attribute-Register-4?lang=en#reg_aarch64_id_isar4_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-106-ID-ISAR4-EL1--AArch32-Instruction-Set-Attribute-Register-4?lang=en#reg_aarch64_id_isar4_el1">ID_ISAR4_EL1</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-107-ID-ISAR5-EL1--AArch32-Instruction-Set-Attribute-Register-5?lang=en#reg_aarch64_id_isar5_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-107-ID-ISAR5-EL1--AArch32-Instruction-Set-Attribute-Register-5?lang=en#reg_aarch64_id_isar5_el1">ID_ISAR5_EL1</a>.

For general information about the interpretation of the ID registers see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
AArch64 System register ID_ISAR6_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-92-ID-ISAR6--Instruction-Set-Attribute-Register-6?lang=en#reg_aarch32_id_isar6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-92-ID-ISAR6--Instruction-Set-Attribute-Register-6?lang=en#reg_aarch32_id_isar6">ID_ISAR6[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_ISAR6_EL1 are <span class="small">UNDEFINED</span>.

> #### Note
>
> Prior to the introduction of the features described by this register, this register was unnamed and reserved, <span class="small">RES0</span> from EL1, EL2, and EL3.

<!-- -->

Attributes  
ID_ISAR6_EL1 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_id_isar6_el1_fieldset_0">When FEAT_AA32 is implemented:</span>  
<div id="aarch64_id_isar6_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89bb2?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89bb2" />

</div>

<span id="field_aarch64_id_isar6_el1_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_id_isar6_el1_fieldset_0_clrbhb">CLRBHB, bits \[31:28\]</span>  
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

<span id="field_aarch64_id_isar6_el1_fieldset_0_i8mm">I8MM, bits \[27:24\]</span>  
Indicates support for the following Advanced SIMD Int8 matrix multiplication instructions `VSMMLA`, `VSUDOT`, `VUMMLA`, `VUSMMLA`, and `VUSDOT` in AArch32 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **I8MM** | **Meaning**                                                  |
|----------|--------------------------------------------------------------|
| `'0000'` | Int8 matrix multiplication instructions are not implemented. |
| `'0001'` | The specified instructions are implemented.                  |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_aa32i8mm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_aa32i8mm">FEAT_AA32I8MM</a> implements the functionality identified by `'0001'`.

Access to this field is RO.

<span id="field_aarch64_id_isar6_el1_fieldset_0_bf16">BF16, bits \[23:20\]</span>  
Indicates support for the following Advanced SIMD and floating-point BFloat16 instructions `VCVT`, `VCVTB`, `VCVTT`, `VDOT`, `VFMAB`, `VFMAT`, and `VMMLA` instructions with BFloat16 operand or result types in AArch32 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **BF16** | **Meaning**                                 |
|----------|---------------------------------------------|
| `'0000'` | BFloat16 instructions are not implemented.  |
| `'0001'` | The specified instructions are implemented. |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_aa32bf16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-7-The-Armv8-6-architecture-extension?lang=en#feat_feat_aa32bf16">FEAT_AA32BF16</a> implements the functionality identified by `'0001'`.

Access to this field is RO.

<span id="field_aarch64_id_isar6_el1_fieldset_0_specres">SPECRES, bits \[19:16\]</span>  
Indicates support for prediction invalidation instructions in AArch32 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SPECRES** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|-------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`    | Prediction invalidation instructions are not implemented.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `'0001'`    | <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-26-CFPRCTX--Control-Flow-Prediction-Restriction-by-Context?lang=en#reg_aarch32_cfprctx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-26-CFPRCTX--Control-Flow-Prediction-Restriction-by-Context?lang=en#reg_aarch32_cfprctx">CFPRCTX</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-51-DVPRCTX--Data-Value-Prediction-Restriction-by-Context?lang=en#reg_aarch32_dvprctx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-51-DVPRCTX--Data-Value-Prediction-Restriction-by-Context?lang=en#reg_aarch32_dvprctx">DVPRCTX</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-35-CPPRCTX--Cache-Prefetch-Prediction-Restriction-by-Context?lang=en#reg_aarch32_cpprctx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-35-CPPRCTX--Cache-Prefetch-Prediction-Restriction-by-Context?lang=en#reg_aarch32_cpprctx">CPPRCTX</a> instructions are implemented. |
| `'0010'`    | As `'0001'`, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-29-COSPRCTX--Clear-Other-Speculative-Prediction-Restriction-by-Context?lang=en#reg_aarch32_cosprctx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-29-COSPRCTX--Clear-Other-Speculative-Prediction-Restriction-by-Context?lang=en#reg_aarch32_cosprctx">COSPRCTX</a> instruction is implemented.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_specres" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_specres">FEAT_SPECRES</a> implements the functionality identified by `'0001'`.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_specres2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_specres2">FEAT_SPECRES2</a> implements the functionality identified by `'0010'`.

From Armv8.5, the value `'0000'` is not permitted.

From Armv8.9, the value `'0001'` is not permitted.

Access to this field is RO.

<span id="field_aarch64_id_isar6_el1_fieldset_0_sb">SB, bits \[15:12\]</span>  
Indicates support for the `SB` instruction in AArch32 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SB**   | **Meaning**                          |
|----------|--------------------------------------|
| `'0000'` | `SB` instruction is not implemented. |
| `'0001'` | `SB` instruction is implemented.     |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_sb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_sb">FEAT_SB</a> implements the functionality identified by `'0001'`.

From Armv8.5, value `'0000'` is not permitted.

Access to this field is RO.

<span id="field_aarch64_id_isar6_el1_fieldset_0_fhm">FHM, bits \[11:8\]</span>  
Indicates support for the following Advanced SIMD and floating-point `VFMAL` and `VFMSL` instructions in AArch32 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **FHM**  | **Meaning**                                     |
|----------|-------------------------------------------------|
| `'0000'` | The specified instructions are not implemented. |
| `'0001'` | The specified instructions are implemented.     |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_fhm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_fhm">FEAT_FHM</a> implements the functionality identified by `'0001'`.

From Armv8.2, the permitted values are `'0000'` and `'0001'`.

Access to this field is RO.

<span id="field_aarch64_id_isar6_el1_fieldset_0_dp">DP, bits \[7:4\]</span>  
Indicates support for dot product instructions in AArch32 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **DP**   | **Meaning**                                       |
|----------|---------------------------------------------------|
| `'0000'` | Dot product instructions are not implemented.     |
| `'0001'` | `VUDOT` and `VSDOT` instructions are implemented. |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_dotprod" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_dotprod">FEAT_DotProd</a> implements the functionality identified by `'0001'`.

In Armv8.2, the permitted values are `'0000'` and `'0001'`.

From Armv8.4, the only permitted value is `'0001'`.

Access to this field is RO.

<span id="field_aarch64_id_isar6_el1_fieldset_0_jscvt">JSCVT, bits \[3:0\]</span>  
Indicates support for the `VJCVT` instruction in AArch32 state.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **JSCVT** | **Meaning**                                 |
|-----------|---------------------------------------------|
| `'0000'`  | The `VJCVT` instruction is not implemented. |
| `'0001'`  | The `VJCVT` instruction is implemented.     |

All other values are reserved.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_jscvt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-4-The-Armv8-3-architecture-extension?lang=en#feat_feat_jscvt">FEAT_JSCVT</a> implements the functionality identified by `'0001'`.

In Armv8.0, Armv8.1, and Armv8.2, the only permitted value is `'0000'`.

From Armv8.3, if Advanced SIMD or Floating-point is implemented, the value `'0000'` is not implemented.

From Armv8.3, if Advanced SIMD or Floating-point is not implemented, the only permitted value is `'0000'`.

Access to this field is RO.

<!-- -->

<span id="fieldset_aarch64_id_isar6_el1_fieldset_1">Otherwise:</span>  
<div id="aarch64_id_isar6_el1_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a11c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a11c" />

</div>

<span id="field_aarch64_id_isar6_el1_fieldset_1_reserved">Bits \[63:0\]</span>  
Reserved, <span class="small">UNKNOWN</span>.

###### Accessing ID_ISAR6_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, ID_ISAR6_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0000'` | `'0010'` | `'111'` |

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
        if EL2Enabled() && (IsFeatureImplemented(FEAT_FGT) || !IsZero(ID_ISAR6_EL1()) || ImpDefBool("ID_ISAR6_EL1 trapped by HCR_EL2.TID3")) && HCR_EL2().TID3 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadID_ISAR6_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadID_ISAR6_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadID_ISAR6_EL1();
    end;
