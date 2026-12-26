##### ​D24.2.142
MVFR2_EL1, AArch32 Media and VFP Feature Register 2

##### D24.2.142 MVFR2_EL1, AArch32 Media and VFP Feature Register 2

The MVFR2_EL1 characteristics are:

Purpose  
Describes the features provided by the AArch32 Advanced SIMD and floating-point implementation.

Must be interpreted with <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-140-MVFR0-EL1--AArch32-Media-and-VFP-Feature-Register-0?lang=en#reg_aarch64_mvfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-140-MVFR0-EL1--AArch32-Media-and-VFP-Feature-Register-0?lang=en#reg_aarch64_mvfr0_el1">MVFR0_EL1</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-141-MVFR1-EL1--AArch32-Media-and-VFP-Feature-Register-1?lang=en#reg_aarch64_mvfr1_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-141-MVFR1-EL1--AArch32-Media-and-VFP-Feature-Register-1?lang=en#reg_aarch64_mvfr1_el1">MVFR1_EL1</a>.

For general information about the interpretation of the ID registers, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#babfafhi">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
AArch64 System register MVFR2_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-118-MVFR2--Media-and-VFP-Feature-Register-2?lang=en#reg_aarch32_mvfr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-118-MVFR2--Media-and-VFP-Feature-Register-2?lang=en#reg_aarch32_mvfr2">MVFR2[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to MVFR2_EL1 are <span class="small">UNDEFINED</span>.

In an implementation where at least one Exception level supports execution in AArch32 state, but there is no support for Advanced SIMD and floating-point operation, this register is RAZ.

<!-- -->

Attributes  
MVFR2_EL1 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_mvfr2_el1_fieldset_0">When FEAT_AA32 is implemented:</span>  
<div id="aarch64_mvfr2_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa1a?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa1a" />

</div>

<span id="field_aarch64_mvfr2_el1_fieldset_0_reserved">Bits \[63:8\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_mvfr2_el1_fieldset_0_fpmisc">FPMisc, bits \[7:4\]</span>  
Indicates whether the floating-point implementation provides support for miscellaneous VFP features.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **FPMisc** | **Meaning**                                                                         |
|------------|-------------------------------------------------------------------------------------|
| `'0000'`   | Not implemented, or no support for miscellaneous features.                          |
| `'0001'`   | Support for Floating-point selection.                                               |
| `'0010'`   | As `'0001'`, and Floating-point Conversion to Integer with Directed Rounding modes. |
| `'0011'`   | As `'0010'`, and Floating-point Round to Integer Floating-point.                    |
| `'0100'`   | As `'0011'`, and Floating-point MaxNum and MinNum.                                  |

All other values are reserved.

In Armv8-A, the permitted values are `'0000'` and `'0100'`.

Access to this field is RO.

<span id="field_aarch64_mvfr2_el1_fieldset_0_simdmisc">SIMDMisc, bits \[3:0\]</span>  
Indicates whether the Advanced SIMD implementation provides support for miscellaneous Advanced SIMD features.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SIMDMisc** | **Meaning**                                                        |
|--------------|--------------------------------------------------------------------|
| `'0000'`     | Not implemented, or no support for miscellaneous features.         |
| `'0001'`     | Floating-point Conversion to Integer with Directed Rounding modes. |
| `'0010'`     | As `'0001'`, and Floating-point Round to Integer Floating-point.   |
| `'0011'`     | As `'0010'`, and Floating-point MaxNum and MinNum.                 |

All other values are reserved.

In Armv8-A, the permitted values are `'0000'` and `'0011'`.

Access to this field is RO.

<!-- -->

<span id="fieldset_aarch64_mvfr2_el1_fieldset_1">Otherwise:</span>  
<div id="aarch64_mvfr2_el1_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b102?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b102" />

</div>

<span id="field_aarch64_mvfr2_el1_fieldset_1_reserved">Bits \[63:0\]</span>  
Reserved, <span class="small">UNKNOWN</span>.

###### Accessing MVFR2_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, MVFR2_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0000'` | `'0011'` | `'010'` |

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
            X{64}(t) = DirectReadMVFR2_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadMVFR2_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadMVFR2_EL1();
    end;
