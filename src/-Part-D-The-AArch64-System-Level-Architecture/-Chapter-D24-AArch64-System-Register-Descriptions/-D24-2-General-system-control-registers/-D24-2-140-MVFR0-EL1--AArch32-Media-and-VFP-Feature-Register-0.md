##### ​D24.2.140
MVFR0_EL1, AArch32 Media and VFP Feature Register 0

##### D24.2.140 MVFR0_EL1, AArch32 Media and VFP Feature Register 0

The MVFR0_EL1 characteristics are:

Purpose  
Describes the features provided by the AArch32 Advanced SIMD and floating-point implementation.

Must be interpreted with <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-141-MVFR1-EL1--AArch32-Media-and-VFP-Feature-Register-1?lang=en#reg_aarch64_mvfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-141-MVFR1-EL1--AArch32-Media-and-VFP-Feature-Register-1?lang=en#reg_aarch64_mvfr1_el1">MVFR1_EL1</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-142-MVFR2-EL1--AArch32-Media-and-VFP-Feature-Register-2?lang=en#reg_aarch64_mvfr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-142-MVFR2-EL1--AArch32-Media-and-VFP-Feature-Register-2?lang=en#reg_aarch64_mvfr2_el1">MVFR2_EL1</a>.

For general information about the interpretation of the ID registers see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
AArch64 System register MVFR0_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-116-MVFR0--Media-and-VFP-Feature-Register-0?lang=en#reg_aarch32_mvfr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-116-MVFR0--Media-and-VFP-Feature-Register-0?lang=en#reg_aarch32_mvfr0">MVFR0[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to MVFR0_EL1 are <span class="small">UNDEFINED</span>.

In an implementation where at least one Exception level supports execution in AArch32 state, but there is no support for Advanced SIMD and floating-point operation, this register is RAZ.

<!-- -->

Attributes  
MVFR0_EL1 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_mvfr0_el1_fieldset_0">When FEAT_AA32 is implemented:</span>  
<div id="aarch64_mvfr0_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c92?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c92" />

</div>

<span id="field_aarch64_mvfr0_el1_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_mvfr0_el1_fieldset_0_fpround">FPRound, bits \[31:28\]</span>  
Floating-Point Rounding modes. Indicates whether the floating-point implementation provides support for rounding modes.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **FPRound** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|-------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`    | Not implemented, or only Round to Nearest mode supported, except that Round towards Zero mode is supported for VCVT instructions that always use that rounding mode regardless of the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr">FPSCR</a> setting. |
| `'0001'`    | All rounding modes supported.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |

All other values are reserved.

In Armv8-A the permitted values are `'0000'` and `'0001'`.

Access to this field is RO.

<span id="field_aarch64_mvfr0_el1_fieldset_0_fpshvec">FPShVec, bits \[27:24\]</span>  
Short Vectors. Indicates whether the floating-point implementation provides support for the use of short vectors.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **FPShVec** | **Meaning**                       |
|-------------|-----------------------------------|
| `'0000'`    | Short vectors not supported.      |
| `'0001'`    | Short vector operation supported. |

All other values are reserved.

In Armv8-A the only permitted value is `'0000'`.

Access to this field is RO.

<span id="field_aarch64_mvfr0_el1_fieldset_0_fpsqrt">FPSqrt, bits \[23:20\]</span>  
Square Root. Indicates whether the floating-point implementation provides support for the ARMv6 VFP square root operations.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **FPSqrt** | **Meaning**                |
|------------|----------------------------|
| `'0000'`   | Not supported in hardware. |
| `'0001'`   | Supported.                 |

All other values are reserved.

In Armv8-A the permitted values are `'0000'` and `'0001'`.

The VSQRT.F32 instruction also requires the single-precision floating-point attribute, bits \[7:4\], and the VSQRT.F64 instruction also requires the double-precision floating-point attribute, bits \[11:8\].

Access to this field is RO.

<span id="field_aarch64_mvfr0_el1_fieldset_0_fpdivide">FPDivide, bits \[19:16\]</span>  
Indicates whether the floating-point implementation provides support for VFP divide operations.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **FPDivide** | **Meaning**                |
|--------------|----------------------------|
| `'0000'`     | Not supported in hardware. |
| `'0001'`     | Supported.                 |

All other values are reserved.

In Armv8-A the permitted values are `'0000'` and `'0001'`.

The VDIV.F32 instruction also requires the single-precision floating-point attribute, bits \[7:4\], and the VDIV.F64 instruction also requires the double-precision floating-point attribute, bits \[11:8\].

Access to this field is RO.

<span id="field_aarch64_mvfr0_el1_fieldset_0_fptrap">FPTrap, bits \[15:12\]</span>  
Floating-Point Exception Trapping. Indicates whether the floating-point implementation provides support for exception trapping.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **FPTrap** | **Meaning**    |
|------------|----------------|
| `'0000'`   | Not supported. |
| `'0001'`   | Supported.     |

All other values are reserved.

A value of `'0001'` indicates that, when the corresponding trap is enabled, a floating-point exception generates an exception.

Access to this field is RO.

<span id="field_aarch64_mvfr0_el1_fieldset_0_fpdp">FPDP, bits \[11:8\]</span>  
Floating-Point Double-Precision. Indicates whether the floating-point implementation provides support for double-precision operations.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **FPDP** | **Meaning**                                                                                                                                                                                |
|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'` | Not supported in hardware.                                                                                                                                                                 |
| `'0001'` | Supported, VFPv2.                                                                                                                                                                          |
| `'0010'` | Supported, VFPv3, VFPv4, or Armv8. VFPv3 and Armv8 add an instruction to load a double-precision floating-point constant, and conversions between double-precision and fixed-point values. |

All other values are reserved.

In Armv8-A the permitted values are `'0000'` and `'0010'`.

A value of `'0001'` or `'0010'` indicates support for all VFP double-precision instructions in the supported version of VFP, except that, in addition to this field being nonzero:

- VSQRT.F64 is only available if the Square root field is `'0001'`.
- VDIV.F64 is only available if the Divide field is `'0001'`.
- Conversion between double-precision and single-precision is only available if the single-precision field is nonzero.

Access to this field is RO.

<span id="field_aarch64_mvfr0_el1_fieldset_0_fpsp">FPSP, bits \[7:4\]</span>  
Floating-Point Single-Precision. Indicates whether the floating-point implementation provides support for single-precision operations.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **FPSP** | **Meaning**                                                                                                                                                               |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'` | Not supported in hardware.                                                                                                                                                |
| `'0001'` | Supported, VFPv2.                                                                                                                                                         |
| `'0010'` | Supported, VFPv3 or VFPv4. VFPv3 adds an instruction to load a single-precision floating-point constant, and conversions between single-precision and fixed-point values. |

All other values are reserved.

In Armv8-A the permitted values are `'0000'` and `'0010'`.

A value of `'0001'` or `'0010'` indicates support for all VFP single-precision instructions in the supported version of VFP, except that, in addition to this field being nonzero:

- VSQRT.F32 is only available if the Square root field is `'0001'`.
- VDIV.F32 is only available if the Divide field is `'0001'`.
- Conversion between double-precision and single-precision is only available if the double-precision field is nonzero.

Access to this field is RO.

<span id="field_aarch64_mvfr0_el1_fieldset_0_simdreg">SIMDReg, bits \[3:0\]</span>  
Advanced SIMD registers. Indicates whether the Advanced SIMD and floating-point implementation provides support for the Advanced SIMD and floating-point register bank.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SIMDReg** | **Meaning**                                                                                      |
|-------------|--------------------------------------------------------------------------------------------------|
| `'0000'`    | The implementation has no Advanced SIMD and floating-point support.                              |
| `'0001'`    | The implementation includes floating-point support with 16 x 64-bit registers.                   |
| `'0010'`    | The implementation includes Advanced SIMD and floating-point support with 32 x 64-bit registers. |

All other values are reserved.

In Armv8-A the permitted values are `'0000'` and `'0010'`.

Access to this field is RO.

<!-- -->

<span id="fieldset_aarch64_mvfr0_el1_fieldset_1">Otherwise:</span>  
<div id="aarch64_mvfr0_el1_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89af7?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89af7" />

</div>

<span id="field_aarch64_mvfr0_el1_fieldset_1_reserved">Bits \[63:0\]</span>  
Reserved, <span class="small">UNKNOWN</span>.

###### Accessing MVFR0_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, MVFR0_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0000'` | `'0011'` | `'000'` |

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
            X{64}(t) = DirectReadMVFR0_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadMVFR0_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadMVFR0_EL1();
    end;
