##### ​F6.1.64 VCVT
(between floating-point and fixed-point, floating-point)

##### F6.1.64 VCVT (between floating-point and fixed-point, floating-point)

Convert between floating-point and fixed-point converts a value in a register from floating-point to fixed-point, or from fixed-point to floating-point. Software can specify the fixed-point value as either signed or unsigned.

The fixed-point value can be 16-bit or 32-bit. Conversions from fixed-point values take their operand from the low-order bits of the source register and ignore any remaining bits. Signed conversions to fixed-point values sign-extend the result value to the destination register width. Unsigned conversions to fixed-point values zero-extend the result value to the destination register width.

The floating-point to fixed-point operation uses the Round towards Zero rounding mode. The fixed-point to floating-point operation uses the Round to Nearest rounding mode.

Depending on settings in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr">CPACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr">NSACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-54-FPEXC--Floating-Point-Exception-Control-register?lang=en#reg_aarch32_fpexc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-54-FPEXC--Floating-Point-Exception-Control-register?lang=en#reg_aarch32_fpexc">FPEXC</a> registers, and the Security state and PE mode in which the instruction is executed, an attempt to execute the instruction might be <span class="small">UNDEFINED</span>, or trapped to Hyp mode. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff">Enabling Advanced SIMD and floating-point support</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-64-VCVT--between-floating-point-and-fixed-point--floating-point-?lang=en#isa_vcvt_xv_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-64-VCVT--between-floating-point-and-fixed-point--floating-point-?lang=en#isa_vcvt_xv_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-64-VCVT--between-floating-point-and-fixed-point--floating-point-?lang=en#isa_vcvt_xv_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-64-VCVT--between-floating-point-and-fixed-point--floating-point-?lang=en#isa_vcvt_xv_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b9f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b9f" />

</div>

###### Encoding for the Half-precision scalar variant

(FEAT_FP16) Applies when `(op == '0' && sf == '01')`

<div>

    VCVT{<c>}{<q>}.F16.<dt>  <Sdm>, <Sdm>, #<fbits>

</div>

###### Encoding for the Half-precision scalar variant

(FEAT_FP16) Applies when `(op == '1' && sf == '01')`

<div>

    VCVT{<c>}{<q>}.<dt>.F16  <Sdm>, <Sdm>, #<fbits>

</div>

###### Encoding for the Single-precision scalar variant

Applies when `(op == '0' && sf == '10')`

<div>

    VCVT{<c>}{<q>}.F32.<dt>  <Sdm>, <Sdm>, #<fbits>

</div>

###### Encoding for the Single-precision scalar variant

Applies when `(op == '1' && sf == '10')`

<div>

    VCVT{<c>}{<q>}.<dt>.F32  <Sdm>, <Sdm>, #<fbits>

</div>

###### Encoding for the Double-precision scalar variant

Applies when `(op == '0' && sf == '11')`

<div>

    VCVT{<c>}{<q>}.F64.<dt>  <Ddm>, <Ddm>, #<fbits>

</div>

###### Encoding for the Double-precision scalar variant

Applies when `(op == '1' && sf == '11')`

<div>

    VCVT{<c>}{<q>}.<dt>.F64  <Ddm>, <Ddm>, #<fbits>

</div>

###### Decode for all variants of this encoding

<div>

    if sf == ‘00’ || (sf == ‘01’ && !IsFeatureImplemented(FEAT_FP16)) then Undefined(); end;
    if sf == ‘01’ && cond != ‘1110’ then UnpredictableProcedure(); end;
    let to_fixed : boolean = (op == ‘1’);
    let unsigned : boolean = (U == ‘1’);
    let size : integer{} = if sx == ‘0’ then 16 else 32;
    let frac_bits : integer = size - UInt(imm4::i);
    let fp_size : integer = 8 << UInt(sf);
    let d : integer = if sf == ‘11’ then UInt(D::Vd) else UInt(Vd::D);
    if frac_bits < 0 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `frac_bits < 0`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The value in the destination register is <span class="small">UNKNOWN</span>.

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a140?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a140" />

</div>

###### Encoding for the Half-precision scalar variant

(FEAT_FP16) Applies when `(op == '0' && sf == '01')`

<div>

    VCVT{<c>}{<q>}.F16.<dt>  <Sdm>, <Sdm>, #<fbits>

</div>

###### Encoding for the Half-precision scalar variant

(FEAT_FP16) Applies when `(op == '1' && sf == '01')`

<div>

    VCVT{<c>}{<q>}.<dt>.F16  <Sdm>, <Sdm>, #<fbits>

</div>

###### Encoding for the Single-precision scalar variant

Applies when `(op == '0' && sf == '10')`

<div>

    VCVT{<c>}{<q>}.F32.<dt>  <Sdm>, <Sdm>, #<fbits>

</div>

###### Encoding for the Single-precision scalar variant

Applies when `(op == '1' && sf == '10')`

<div>

    VCVT{<c>}{<q>}.<dt>.F32  <Sdm>, <Sdm>, #<fbits>

</div>

###### Encoding for the Double-precision scalar variant

Applies when `(op == '0' && sf == '11')`

<div>

    VCVT{<c>}{<q>}.F64.<dt>  <Ddm>, <Ddm>, #<fbits>

</div>

###### Encoding for the Double-precision scalar variant

Applies when `(op == '1' && sf == '11')`

<div>

    VCVT{<c>}{<q>}.<dt>.F64  <Ddm>, <Ddm>, #<fbits>

</div>

###### Decode for all variants of this encoding

<div>

    if sf == ‘00’ || (sf == ‘01’ && !IsFeatureImplemented(FEAT_FP16)) then Undefined(); end;
    if sf == ‘01’ && InITBlock() then UnpredictableProcedure(); end;
    let to_fixed : boolean = (op == ‘1’);
    let unsigned : boolean = (U == ‘1’);
    let size : integer{} = if sx == ‘0’ then 16 else 32;
    let frac_bits : integer = size - UInt(imm4::i);
    let fp_size : integer = 8 << UInt(sf);
    let d : integer = if sf == ‘11’ then UInt(D::Vd) else UInt(Vd::D);
    if frac_bits < 0 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `frac_bits < 0`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The value in the destination register is <span class="small">UNKNOWN</span>.

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>, and particularly <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-31-CONSTRAINED-UNPREDICTABLE-behavior--T32-and-A32-Advanced-SIMD-and-floating-point-instructions?lang=en#cegdiadd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-31-CONSTRAINED-UNPREDICTABLE-behavior--T32-and-A32-Advanced-SIMD-and-floating-point-instructions?lang=en#cegdiadd">VCVT (between floating-point and fixed-point)</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_vcvt_xv_c__5">​</a> <a href="" id="isa_vcvt_xv_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_vcvt_xv_qw_option">​</a> <a href="" id="isa_vcvt_xv_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<dt\>  
<a href="" id="isa_vcvt_xv_dt_option__2">​</a>

Is the data type for the fixed-point number, encoded in “U:sx”:

| **U** | **sx** | **\<dt\>** |
|-------|--------|------------|
| `0`   | `0`    | `S16`      |
| `0`   | `1`    | `S32`      |
| `1`   | `0`    | `U16`      |
| `1`   | `1`    | `U32`      |

<!-- -->

\<Sdm\>  
<a href="" id="isa_vcvt_xv_vd_d__2">​</a>

Is the 32-bit name of the SIMD&FP destination and source register, encoded in the “Vd:D” field.

<!-- -->

\<fbits\>  
<a href="" id="isa_vcvt_xv_fbits__5">​</a>

The number of fraction bits in the fixed-point number:

- If `<dt>` is `S16` or `U16`, `<fbits>` must be in the range 0-16. (16 - `<fbits>`) is encoded in `[imm4, i]`.
- If `<dt>` is `S32` or `U32`, `<fbits>` must be in the range 1-32. (32 - `<fbits>`) is encoded in `[imm4, i]`.

<!-- -->

\<Ddm\>  
<a href="" id="isa_vcvt_xv_d_vd__2">​</a>

Is the 64-bit name of the SIMD&FP destination and source register, encoded in the “D:Vd” field.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        CheckVFPEnabled(TRUE);
        let fpcr : FPCR_Type = EffectiveFPCR();
        if to_fixed then
            var result : bits(size);
            case fp_size of
                when 16 =>
                    result = FPToFixed{size, 16}(H(d), frac_bits, unsigned, fpcr, FPRounding_ZERO);
                    S(d) = Extend{32}(result, unsigned);
                when 32 =>
                    result = FPToFixed{size, 32}(S(d), frac_bits, unsigned, fpcr, FPRounding_ZERO);
                    S(d) = Extend{32}(result, unsigned);
                when 64 =>
                    result = FPToFixed{size, 64}(D(d), frac_bits, unsigned, fpcr, FPRounding_ZERO);
                    D(d) = Extend{64}(result, unsigned);
            end;
        else
            case fp_size of
                when 16 =>
                    H(d) = FixedToFP{16, size}(S(d)[size-1:0], frac_bits, unsigned, fpcr,
                                               FPRounding_TIEEVEN);
                when 32 =>
                    S(d) = FixedToFP{32, size}(S(d)[size-1:0], frac_bits, unsigned, fpcr,
                                               FPRounding_TIEEVEN);
                when 64 =>
                    D(d) = FixedToFP{64, size}(D(d)[size-1:0], frac_bits, unsigned, fpcr,
                                               FPRounding_TIEEVEN);
            end;
        end;
    end;

</div>
