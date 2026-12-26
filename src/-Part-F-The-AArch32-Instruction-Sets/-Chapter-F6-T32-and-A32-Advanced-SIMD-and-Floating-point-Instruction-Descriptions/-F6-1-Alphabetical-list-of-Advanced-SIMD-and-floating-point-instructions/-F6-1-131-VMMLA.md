##### ​F6.1.131 VMMLA

##### F6.1.131 VMMLA

BFloat16 floating-point matrix multiply-accumulate. This instruction multiplies the 2x4 matrix of BFloat16 values in the first 128-bit source vector by the 4x2 BFloat16 matrix in the second 128-bit source vector. The resulting 2x2 single-precision matrix product is then added destructively to the 2x2 single-precision matrix in the 128-bit destination vector. This is equivalent to performing a 4-way dot product per destination element. The instruction does not update the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr">FPSCR</a> exception status.

> #### Note
>
> Arm expects that the VMMLA instruction will deliver a peak BFloat16 multiply throughput that is at least as high as can be achieved using two VDOT instructions, with a goal that it should have significantly higher throughput.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-131-VMMLA?lang=en#isa_vmmla_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-131-VMMLA?lang=en#isa_vmmla_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-131-VMMLA?lang=en#isa_vmmla_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-131-VMMLA?lang=en#isa_vmmla_iclass_t1">T1</a>).

###### A1

###### (FEAT_AA32BF16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89bcc?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89bcc" />

</div>

###### Encoding

<div>

    VMMLA{<q>}.BF16  <Qd>, <Qn>, <Qm>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AA32BF16) then Undefined(); end;
    if Vd[0] == ‘1’ || Vn[0] == ‘1’ || Vm[0] == ‘1’ then Undefined(); end;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let m : integer = UInt(M::Vm);
    let regs : integer = 2;

</div>

###### T1

###### (FEAT_AA32BF16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a80d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a80d" />

</div>

###### Encoding

<div>

    VMMLA{<q>}.BF16  <Qd>, <Qn>, <Qm>

</div>

###### Decode for this encoding

<div>

    if InITBlock() then UnpredictableProcedure(); end;
    if !IsFeatureImplemented(FEAT_AA32BF16) then Undefined(); end;
    if Vd[0] == ‘1’ || Vn[0] == ‘1’ || Vm[0] == ‘1’ then Undefined(); end;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let m : integer = UInt(M::Vm);
    let regs : integer = 2;

</div>

###### Assembler Symbols

\<q\>  
<a href="" id="isa_vmmla_qw_option">​</a> <a href="" id="isa_vmmla_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Qd\>  
<a href="" id="isa_vmmla_d_vd__4">​</a>

Is the 128-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field as \<Qd\>\*2.

<!-- -->

\<Qn\>  
<a href="" id="isa_vmmla_n_vn__2">​</a>

Is the 128-bit name of the first SIMD&FP source register, encoded in the “N:Vn” field as \<Qn\>\*2.

<!-- -->

\<Qm\>  
<a href="" id="isa_vmmla_m_vm__5">​</a>

Is the 128-bit name of the second SIMD&FP source register, encoded in the “M:Vm” field as \<Qm\>\*2.

###### Operation

<div>

    CheckAdvSIMDEnabled();
    let operand1 : bits(128) = Q(n>>1);
    let operand2 : bits(128) = Q(m>>1);
    let acc : bits(128) = Q(d>>1);
    let fpcr : FPCR_Type = EffectiveFPCR();
    Q(d>>1) = BFMatMulAddH(acc, operand1, operand2, fpcr);

</div>
