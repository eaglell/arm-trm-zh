##### ​F6.1.261
VUSMMLA

##### F6.1.261 VUSMMLA

Widening 8-bit mixed integer matrix multiply-accumulate into 2x2 matrix

The widening integer matrix multiply-accumulate instruction multiplies the 2x8 matrix of unsigned 8-bit integer values held in the first source vector by the 8x2 matrix of signed 8-bit integer values in the second source vector. The resulting 2x2 32-bit integer matrix product is destructively added to the 32-bit integer matrix accumulator held in the destination vector. This is equivalent to performing an 8-way dot product per destination element.

From Armv8.2, this is an <span class="small">OPTIONAL</span> instruction. <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-92-ID-ISAR6--Instruction-Set-Attribute-Register-6?lang=en#reg_aarch32_id_isar6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-92-ID-ISAR6--Instruction-Set-Attribute-Register-6?lang=en#reg_aarch32_id_isar6">ID_ISAR6</a>.I8MM indicates whether this instruction is supported in the T32 and A32 instruction sets.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-261-VUSMMLA?lang=en#isa_vusmmla_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-261-VUSMMLA?lang=en#isa_vusmmla_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-261-VUSMMLA?lang=en#isa_vusmmla_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-261-VUSMMLA?lang=en#isa_vusmmla_iclass_t1">T1</a>).

###### A1

###### (FEAT_AA32I8MM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed898c5?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed898c5" />

</div>

###### Encoding

<div>

    VUSMMLA{<q>}.S8  <Qd>, <Qn>, <Qm>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AA32I8MM) then Undefined(); end;
    var op1_unsigned : boolean;
    var op2_unsigned : boolean;
    case B::U of
        when ‘00’ => op1_unsigned = FALSE; op2_unsigned = FALSE;
        when ‘01’ => op1_unsigned = TRUE;  op2_unsigned = TRUE;
        when ‘10’ => op1_unsigned = TRUE;  op2_unsigned = FALSE;
        when ‘11’ => Undefined();
    end;
    if Vd[0] == ‘1’ || Vn[0] == ‘1’ || Vm[0] == ‘1’ then Undefined(); end;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let m : integer = UInt(M::Vm);

</div>

###### T1

###### (FEAT_AA32I8MM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a1c1?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a1c1" />

</div>

###### Encoding

<div>

    VUSMMLA{<q>}.S8  <Qd>, <Qn>, <Qm>

</div>

###### Decode for this encoding

<div>

    if InITBlock() then UnpredictableProcedure(); end;
    if !IsFeatureImplemented(FEAT_AA32I8MM) then Undefined(); end;
    var op1_unsigned : boolean;
    var op2_unsigned : boolean;
    case B::U of
        when ‘00’ => op1_unsigned = FALSE; op2_unsigned = FALSE;
        when ‘01’ => op1_unsigned = TRUE;  op2_unsigned = TRUE;
        when ‘10’ => op1_unsigned = TRUE;  op2_unsigned = FALSE;
        when ‘11’ => Undefined();
    end;
    if Vd[0] == ‘1’ || Vn[0] == ‘1’ || Vm[0] == ‘1’ then Undefined(); end;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let m : integer = UInt(M::Vm);

</div>

###### Assembler Symbols

\<q\>  
<a href="" id="isa_vusmmla_qw_option">​</a> <a href="" id="isa_vusmmla_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Qd\>  
<a href="" id="isa_vusmmla_d_vd__5">​</a>

Is the 128-bit name of the SIMD&FP third source and destination register, encoded in the “D:Vd” field as \<Qd\>\*2.

<!-- -->

\<Qn\>  
<a href="" id="isa_vusmmla_n_vn__2">​</a>

Is the 128-bit name of the first SIMD&FP source register, encoded in the “N:Vn” field as \<Qn\>\*2.

<!-- -->

\<Qm\>  
<a href="" id="isa_vusmmla_m_vm__5">​</a>

Is the 128-bit name of the second SIMD&FP source register, encoded in the “M:Vm” field as \<Qm\>\*2.

###### Operation

<div>

    CheckAdvSIMDEnabled();
    let operand1 : bits(128) = Q(n>>1);
    let operand2 : bits(128) = Q(m>>1);
    let addend : bits(128)   = Q(d>>1);
    Q(d>>1) = MatMulAdd(addend, operand1, operand2, op1_unsigned, op2_unsigned);

</div>
