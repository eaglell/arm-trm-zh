##### ​D24.2.141
MVFR1_EL1, AArch32 Media and VFP Feature Register 1

##### D24.2.141 MVFR1_EL1, AArch32 Media and VFP Feature Register 1

The MVFR1_EL1 characteristics are:

Purpose  
Describes the features provided by the AArch32 Advanced SIMD and floating-point implementation.

Must be interpreted with <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-140-MVFR0-EL1--AArch32-Media-and-VFP-Feature-Register-0?lang=en#reg_aarch64_mvfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-140-MVFR0-EL1--AArch32-Media-and-VFP-Feature-Register-0?lang=en#reg_aarch64_mvfr0_el1">MVFR0_EL1</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-142-MVFR2-EL1--AArch32-Media-and-VFP-Feature-Register-2?lang=en#reg_aarch64_mvfr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-142-MVFR2-EL1--AArch32-Media-and-VFP-Feature-Register-2?lang=en#reg_aarch64_mvfr2_el1">MVFR2_EL1</a>.

For general information about the interpretation of the ID registers see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
AArch64 System register MVFR1_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-117-MVFR1--Media-and-VFP-Feature-Register-1?lang=en#reg_aarch32_mvfr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-117-MVFR1--Media-and-VFP-Feature-Register-1?lang=en#reg_aarch32_mvfr1">MVFR1[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to MVFR1_EL1 are <span class="small">UNDEFINED</span>.

In an implementation where at least one Exception level supports execution in AArch32 state, but there is no support for Advanced SIMD and floating-point operation, this register is RAZ.

<!-- -->

Attributes  
MVFR1_EL1 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_mvfr1_el1_fieldset_0">When FEAT_AA32 is implemented:</span>  
<div id="aarch64_mvfr1_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b06e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b06e" />

</div>

<span id="field_aarch64_mvfr1_el1_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_mvfr1_el1_fieldset_0_simdfmac">SIMDFMAC, bits \[31:28\]</span>  
Advanced SIMD Fused Multiply-Accumulate. Indicates whether the Advanced SIMD implementation provides fused multiply accumulate instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SIMDFMAC** | **Meaning**      |
|--------------|------------------|
| `'0000'`     | Not implemented. |
| `'0001'`     | Implemented.     |

All other values are reserved.

In Armv8-A, the permitted values are `'0000'` and `'0001'`.

The Advanced SIMD and floating-point implementations must provide the same level of support for these instructions.

Access to this field is RO.

<span id="field_aarch64_mvfr1_el1_fieldset_0_fphp">FPHP, bits \[27:24\]</span>  
Floating-Point Half-Precision. Indicates the level of half-precision floating-point support.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **FPHP** | **Meaning**                                                                                                                     |
|----------|---------------------------------------------------------------------------------------------------------------------------------|
| `'0000'` | Not supported.                                                                                                                  |
| `'0001'` | Floating-point half-precision conversion instructions are supported for conversion between single-precision and half-precision. |
| `'0010'` | As for `'0001'`, and adds instructions for conversion between double-precision and half-precision.                              |
| `'0011'` | As for `'0010'`, and adds support for half-precision floating-point arithmetic.                                                 |

All other values are reserved.

In Armv8, the permitted values are:

- `'0000'` in an implementation without floating-point support.
- `'0010'` in an implementation with floating-point support that does not include the <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_fp16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_fp16">FEAT_FP16</a> extension.
- `'0011'` in an implementation with floating-point support that includes the <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_fp16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_fp16">FEAT_FP16</a> extension.

The level of support indicated by this field must be equivalent to the level of support indicated by the SIMDHP field, meaning the permitted values are:

| Half-Precision instructions supported | FPHP     | SIMDHP   |
|---------------------------------------|----------|----------|
| No support                            | `'0000'` | `'0000'` |
| Conversions only                      | `'0010'` | `'0001'` |
| Conversions and arithmetic            | `'0011'` | `'0010'` |

Access to this field is RO.

<span id="field_aarch64_mvfr1_el1_fieldset_0_simdhp">SIMDHP, bits \[23:20\]</span>  
Advanced SIMD Half-Precision. Indicates the level of half-precision floating-point support.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SIMDHP** | **Meaning**                                                                                                           |
|------------|-----------------------------------------------------------------------------------------------------------------------|
| `'0000'`   | Not supported.                                                                                                        |
| `'0001'`   | SIMD half-precision conversion instructions are supported for conversion between single-precision and half-precision. |
| `'0010'`   | As for `'0001'`, and adds support for half-precision floating-point arithmetic.                                       |

All other values are reserved.

In Armv8, the permitted values are:

- `'0000'` in an implementation without SIMD floating-point support.
- `'0001'` in an implementation with SIMD floating-point support that does not include the <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_fp16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_fp16">FEAT_FP16</a> extension.
- `'0010'` in an implementation with SIMD floating-point support that includes the <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_fp16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_fp16">FEAT_FP16</a> extension.

The level of support indicated by this field must be equivalent to the level of support indicated by the FPHP field, meaning the permitted values are:

| Half-Precision instructions supported | FPHP     | SIMDHP   |
|---------------------------------------|----------|----------|
| No support                            | `'0000'` | `'0000'` |
| Conversions only                      | `'0010'` | `'0001'` |
| Conversions and arithmetic            | `'0011'` | `'0010'` |

Access to this field is RO.

<span id="field_aarch64_mvfr1_el1_fieldset_0_simdsp">SIMDSP, bits \[19:16\]</span>  
Advanced SIMD Single-Precision. Indicates whether the Advanced SIMD and floating-point implementation provides single-precision floating-point instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SIMDSP** | **Meaning**                                                                 |
|------------|-----------------------------------------------------------------------------|
| `'0000'`   | Not implemented.                                                            |
| `'0001'`   | Implemented. This value is permitted only if the SIMDInt field is `'0001'`. |

All other values are reserved.

In Armv8-A, the permitted values are `'0000'` and `'0001'`.

Access to this field is RO.

<span id="field_aarch64_mvfr1_el1_fieldset_0_simdint">SIMDInt, bits \[15:12\]</span>  
Advanced SIMD Integer. Indicates whether the Advanced SIMD and floating-point implementation provides integer instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SIMDInt** | **Meaning**      |
|-------------|------------------|
| `'0000'`    | Not implemented. |
| `'0001'`    | Implemented.     |

All other values are reserved.

In Armv8-A, the permitted values are `'0000'` and `'0001'`.

Access to this field is RO.

<span id="field_aarch64_mvfr1_el1_fieldset_0_simdls">SIMDLS, bits \[11:8\]</span>  
Advanced SIMD Load/Store. Indicates whether the Advanced SIMD and floating-point implementation provides load/store instructions.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SIMDLS** | **Meaning**      |
|------------|------------------|
| `'0000'`   | Not implemented. |
| `'0001'`   | Implemented.     |

All other values are reserved.

In Armv8-A, the permitted values are `'0000'` and `'0001'`.

Access to this field is RO.

<span id="field_aarch64_mvfr1_el1_fieldset_0_fpdnan">FPDNaN, bits \[7:4\]</span>  
Default NaN. Indicates whether the floating-point implementation provides support only for the default NaN.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **FPDNaN** | **Meaning**                                                 |
|------------|-------------------------------------------------------------|
| `'0000'`   | Not implemented, or hardware supports only the default NaN. |
| `'0001'`   | Hardware supports propagation of NaN values.                |

All other values are reserved.

In Armv8-A, the permitted values are `'0000'` and `'0001'`.

Access to this field is RO.

<span id="field_aarch64_mvfr1_el1_fieldset_0_fpftz">FPFtZ, bits \[3:0\]</span>  
Floating-Point Flush-to-Zero. Indicates whether the floating-point implementation provides support only for flush-to-zero.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **FPFtZ** | **Meaning**                                               |
|-----------|-----------------------------------------------------------|
| `'0000'`  | Not implemented, or hardware supports only flush-to-zero. |
| `'0001'`  | Hardware supports full denormalized number arithmetic.    |

All other values are reserved.

In Armv8-A, the permitted values are `'0000'` and `'0001'`.

Access to this field is RO.

<!-- -->

<span id="fieldset_aarch64_mvfr1_el1_fieldset_1">Otherwise:</span>  
<div id="aarch64_mvfr1_el1_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ecc?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ecc" />

</div>

<span id="field_aarch64_mvfr1_el1_fieldset_1_reserved">Bits \[63:0\]</span>  
Reserved, <span class="small">UNKNOWN</span>.

###### Accessing MVFR1_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, MVFR1_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0000'` | `'0011'` | `'001'` |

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
            X{64}(t) = DirectReadMVFR1_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadMVFR1_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadMVFR1_EL1();
    end;
