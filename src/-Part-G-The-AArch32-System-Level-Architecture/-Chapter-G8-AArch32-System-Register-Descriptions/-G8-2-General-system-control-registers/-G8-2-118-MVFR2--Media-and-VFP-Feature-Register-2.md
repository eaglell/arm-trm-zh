##### ​G8.2.118
MVFR2, Media and VFP Feature Register 2

##### G8.2.118 MVFR2, Media and VFP Feature Register 2

The MVFR2 characteristics are:

Purpose  
Describes the features provided by the AArch32 Advanced SIMD and floating-point implementation.

Must be interpreted with <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-116-MVFR0--Media-and-VFP-Feature-Register-0?lang=en#reg_aarch32_mvfr0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-116-MVFR0--Media-and-VFP-Feature-Register-0?lang=en#reg_aarch32_mvfr0">MVFR0</a> and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-117-MVFR1--Media-and-VFP-Feature-Register-1?lang=en#reg_aarch32_mvfr1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-117-MVFR1--Media-and-VFP-Feature-Register-1?lang=en#reg_aarch32_mvfr1">MVFR1</a>.

For general information about the interpretation of the ID registers see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-3-Principles-of-the-ID-scheme-for-fields-in-ID-registers?lang=en#chdidagf">‘Principles of the ID scheme for fields in ID registers’</a>.

<!-- -->

Configuration  
AArch32 System register MVFR2 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-142-MVFR2-EL1--AArch32-Media-and-VFP-Feature-Register-2?lang=en#reg_aarch64_mvfr2_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-142-MVFR2-EL1--AArch32-Media-and-VFP-Feature-Register-2?lang=en#reg_aarch64_mvfr2_el1">MVFR2_EL1[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to MVFR2 are <span class="small">UNDEFINED</span>.

Implemented only if the implementation includes Advanced SIMD and floating-point instructions.

<!-- -->

Attributes  
MVFR2 is a 32-bit register.

###### Field descriptions

<div id="aarch32_mvfr2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8abf7?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8abf7" />

</div>

<span id="field_aarch32_mvfr2_fieldset_0_reserved">Bits \[31:8\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_mvfr2_fieldset_0_fpmisc">FPMisc, bits \[7:4\]</span>  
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

In Armv8, the permitted values are `'0000'` and `'0100'`.

Access to this field is RO.

<!-- -->

<span id="field_aarch32_mvfr2_fieldset_0_simdmisc">SIMDMisc, bits \[3:0\]</span>  
Indicates whether the Advanced SIMD implementation provides support for miscellaneous Advanced SIMD features.

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **SIMDMisc** | **Meaning**                                                        |
|--------------|--------------------------------------------------------------------|
| `'0000'`     | Not implemented, or no support for miscellaneous features.         |
| `'0001'`     | Floating-point Conversion to Integer with Directed Rounding modes. |
| `'0010'`     | As `'0001'`, and Floating-point Round to Integer Floating-point.   |
| `'0011'`     | As `'0010'`, and Floating-point MaxNum and MinNum.                 |

All other values are reserved.

In Armv8, the permitted values are `'0000'` and `'0011'`.

Access to this field is RO.

###### Accessing MVFR2

Accesses to this register use the following encodings in the System register encoding space:

###### `VMRS{<c>}{<q>} <Rt>, <spec_reg>`

| **reg**  |
|----------|
| `'0101'` |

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
            R(t) = DirectReadMVFR2();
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
            R(t) = DirectReadMVFR2();
        end;
    elsif PSTATE.EL == EL3 then
        if CPACR().cp10 == '00' then
            Undefined();
        else
            R(t) = DirectReadMVFR2();
        end;
    end;
