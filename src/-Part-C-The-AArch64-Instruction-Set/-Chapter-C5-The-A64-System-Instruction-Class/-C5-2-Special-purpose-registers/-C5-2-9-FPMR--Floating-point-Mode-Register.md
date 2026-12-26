##### ​C5.2.9
FPMR, Floating-point Mode Register

##### C5.2.9 FPMR, Floating-point Mode Register

The FPMR characteristics are:

Purpose  
Controls behaviors of the FP8 instructions.

<!-- -->

Configuration  
This register is present only when FEAT_FPMR is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to FPMR are <span class="small">UNDEFINED</span>.

On entry to or exit from Streaming SVE mode, FPMR is set to 0.

This register is a Special-purpose register.

<!-- -->

Attributes  
FPMR is a 64-bit register.

###### Field descriptions

<div id="aarch64_fpmr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a497?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a497" />

</div>

<span id="field_aarch64_fpmr_fieldset_0_reserved">Bits \[63:38\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_fpmr_fieldset_0_lscale2">LSCALE2, bits \[37:32\]</span>  
Downscaling value for instructions that convert the second FP8 input data stream to other floating-point formats.

This value is an unsigned integer that is subtracted from the result exponent.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_fpmr_fieldset_0_nscale">NSCALE, bits \[31:24\]</span>  
Scaling value for instructions that convert other floating-point formats to an FP8 format.

This value is a signed integer that is added to the operand exponent.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_AArch64_FPMR_fieldset_0_Reserved">Bit \[23\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_fpmr_fieldset_0_lscale">LSCALE, bits \[22:16\]</span>  
Downscaling value.

This value is an unsigned integer that is subtracted from:

- The product or the sum-of-products exponent, for multiplication instructions with FP8 operands.

- The result exponent, for instructions that convert the first FP8 input data stream to other floating-point formats.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_fpmr_fieldset_0_osc">OSC, bit \[15\]</span>  
Overflow saturation for FP8 convert instructions. Specifies the result when a floating-point Overflow exception is detected.

| **OSC** | **Meaning**                         |
|---------|-------------------------------------|
| `'0'`   | Infinity or NaN is generated.       |
| `'1'`   | Maximum normal number is generated. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_fpmr_fieldset_0_osm">OSM, bit \[14\]</span>  
Overflow saturation for FP8 multiplication instructions. Specifies the result when a floating-point Overflow exception is detected.

| **OSM** | **Meaning**                         |
|---------|-------------------------------------|
| `'0'`   | Infinity is generated.              |
| `'1'`   | Maximum normal number is generated. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

Bits \[13:9\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_fpmr_fieldset_0_f8d">F8D, bits \[8:6\]</span>  
Destination result format for instructions that convert other floating-point values to an FP8 format.

| **F8D** | **Meaning**       |
|---------|-------------------|
| `'000'` | OFP8 E5M2 format. |
| `'001'` | OFP8 E4M3 format. |

All other values are reserved.

Reserved values identify an unsupported format and behave as described in <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-19-Reserved-values-in-System-and-memory-mapped-registers-and-translation-table-entries?lang=en#cegfjdfd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-19-Reserved-values-in-System-and-memory-mapped-registers-and-translation-table-entries?lang=en#cegfjdfd">Reserved values in System and memory-mapped registers and translation table entries</a>.

Additionally, FP8 instructions are permitted to set an FP8 result with an unsupported format to `0xFF` and signal an Invalid Operation floating-point exception.

It is software’s responsibility to check that a format value is supported in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-84-ID-AA64FPFR0-EL1--AArch64-Floating-point-Feature-Register-0?lang=en#reg_aarch64_id_aa64fpfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-84-ID-AA64FPFR0-EL1--AArch64-Floating-point-Feature-Register-0?lang=en#reg_aarch64_id_aa64fpfr0_el1">ID_AA64FPFR0_EL1</a>\[7:0\], before writing it to this field.

For more information about the FP8 formats, see the *OCP 8-bit Floating Point Specification (OFP8)*.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_fpmr_fieldset_0_f8s2">F8S2, bits \[5:3\]</span>  
Second FP8 input data stream format for multiplication instructions with FP8 operands, and the corresponding instructions that convert an FP8 format to other floating-point formats.

| **F8S2** | **Meaning**       |
|----------|-------------------|
| `'000'`  | OFP8 E5M2 format. |
| `'001'`  | OFP8 E4M3 format. |

All other values are reserved.

Reserved values identify an unsupported format and behave as described in <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-19-Reserved-values-in-System-and-memory-mapped-registers-and-translation-table-entries?lang=en#cegfjdfd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-19-Reserved-values-in-System-and-memory-mapped-registers-and-translation-table-entries?lang=en#cegfjdfd">Reserved values in System and memory-mapped registers and translation table entries</a>.

Additionally FP8 instructions are permitted to treat FP8 input values with an unsupported format as a signaling NaN.

It is software’s responsibility to check that a format value is supported in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-84-ID-AA64FPFR0-EL1--AArch64-Floating-point-Feature-Register-0?lang=en#reg_aarch64_id_aa64fpfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-84-ID-AA64FPFR0-EL1--AArch64-Floating-point-Feature-Register-0?lang=en#reg_aarch64_id_aa64fpfr0_el1">ID_AA64FPFR0_EL1</a>\[7:0\], before writing it to this field.

For more information about the FP8 formats, see the *OCP 8-bit Floating Point Specification (OFP8)*.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_fpmr_fieldset_0_f8s1">F8S1, bits \[2:0\]</span>  
First FP8 input data stream format for multiplication instructions with FP8 operands, and the corresponding instructions that convert an FP8 format to other floating-point formats.

| **F8S1** | **Meaning**       |
|----------|-------------------|
| `'000'`  | OFP8 E5M2 format. |
| `'001'`  | OFP8 E4M3 format. |

All other values are reserved.

Reserved values identify an unsupported format and behave as described in <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-19-Reserved-values-in-System-and-memory-mapped-registers-and-translation-table-entries?lang=en#cegfjdfd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-2-AArch64-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-2-19-Reserved-values-in-System-and-memory-mapped-registers-and-translation-table-entries?lang=en#cegfjdfd">Reserved values in System and memory-mapped registers and translation table entries</a>.

Additionally FP8 instructions are permitted to treat FP8 input values with an unsupported format as a signaling NaN.

It is software’s responsibility to check that a format value is supported in ID_AA64FPFR0_EL1\[7:0\], before writing it to this field.

For more information about the FP8 formats, see the *OCP 8-bit Floating Point Specification (OFP8)*.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing FPMR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, FPMR`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'0100'` | `'0100'` | `'010'` |

    if !(IsFeatureImplemented(FEAT_FPMR) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && SCR_EL3().EnFPM == '0' then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && CPTR_EL3().TFP == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if EffectivelyAtEL0NotInHost() && SCTLR_EL1().EnFPM == '0' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EffectivelyAtEL0InHost() && SCTLR_EL2().EnFPM == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && (!IsHCRXEL2Enabled() || HCRX_EL2().EnFPM == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().EnFPM == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif EffectivelyAtEL0NotInHost() && CPACR_EL1().FPEN != '11' then
            if EL2Enabled() && EffectiveTGEforEL0Traps() == '1' then
                AArch64_SystemAccessTrap(EL2, 0x00);
            else
                AArch64_SystemAccessTrap(EL1, 0x07);
            end;
        elsif EffectivelyAtEL0InHost() && CPTR_EL2().FPEN != '11' then
            AArch64_SystemAccessTrap(EL2, 0x07);
        elsif ELIsInHost(EL2) && CPTR_EL2().FPEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x07);
        elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().TFP == '1' then
            AArch64_SystemAccessTrap(EL2, 0x07);
        elsif HaveEL(EL3) && CPTR_EL3().TFP == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x07);
            end;
        else
            X{64}(t) = DirectReadFPMR();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && !ELIsInHost(EL0) && (!IsHCRXEL2Enabled() || HCRX_EL2().EnFPM == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().EnFPM == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif CPACR_EL1().FPEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL1, 0x07);
        elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().TFP == '1' then
            AArch64_SystemAccessTrap(EL2, 0x07);
        elsif ELIsInHost(EL2) && CPTR_EL2().FPEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x07);
        elsif HaveEL(EL3) && CPTR_EL3().TFP == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x07);
            end;
        else
            X{64}(t) = DirectReadFPMR();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().EnFPM == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif !ELIsInHost(EL2) && CPTR_EL2().TFP == '1' then
            AArch64_SystemAccessTrap(EL2, 0x07);
        elsif ELIsInHost(EL2) && CPTR_EL2().FPEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x07);
        elsif HaveEL(EL3) && CPTR_EL3().TFP == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x07);
            end;
        else
            X{64}(t) = DirectReadFPMR();
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TFP == '1' then
            AArch64_SystemAccessTrap(EL3, 0x07);
        else
            X{64}(t) = DirectReadFPMR();
        end;
    end;

###### `MSR FPMR, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'0100'` | `'0100'` | `'010'` |

    if !(IsFeatureImplemented(FEAT_FPMR) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && SCR_EL3().EnFPM == '0' then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && CPTR_EL3().TFP == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if EffectivelyAtEL0NotInHost() && SCTLR_EL1().EnFPM == '0' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EffectivelyAtEL0InHost() && SCTLR_EL2().EnFPM == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && (!IsHCRXEL2Enabled() || HCRX_EL2().EnFPM == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().EnFPM == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif EffectivelyAtEL0NotInHost() && CPACR_EL1().FPEN != '11' then
            if EL2Enabled() && EffectiveTGEforEL0Traps() == '1' then
                AArch64_SystemAccessTrap(EL2, 0x00);
            else
                AArch64_SystemAccessTrap(EL1, 0x07);
            end;
        elsif EffectivelyAtEL0InHost() && CPTR_EL2().FPEN != '11' then
            AArch64_SystemAccessTrap(EL2, 0x07);
        elsif ELIsInHost(EL2) && CPTR_EL2().FPEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x07);
        elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().TFP == '1' then
            AArch64_SystemAccessTrap(EL2, 0x07);
        elsif HaveEL(EL3) && CPTR_EL3().TFP == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x07);
            end;
        else
            DirectWriteFPMR(X{64}(t));
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && !ELIsInHost(EL0) && (!IsHCRXEL2Enabled() || HCRX_EL2().EnFPM == '0') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().EnFPM == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif CPACR_EL1().FPEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL1, 0x07);
        elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().TFP == '1' then
            AArch64_SystemAccessTrap(EL2, 0x07);
        elsif ELIsInHost(EL2) && CPTR_EL2().FPEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x07);
        elsif HaveEL(EL3) && CPTR_EL3().TFP == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x07);
            end;
        else
            DirectWriteFPMR(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().EnFPM == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif !ELIsInHost(EL2) && CPTR_EL2().TFP == '1' then
            AArch64_SystemAccessTrap(EL2, 0x07);
        elsif ELIsInHost(EL2) && CPTR_EL2().FPEN IN {'x0'} then
            AArch64_SystemAccessTrap(EL2, 0x07);
        elsif HaveEL(EL3) && CPTR_EL3().TFP == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x07);
            end;
        else
            DirectWriteFPMR(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        if CPTR_EL3().TFP == '1' then
            AArch64_SystemAccessTrap(EL3, 0x07);
        else
            DirectWriteFPMR(X{64}(t));
        end;
    end;
