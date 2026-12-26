##### ​G8.2.116
MVFR0, Media and VFP Feature Register 0

##### G8.2.116 MVFR0, Media and VFP Feature Register 0

The MVFR0 characteristics are:

Purpose  
Describes the features provided by the AArch32 Advanced SIMD and floating-point implementation.

Must be interpreted with <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-117-MVFR1--Media-and-VFP-Feature-Register-1?lang=en#reg_aarch32_mvfr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-117-MVFR1--Media-and-VFP-Feature-Register-1?lang=en#reg_aarch32_mvfr1">MVFR1</a> and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-118-MVFR2--Media-and-VFP-Feature-Register-2?lang=en#reg_aarch32_mvfr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-118-MVFR2--Media-and-VFP-Feature-Register-2?lang=en#reg_aarch32_mvfr2">MVFR2</a>.

For general information about the interpretation of the ID registers see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
AArch32 System register MVFR0 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-140-MVFR0-EL1--AArch32-Media-and-VFP-Feature-Register-0?lang=en#reg_aarch64_mvfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-140-MVFR0-EL1--AArch32-Media-and-VFP-Feature-Register-0?lang=en#reg_aarch64_mvfr0_el1">MVFR0_EL1[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to MVFR0 are <span class="small">UNDEFINED</span>.

Implemented only if the implementation includes Advanced SIMD and floating-point instructions.

<!-- -->

Attributes  
MVFR0 is a 32-bit register.

###### Field descriptions

<div id="aarch32_mvfr0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa2f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa2f" />

</div>

<span id="field_aarch32_mvfr0_fieldset_0_fpround">FPRound, bits \[31:28\]</span>  
Floating-Point Rounding modes. Indicates whether the floating-point implementation provides support for rounding modes.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **FPRound** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|-------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'`    | Not implemented, or only Round to Nearest mode supported, except that Round towards Zero mode is supported for VCVT instructions that always use that rounding mode regardless of the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr">FPSCR</a> setting. |
| `'0001'`    | All rounding modes supported.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |

All other values are reserved.

In Armv8, the permitted values are `'0000'` and `'0001'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_mvfr0_fieldset_0_fpshvec">FPShVec, bits \[27:24\]</span>  
Short Vectors. Indicates whether the floating-point implementation provides support for the use of short vectors.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **FPShVec** | **Meaning**                       |
|-------------|-----------------------------------|
| `'0000'`    | Short vectors not supported.      |
| `'0001'`    | Short vector operation supported. |

All other values are reserved.

In Armv8, the only permitted value is `'0000'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_mvfr0_fieldset_0_fpsqrt">FPSqrt, bits \[23:20\]</span>  
Square Root. Indicates whether the floating-point implementation provides support for the ARMv6 VFP square root operations.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **FPSqrt** | **Meaning**                |
|------------|----------------------------|
| `'0000'`   | Not supported in hardware. |
| `'0001'`   | Supported.                 |

All other values are reserved.

In Armv8, the permitted values are `'0000'` and `'0001'`.

The VSQRT.F32 instruction also requires the single-precision floating-point attribute, bits \[7:4\], and the VSQRT.F64 instruction also requires the double-precision floating-point attribute, bits \[11:8\].

Access to this field is RO.

<!-- -->

<span id="field_aarch32_mvfr0_fieldset_0_fpdivide">FPDivide, bits \[19:16\]</span>  
Indicates whether the floating-point implementation provides support for VFP divide operations.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **FPDivide** | **Meaning**                |
|--------------|----------------------------|
| `'0000'`     | Not supported in hardware. |
| `'0001'`     | Supported.                 |

All other values are reserved.

In Armv8, the permitted values are `'0000'` and `'0001'`.

The VDIV.F32 instruction also requires the single-precision floating-point attribute, bits \[7:4\], and the VDIV.F64 instruction also requires the double-precision floating-point attribute, bits \[11:8\].

Access to this field is RO.

<!-- -->

<span id="field_aarch32_mvfr0_fieldset_0_fptrap">FPTrap, bits \[15:12\]</span>  
Floating-Point Exception Trapping. Indicates whether the floating-point implementation provides support for exception trapping.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **FPTrap** | **Meaning**    |
|------------|----------------|
| `'0000'`   | Not supported. |
| `'0001'`   | Supported.     |

All other values are reserved.

A value of `'0001'` indicates that, when the corresponding trap is enabled, a floating-point exception generates an exception.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_mvfr0_fieldset_0_fpdp">FPDP, bits \[11:8\]</span>  
Floating-Point Double-Precision. Indicates whether the floating-point implementation provides support for double-precision operations.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **FPDP** | **Meaning**                                                                                                                                                                                |
|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'` | Not supported in hardware.                                                                                                                                                                 |
| `'0001'` | Supported, VFPv2.                                                                                                                                                                          |
| `'0010'` | Supported, VFPv3, VFPv4, or Armv8. VFPv3 and Armv8 add an instruction to load a double-precision floating-point constant, and conversions between double-precision and fixed-point values. |

All other values are reserved.

In Armv8, the permitted values are `'0000'` and `'0010'`.

A value of `'0001'` or `'0010'` indicates support for all VFP double-precision instructions in the supported version of VFP, except that, in addition to this field being nonzero:

- VSQRT.F64 is only available if the Square root field is `'0001'`.
- VDIV.F64 is only available if the Divide field is `'0001'`.
- Conversion between double-precision and single-precision is only available if the single-precision field is nonzero.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_mvfr0_fieldset_0_fpsp">FPSP, bits \[7:4\]</span>  
Floating-Point Single-Precision. Indicates whether the floating-point implementation provides support for single-precision operations.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **FPSP** | **Meaning**                                                                                                                                                               |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0000'` | Not supported in hardware.                                                                                                                                                |
| `'0001'` | Supported, VFPv2.                                                                                                                                                         |
| `'0010'` | Supported, VFPv3 or VFPv4. VFPv3 adds an instruction to load a single-precision floating-point constant, and conversions between single-precision and fixed-point values. |

All other values are reserved.

In Armv8, the permitted values are `'0000'` and `'0010'`.

A value of `'0001'` or `'0010'` indicates support for all VFP single-precision instructions in the supported version of VFP, except that, in addition to this field being nonzero:

- VSQRT.F32 is only available if the Square root field is `'0001'`.
- VDIV.F32 is only available if the Divide field is `'0001'`.
- Conversion between double-precision and single-precision is only available if the double-precision field is nonzero.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_mvfr0_fieldset_0_simdreg">SIMDReg, bits \[3:0\]</span>  
Advanced SIMD registers. Indicates whether the Advanced SIMD and floating-point implementation provides support for the Advanced SIMD and floating-point register bank.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SIMDReg** | **Meaning**                                                                                      |
|-------------|--------------------------------------------------------------------------------------------------|
| `'0000'`    | The implementation has no Advanced SIMD and floating-point support.                              |
| `'0001'`    | The implementation includes floating-point support with 16 x 64-bit registers.                   |
| `'0010'`    | The implementation includes Advanced SIMD and floating-point support with 32 x 64-bit registers. |

All other values are reserved.

In Armv8, the permitted values are `'0000'` and `'0010'`.

Access to this field is RO.

###### Accessing MVFR0

Accesses to this register use the following encodings in the System register encoding space:

###### `VMRS{<c>}{<q>} <Rt>, <spec_reg>`

| **reg**  |
|----------|
| `'0111'` |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && CPTR_EL3().TFP == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if (IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SCR().NS == '1' && NSACR().cp10 == '0') || CPACR().cp10 == '00' then
            Undefined();
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && !ELIsInHost(EL2) && CPTR_EL2().TFP == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x07);
        elsif ELIsInHost(EL2) && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && CPTR_EL2().FPEN IN {'x0'} then
            AArch64_AArch32SystemAccessTrap(EL2, 0x07);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && ((IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SCR().NS == '1' && NSACR().cp10 == '0') || HCPTR().TCP10 == '1') then
            AArch32_TakeHypTrapException(0x08);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TID3 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x08);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TID3 == '1' then
            AArch32_TakeHypTrapException(0x08);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && CPTR_EL3().TFP == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x07);
            end;
        else
            R(t) = DirectReadMVFR0();
        end;
    elsif PSTATE.EL == EL2 then
        if EL2Enabled() && ((ELUsingAArch32(EL3) && SCR().NS == '1' && NSACR().cp10 == '0') || HCPTR().TCP10 == '1') then
            AArch32_TakeHypTrapException(0x00);
        elsif HaveEL(EL3) && !ELUsingAArch32(EL3) && CPTR_EL3().TFP == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x07);
            end;
        else
            R(t) = DirectReadMVFR0();
        end;
    elsif PSTATE.EL == EL3 then
        if CPACR().cp10 == '00' then
            Undefined();
        else
            R(t) = DirectReadMVFR0();
        end;
    end;
