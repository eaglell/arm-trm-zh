##### ​F6.1.80 VDOT (by element)

##### F6.1.80 VDOT (by element)

BFloat16 floating-point indexed dot product (vector, by element). This instruction delimits the source vectors into pairs of 16-bit BFloat16 elements. Each pair of elements in the first source vector is multiplied by the indexed pair of elements in the second source vector. The resulting single-precision products are then summed and added destructively to the single-precision element in the destination vector which aligns with the pair of BFloat16 values in the first source vector. The instruction does not update the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr">FPSCR</a> exception status.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-80-VDOT--by-element-?lang=en#isa_vdot_s_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-80-VDOT--by-element-?lang=en#isa_vdot_s_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-80-VDOT--by-element-?lang=en#isa_vdot_s_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-80-VDOT--by-element-?lang=en#isa_vdot_s_iclass_t1">T1</a>).

###### A1

###### (FEAT_AA32BF16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad62?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad62" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VDOT{<q>}.BF16  <Dd>, <Dn>, <Dm>[<index>]

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VDOT{<q>}.BF16  <Qd>, <Qn>, <Dm>[<index>]

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_AA32BF16) then Undefined(); end;
    if Q == ‘1’ && (Vd[0] == ‘1’ || Vn[0] == ‘1’) then Undefined(); end;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let m : integer = UInt(Vm);
    let i : integer = UInt(M);
    let regs : integer = if Q == ‘1’ then 2 else 1;

</div>

###### T1

###### (FEAT_AA32BF16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a2ba?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a2ba" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VDOT{<q>}.BF16  <Dd>, <Dn>, <Dm>[<index>]

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VDOT{<q>}.BF16  <Qd>, <Qn>, <Dm>[<index>]

</div>

###### Decode for all variants of this encoding

<div>

    if InITBlock() then UnpredictableProcedure(); end;
    if !IsFeatureImplemented(FEAT_AA32BF16) then Undefined(); end;
    if Q == ‘1’ && (Vd[0] == ‘1’ || Vn[0] == ‘1’) then Undefined(); end;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let m : integer = UInt(Vm);
    let i : integer = UInt(M);
    let regs : integer = if Q == ‘1’ then 2 else 1;

</div>

###### Assembler Symbols

\<q\>  
<a href="" id="isa_vdot_s_qw_option">​</a> <a href="" id="isa_vdot_s_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Dd\>  
<a href="" id="isa_vdot_s_d_vd">​</a>

Is the 64-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field.

<!-- -->

\<Dn\>  
<a href="" id="isa_vdot_s_n_vn">​</a>

Is the 64-bit name of the first SIMD&FP source register, encoded in the “N:Vn” field.

<!-- -->

\<Dm\>  
<a href="" id="isa_vdot_s_dm__3">​</a>

Is the 64-bit name of the second SIMD&FP source register, encoded in the “Vm” field.

<!-- -->

\<index\>  
<a href="" id="isa_vdot_s_index__5">​</a>

Is the element index in the range 0 to 1, encoded in the “M” field.

<!-- -->

\<Qd\>  
<a href="" id="isa_vdot_s_d_vd__4">​</a>

Is the 128-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field as \<Qd\>\*2.

<!-- -->

\<Qn\>  
<a href="" id="isa_vdot_s_n_vn__2">​</a>

Is the 128-bit name of the first SIMD&FP source register, encoded in the “N:Vn” field as \<Qn\>\*2.

###### Operation

<div>

    CheckAdvSIMDEnabled();
    let fpcr : FPCR_Type = StandardFPCR();
    var operand1 : bits(64);
    var operand2 : bits(64);
    var result : bits(64);
    operand2 = Din(m);
    for r = 0 to regs-1 do
        operand1 = Din(n+r);
        result = Din(d+r);
        for e = 0 to 1 do
            let elt1_a : bits(16) = GetElem{16, 64}(operand1, 2 * e + 0);
            let elt1_b : bits(16) = GetElem{16, 64}(operand1, 2 * e + 1);
            let elt2_a : bits(16) = GetElem{16, 64}(operand2, 2 * i + 0);
            let elt2_b : bits(16) = GetElem{16, 64}(operand2, 2 * i + 1);
            let sum : bits(32) = FPAdd_BF16(BFMulH(elt1_a, elt2_a, fpcr),
                                               BFMulH(elt1_b, elt2_b, fpcr), fpcr);
            let reselt : bits(32) = GetElem{32, 64}(result, e);
            let res : bits(32) = FPAdd_BF16(reselt, sum, fpcr);
            result = SetElem{64, 32}(result, e, res);
        end;
        D(d+r) = result;
    end;

</div>
