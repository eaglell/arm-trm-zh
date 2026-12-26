##### ​F6.1.63 VCVT
(between floating-point and fixed-point, Advanced SIMD)

##### F6.1.63 VCVT (between floating-point and fixed-point, Advanced SIMD)

Vector Convert between floating-point and fixed-point converts each element in a vector from floating-point to fixed-point, or from fixed-point to floating-point, and places the results in a second vector.

The vector elements are the same type, and are floating-point numbers or integers. Signed and unsigned integers are distinct.

The floating-point to fixed-point operation uses the Round towards Zero rounding mode. The fixed-point to floating-point operation uses the Round to Nearest rounding mode.

Depending on settings in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr">CPACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr">NSACR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a> registers, and the Security state and PE mode in which the instruction is executed, an attempt to execute the instruction might be <span class="small">UNDEFINED</span>, or trapped to Hyp mode. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff">Enabling Advanced SIMD and floating-point support</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-63-VCVT--between-floating-point-and-fixed-point--Advanced-SIMD-?lang=en#isa_vcvt_xs_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-63-VCVT--between-floating-point-and-fixed-point--Advanced-SIMD-?lang=en#isa_vcvt_xs_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-63-VCVT--between-floating-point-and-fixed-point--Advanced-SIMD-?lang=en#isa_vcvt_xs_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-63-VCVT--between-floating-point-and-fixed-point--Advanced-SIMD-?lang=en#isa_vcvt_xs_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa17?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa17" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VCVT{<c>}{<q>}.<dt1>.<dt2>  <Dd>, <Dm>, #<fbits>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VCVT{<c>}{<q>}.<dt1>.<dt2>  <Qd>, <Qm>, #<fbits>

</div>

###### Decode for all variants of this encoding

<div>

    if imm6 == ‘000xxx’ then See(“Related encodings”); end;
    if op[1] == ‘0’ && !IsFeatureImplemented(FEAT_FP16) then Undefined(); end;
    if op[1] == ‘0’ && imm6 == ‘10xxxx’ then Undefined(); end;
    if imm6 == ‘0xxxxx’ then Undefined(); end;
    if Q == ‘1’ && (Vd[0] == ‘1’ || Vm[0] == ‘1’) then Undefined(); end;
    let to_fixed : boolean = (op[0] == ‘1’);
    let frac_bits : integer = 64 - UInt(imm6);
    let unsigned : boolean = (U == ‘1’);
    let esize : integer{} = 16 << UInt(op[1]);
    let elements : integer = 64 DIV esize;
    let d : integer = UInt(D::Vd);
    let m : integer = UInt(M::Vm);
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a5f1?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a5f1" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VCVT{<c>}{<q>}.<dt1>.<dt2>  <Dd>, <Dm>, #<fbits>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VCVT{<c>}{<q>}.<dt1>.<dt2>  <Qd>, <Qm>, #<fbits>

</div>

###### Decode for all variants of this encoding

<div>

    if imm6 == ‘000xxx’ then See(“Related encodings”); end;
    if op[1] == ‘0’ && !IsFeatureImplemented(FEAT_FP16) then Undefined(); end;
    if op[1] == ‘0’ && imm6 == ‘10xxxx’ then Undefined(); end;
    if imm6 == ‘0xxxxx’ then Undefined(); end;
    if Q == ‘1’ && (Vd[0] == ‘1’ || Vm[0] == ‘1’) then Undefined(); end;
    let to_fixed : boolean = (op[0] == ‘1’);
    let frac_bits : integer = 64 - UInt(imm6);
    let unsigned : boolean = (U == ‘1’);
    let esize : integer{} = 16 << UInt(op[1]);
    let elements : integer = 64 DIV esize;
    let d : integer = UInt(D::Vd);
    let m : integer = UInt(M::Vm);
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

Related encodings: See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-10-Advanced-SIMD-shifts-and-immediate-generation?lang=en#t32_encoding_index_simd_1r_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-10-Advanced-SIMD-shifts-and-immediate-generation?lang=en#t32_encoding_index_simd_1r_imm">Advanced SIMD one register and modified immediate</a> for the T32 instruction set, or <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-22-Advanced-SIMD-shifts-and-immediate-generation?lang=en#a32_encoding_index_simd1reg_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-22-Advanced-SIMD-shifts-and-immediate-generation?lang=en#a32_encoding_index_simd1reg_imm">Advanced SIMD one register and modified immediate</a> for the A32 instruction set.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_vcvt_xs_al_option__3">​</a>

For the “A1” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>. This encoding must be unconditional.

<a href="" id="isa_vcvt_xs_al_option__6">​</a>

For the “T1” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_vcvt_xs_qw_option">​</a> <a href="" id="isa_vcvt_xs_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<dt1\>  
<a href="" id="isa_vcvt_xs_dt1_option__2">​</a>

Is the data type for the elements of the destination vector, encoded in “op:U”:

| **op** | **U** | **\<dt1\>** |
|--------|-------|-------------|
| `00`   | `x`   | `F16`       |
| `01`   | `0`   | `S16`       |
| `01`   | `1`   | `U16`       |
| `10`   | `x`   | `F32`       |
| `11`   | `0`   | `S32`       |
| `11`   | `1`   | `U32`       |

<!-- -->

\<dt2\>  
<a href="" id="isa_vcvt_xs_dt2_option__3">​</a>

Is the data type for the elements of the source vector, encoded in “op:U”:

| **op** | **U** | **\<dt2\>** |
|--------|-------|-------------|
| `00`   | `0`   | `S16`       |
| `00`   | `1`   | `U16`       |
| `01`   | `x`   | `F16`       |
| `10`   | `0`   | `S32`       |
| `10`   | `1`   | `U32`       |
| `11`   | `x`   | `F32`       |

<!-- -->

\<Dd\>  
<a href="" id="isa_vcvt_xs_d_vd">​</a>

Is the 64-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field.

<!-- -->

\<Dm\>  
<a href="" id="isa_vcvt_xs_m_vm__2">​</a>

Is the 64-bit name of the SIMD&FP source register, encoded in the “M:Vm” field.

<!-- -->

\<fbits\>  
<a href="" id="isa_vcvt_xs_fbits__6">​</a>

The number of fraction bits in the fixed point number, in the range 1 to 32 for 32-bit elements, or in the range 1 to 16 for 16-bit elements:

- (64 - `<fbits>`) is encoded in imm6.

An assembler can permit an `<fbits>` value of 0. This is encoded as floating-point to integer or integer to floating-point instruction, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-60-VCVT--between-floating-point-and-integer--Advanced-SIMD-?lang=en#isa_vcvt_is" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-60-VCVT--between-floating-point-and-integer--Advanced-SIMD-?lang=en#isa_vcvt_is">VCVT (between floating-point and integer, Advanced SIMD)</a>.

<!-- -->

\<Qd\>  
<a href="" id="isa_vcvt_xs_d_vd__4">​</a>

Is the 128-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field as \<Qd\>\*2.

<!-- -->

\<Qm\>  
<a href="" id="isa_vcvt_xs_m_vm__8">​</a>

Is the 128-bit name of the SIMD&FP source register, encoded in the “M:Vm” field as \<Qm\>\*2.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        CheckAdvSIMDEnabled();
        var result : bits(esize);
        let fpcr : FPCR_Type = StandardFPCR();
        for r = 0 to regs-1 do
            for e = 0 to elements-1 do
                let operand1 : bits(esize) = GetElem{esize, 64}(D(m+r), e);
                if to_fixed then
                    result = FPToFixed{esize, esize}(operand1, frac_bits, unsigned, fpcr,
                                                     FPRounding_ZERO);
                else
                    result = FixedToFP{esize, esize}(operand1, frac_bits, unsigned, fpcr,
                                                     FPRounding_TIEEVEN);
                end;
                let dest : bits(64) = D(d+r);
                D(d+r) = SetElem{64, esize}(dest, e, result);
            end;
        end;
    end;

</div>
