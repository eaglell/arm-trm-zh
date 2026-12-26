##### ​G8.2.55
FPSCR, Floating-Point Status and Control Register

##### G8.2.55 FPSCR, Floating-Point Status and Control Register

The FPSCR characteristics are:

Purpose  
Provides floating-point system status information and control.

<!-- -->

Configuration  
AArch32 System register FPSCR bits \[31:27\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR[31:27]</a>.

AArch32 System register FPSCR bit \[7\] is architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR[7]</a>.

AArch32 System register FPSCR bits \[4:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR[4:0]</a>.

AArch32 System register FPSCR bits \[26:15\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR[26:15]</a>.

AArch32 System register FPSCR bits \[12:8\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR[12:8]</a>.

This register is present only when FEAT_AA32 is implemented. Otherwise, direct accesses to FPSCR are <span class="small">UNDEFINED</span>.

It is <span class="small">IMPLEMENTATION DEFINED</span> whether the Len and Stride fields can be programmed to nonzero values, which will cause some AArch32 floating-point instruction encodings to be <span class="small">UNDEFINED</span>, or whether these fields are RAZ.

Implemented only if the implementation includes the Advanced SIMD and floating-point functionality.

<!-- -->

Attributes  
FPSCR is a 32-bit register.

###### Field descriptions

<div id="aarch32_fpscr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b61?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b61" />

</div>

<span id="field_aarch32_fpscr_fieldset_0_n">N, bit \[31\]</span>  
Negative condition flag. This is updated by floating-point comparison operations.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_fpscr_fieldset_0_z">Z, bit \[30\]</span>  
Zero condition flag. This is updated by floating-point comparison operations.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_fpscr_fieldset_0_c">C, bit \[29\]</span>  
Carry condition flag. This is updated by floating-point comparison operations.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_fpscr_fieldset_0_v">V, bit \[28\]</span>  
Overflow condition flag. This is updated by floating-point comparison operations.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_fpscr_fieldset_0_qc">QC, bit \[27\]</span>  
Cumulative saturation bit, Advanced SIMD only. This bit is set to 1 to indicate that an Advanced SIMD integer operation has saturated since 0 was last written to this bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_fpscr_fieldset_0_ahp">AHP, bit \[26\]</span>  
Alternative half-precision control bit:

| **AHP** | **Meaning**                                 |
|---------|---------------------------------------------|
| `'0'`   | IEEE half-precision format selected.        |
| `'1'`   | Alternative half-precision format selected. |

This bit is used only for conversions between half-precision floating-point and other floating-point formats.

The data-processing instructions added as part of the <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_fp16" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_fp16">FEAT_FP16</a> extension always use the IEEE half-precision format, and ignore the value of this bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_fpscr_fieldset_0_dn">DN, bit \[25\]</span>  
Default NaN control bit:

| **DN** | **Meaning**                                                                 |
|--------|-----------------------------------------------------------------------------|
| `'0'`  | NaN operands propagate through to the output of a floating-point operation. |
| `'1'`  | Any operation involving one or more NaNs returns the default NaN.           |

The value of this bit controls only scalar floating-point arithmetic. Advanced SIMD arithmetic always uses the default NaN setting, regardless of the value of the DN bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_fpscr_fieldset_0_fz">FZ, bit \[24\]</span>  
Flush-to-zero control bit:

| **FZ** | **Meaning**                                                                                                  |
|--------|--------------------------------------------------------------------------------------------------------------|
| `'0'`  | Flush-to-zero disabled. Behavior of the floating-point system is fully compliant with the IEEE 754 standard. |
| `'1'`  | Flush-to-zero enabled.                                                                                       |

The value of this bit controls only scalar floating-point arithmetic. Advanced SIMD arithmetic always uses flush-to-zero, regardless of the value of the FZ bit.

This bit has no effect on half-precision calculations.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_fpscr_fieldset_0_rmode">RMode, bits \[23:22\]</span>  
Rounding Mode control field. The encoding of this field is:

| **RMode** | **Meaning**                             |
|-----------|-----------------------------------------|
| `'00'`    | Round to Nearest (RN) mode.             |
| `'01'`    | Round towards Plus Infinity (RP) mode.  |
| `'10'`    | Round towards Minus Infinity (RM) mode. |
| `'11'`    | Round towards Zero (RZ) mode.           |

The specified rounding mode is used by almost all scalar floating-point instructions. Advanced SIMD arithmetic always uses the Round to Nearest setting, regardless of the value of the RMode bits.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_fpscr_fieldset_0_stride">Stride, bits \[21:20\]</span>  
If this field is RW and is set to a value other than zero, some floating-point instruction encodings are <span class="small">UNDEFINED</span>. The instruction pseudocode identifies these instructions.

Arm strongly recommends that software never sets this field to a value other than zero.

The value of this field is ignored when processing Advanced SIMD instructions.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When an implementation implements FPSCR.{Stride, Len} as RAZ, access to this field is RAZ/WI.

<!-- -->

<span id="fieldset_aarch32_fpscr_fieldset_0_fz16">FZ16, bit \[19\]</span>  
<span id="field_aarch32_fpscr_fieldset_0_fz16_fz16">When FEAT_FP16 is implemented:</span>  
Flush-to-zero control bit on half-precision data-processing instructions:

| **FZ16** | **Meaning**                                                                                                  |
|----------|--------------------------------------------------------------------------------------------------------------|
| `'0'`    | Flush-to-zero disabled. Behavior of the floating-point system is fully compliant with the IEEE 754 standard. |
| `'1'`    | Flush-to-zero enabled.                                                                                       |

The value of this bit applies to both scalar and Advanced SIMD floating-point half-precision calculations.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_fpscr_fieldset_0_fz16_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_fpscr_fieldset_0_len">Len, bits \[18:16\]</span>  
If this field is RW and is set to a value other than zero, some floating-point instruction encodings are <span class="small">UNDEFINED</span>. The instruction pseudocode identifies these instructions.

Arm strongly recommends that software never sets this field to a value other than zero.

The value of this field is ignored when processing Advanced SIMD instructions.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When an implementation implements FPSCR.{Stride, Len} as RAZ, access to this field is RAZ/WI.

<!-- -->

<span id="field_aarch32_fpscr_fieldset_0_ide">IDE, bit \[15\]</span>  
Input Denormal floating-point exception trap enable.

| **IDE** | **Meaning**                                                                                                      |
|---------|------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Untrapped exception handling selected. If the floating-point exception occurs, the IDC bit is set to 1.          |
| `'1'`   | Trapped exception handling selected. If the floating-point exception occurs, the PE does not update the IDC bit. |

When this bit is RW, it applies only to floating-point operations. Advanced SIMD operations always use untrapped floating-point exception handling in AArch32 state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When an implementation does not implement trapping of Input Denormal floating-point exceptions, access to this field is RAZ/WI.

<!-- -->

<span id="field_aarch32_fpscr_fieldset_0_reserved">Bits \[14:13\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_fpscr_fieldset_0_ixe">IXE, bit \[12\]</span>  
Inexact floating-point exception trap enable.

| **IXE** | **Meaning**                                                                                                      |
|---------|------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Untrapped exception handling selected. If the floating-point exception occurs, the IXC bit is set to 1.          |
| `'1'`   | Trapped exception handling selected. If the floating-point exception occurs, the PE does not update the IXC bit. |

When this bit is RW, it applies only to floating-point operations. Advanced SIMD operations always use untrapped floating-point exception handling in AArch32 state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When an implementation does not implement trapping of Inexact floating-point exceptions, access to this field is RAZ/WI.

<!-- -->

<span id="field_aarch32_fpscr_fieldset_0_ufe">UFE, bit \[11\]</span>  
Underflow floating-point exception trap enable.

| **UFE** | **Meaning**                                                                                                                                       |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Untrapped exception handling selected. If the floating-point exception occurs, the UFC bit is set to 1.                                           |
| `'1'`   | Trapped exception handling selected. If the floating-point exception occurs and flush-to-zero is not enabled, the PE does not update the UFC bit. |

When this bit is RW, it applies only to floating-point operations. Advanced SIMD operations always use untrapped floating-point exception handling in AArch32 state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When an implementation does not implement trapping of Underflow floating-point exceptions, access to this field is RAZ/WI.

<!-- -->

<span id="field_aarch32_fpscr_fieldset_0_ofe">OFE, bit \[10\]</span>  
Overflow floating-point exception trap enable.

| **OFE** | **Meaning**                                                                                                      |
|---------|------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Untrapped exception handling selected. If the floating-point exception occurs, the OFC bit is set to 1.          |
| `'1'`   | Trapped exception handling selected. If the floating-point exception occurs, the PE does not update the OFC bit. |

When this bit is RW, it applies only to floating-point operations. Advanced SIMD operations always use untrapped floating-point exception handling in AArch32 state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When an implementation does not implement trapping of Overflow floating-point exceptions, access to this field is RAZ/WI.

<!-- -->

<span id="field_aarch32_fpscr_fieldset_0_dze">DZE, bit \[9\]</span>  
Divide by Zero floating-point exception trap enable.

| **DZE** | **Meaning**                                                                                                      |
|---------|------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Untrapped exception handling selected. If the floating-point exception occurs, the DZC bit is set to 1.          |
| `'1'`   | Trapped exception handling selected. If the floating-point exception occurs, the PE does not update the DZC bit. |

When this bit is RW, it applies only to floating-point operations. Advanced SIMD operations always use untrapped floating-point exception handling in AArch32 state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When an implementation does not implement trapping of Divide by Zero floating-point exceptions, access to this field is RAZ/WI.

<!-- -->

<span id="field_aarch32_fpscr_fieldset_0_ioe">IOE, bit \[8\]</span>  
Invalid Operation floating-point exception trap enable.

| **IOE** | **Meaning**                                                                                                      |
|---------|------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Untrapped exception handling selected. If the floating-point exception occurs, the IOC bit is set to 1.          |
| `'1'`   | Trapped exception handling selected. If the floating-point exception occurs, the PE does not update the IOC bit. |

When this bit is RW, it applies only to floating-point operations. Advanced SIMD operations always use untrapped floating-point exception handling in AArch32 state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When an implementation does not implement trapping of Invalid Operation floating-point exceptions, access to this field is RAZ/WI.

<!-- -->

<span id="field_aarch32_fpscr_fieldset_0_idc">IDC, bit \[7\]</span>  
Input Denormal cumulative floating-point exception bit. This bit is set to 1 to indicate that the Input Denormal floating-point exception has occurred since 0 was last written to this bit.

How VFP instructions update this bit depends on the value of the IDE bit.

Advanced SIMD instructions set this bit if the Input Denormal floating-point exception occurs in one or more of the floating-point calculations performed by the instruction, regardless of the value of the IDE bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_AArch32_FPSCR_fieldset_0_Reserved">Bits \[6:5\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_fpscr_fieldset_0_ixc">IXC, bit \[4\]</span>  
Inexact cumulative floating-point exception bit. This bit is set to 1 to indicate that the Inexact floating-point exception has occurred since 0 was last written to this bit.

How VFP instructions update this bit depends on the value of the IXE bit.

Advanced SIMD instructions set this bit if the Inexact floating-point exception occurs in one or more of the floating-point calculations performed by the instruction, regardless of the value of the IXE bit.

Flush-to-zero has different criteria for the Inexact floating-point exception to occur. For more information, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij">‘Flush-to-zero’</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_fpscr_fieldset_0_ufc">UFC, bit \[3\]</span>  
Underflow cumulative floating-point exception bit. This bit is set to 1 to indicate that the Underflow floating-point exception has occurred since 0 was last written to this bit.

How VFP instructions update this bit depends on the value of the UFE bit.

Advanced SIMD instructions set this bit if the Underflow floating-point exception occurs in one or more of the floating-point calculations performed by the instruction, if FPSCR.UFE is 0 or if flush-to-zero is enabled.

Flush-to-zero has different criteria for the Underflow floating-point exception to occur. For more information, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij">‘Flush-to-zero’</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_fpscr_fieldset_0_ofc">OFC, bit \[2\]</span>  
Overflow cumulative floating-point exception bit. This bit is set to 1 to indicate that the Overflow floating-point exception has occurred since 0 was last written to this bit.

How VFP instructions update this bit depends on the value of the OFE bit.

Advanced SIMD instructions set this bit if the Overflow floating-point exception occurs in one or more of the floating-point calculations performed by the instruction, regardless of the value of the OFE bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_fpscr_fieldset_0_dzc">DZC, bit \[1\]</span>  
Divide by Zero cumulative floating-point exception bit. This bit is set to 1 to indicate that the Divide by Zero floating-point exception has occurred since 0 was last written to this bit.

How VFP instructions update this bit depends on the value of the DZE bit.

Advanced SIMD instructions set this bit if the Divide by Zero floating-point exception occurs in one or more of the floating-point calculations performed by the instruction, regardless of the value of the DZE bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_fpscr_fieldset_0_ioc">IOC, bit \[0\]</span>  
Invalid Operation cumulative floating-point exception bit. This bit is set to 1 to indicate that the Invalid Operation floating-point exception has occurred since 0 was last written to this bit.

How VFP instructions update this bit depends on the value of the IOE bit.

Advanced SIMD instructions set this bit if the Invalid Operation floating-point exception occurs in one or more of the floating-point calculations performed by the instruction, regardless of the value of the IOE bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing FPSCR

Accesses to this register use the following encodings in the System register encoding space:

###### `VMRS{<c>}{<q>} <Rt>, <spec_reg>`

| **reg**  |
|----------|
| `'0001'` |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && CPTR_EL3().TFP == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && EffectivelyAtEL0NotInHost() && CPACR_EL1().FPEN != '11' then
            if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && EffectiveTGEforEL0Traps() == '1' then
                AArch64_AArch32SystemAccessTrap(EL2, 0x00);
            else
                AArch64_AArch32SystemAccessTrap(EL1, 0x07);
            end;
        elsif IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && ((IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SCR().NS == '1' && NSACR().cp10 == '0') || CPACR().cp10 IN {'0x'}) then
            Undefined();
        elsif IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && EffectivelyAtEL0InHost() && CPTR_EL2().FPEN != '11' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x07);
        elsif IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && ELIsInHost(EL2) && CPTR_EL2().FPEN IN {'x0'} then
            AArch64_AArch32SystemAccessTrap(EL2, 0x07);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && !ELIsInHost(EL2) && CPTR_EL2().TFP == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x07);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && ((IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SCR().NS == '1' && NSACR().cp10 == '0') || HCPTR().TCP10 == '1') then
            AArch32_TakeHypTrapException(0x08);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && CPTR_EL3().TFP == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x07);
            end;
        else
            R(t) = DirectReadFPSCR();
        end;
    elsif PSTATE.EL == EL1 then
        if (IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SCR().NS == '1' && NSACR().cp10 == '0') || CPACR().cp10 == '00' then
            Undefined();
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && !ELIsInHost(EL2) && CPTR_EL2().TFP == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x07);
        elsif ELIsInHost(EL2) && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && CPTR_EL2().FPEN IN {'x0'} then
            AArch64_AArch32SystemAccessTrap(EL2, 0x07);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && ((IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SCR().NS == '1' && NSACR().cp10 == '0') || HCPTR().TCP10 == '1') then
            AArch32_TakeHypTrapException(0x08);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && CPTR_EL3().TFP == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x07);
            end;
        else
            R(t) = DirectReadFPSCR();
        end;
    elsif PSTATE.EL == EL2 then
        if EL2Enabled() && ((IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SCR().NS == '1' && NSACR().cp10 == '0') || HCPTR().TCP10 == '1') then
            AArch32_TakeHypTrapException(0x00);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && CPTR_EL3().TFP == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x07);
            end;
        else
            R(t) = DirectReadFPSCR();
        end;
    elsif PSTATE.EL == EL3 then
        if CPACR().cp10 == '00' then
            Undefined();
        else
            R(t) = DirectReadFPSCR();
        end;
    end;

###### `VMSR{<c>}{<q>} <spec_reg>, <Rt>`

| **reg**  |
|----------|
| `'0001'` |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && CPTR_EL3().TFP == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && EffectivelyAtEL0NotInHost() && CPACR_EL1().FPEN != '11' then
            if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && EffectiveTGEforEL0Traps() == '1' then
                AArch64_AArch32SystemAccessTrap(EL2, 0x00);
            else
                AArch64_AArch32SystemAccessTrap(EL1, 0x07);
            end;
        elsif IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && ((IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SCR().NS == '1' && NSACR().cp10 == '0') || CPACR().cp10 IN {'0x'}) then
            Undefined();
        elsif IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && EffectivelyAtEL0InHost() && CPTR_EL2().FPEN != '11' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x07);
        elsif IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && ELIsInHost(EL2) && CPTR_EL2().FPEN IN {'x0'} then
            AArch64_AArch32SystemAccessTrap(EL2, 0x07);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && !ELIsInHost(EL2) && CPTR_EL2().TFP == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x07);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && ((IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SCR().NS == '1' && NSACR().cp10 == '0') || HCPTR().TCP10 == '1') then
            AArch32_TakeHypTrapException(0x08);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && CPTR_EL3().TFP == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x07);
            end;
        else
            DirectWriteFPSCR(R(t));
        end;
    elsif PSTATE.EL == EL1 then
        if (IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SCR().NS == '1' && NSACR().cp10 == '0') || CPACR().cp10 == '00' then
            Undefined();
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && !ELIsInHost(EL2) && CPTR_EL2().TFP == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x07);
        elsif ELIsInHost(EL2) && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && CPTR_EL2().FPEN IN {'x0'} then
            AArch64_AArch32SystemAccessTrap(EL2, 0x07);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && ((IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SCR().NS == '1' && NSACR().cp10 == '0') || HCPTR().TCP10 == '1') then
            AArch32_TakeHypTrapException(0x08);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && CPTR_EL3().TFP == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x07);
            end;
        else
            DirectWriteFPSCR(R(t));
        end;
    elsif PSTATE.EL == EL2 then
        if EL2Enabled() && ((IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SCR().NS == '1' && NSACR().cp10 == '0') || HCPTR().TCP10 == '1') then
            AArch32_TakeHypTrapException(0x00);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && CPTR_EL3().TFP == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_AArch32SystemAccessTrap(EL3, 0x07);
            end;
        else
            DirectWriteFPSCR(R(t));
        end;
    elsif PSTATE.EL == EL3 then
        if CPACR().cp10 == '00' then
            Undefined();
        else
            DirectWriteFPSCR(R(t));
        end;
    end;
