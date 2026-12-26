##### ​F6.1.251 VSUDOT
(by element)

##### F6.1.251 VSUDOT (by element)

Dot Product index form with signed and unsigned integers (by element)

Dot Product index form with signed and unsigned integers. This instruction performs the dot product of the four signed 8-bit integer values in each 32-bit element of the first source register with the four unsigned 8-bit integer values in an indexed 32-bit element of the second source register, accumulating the result into the corresponding 32-bit element of the destination register.

From Armv8.2, this is an <span class="small">OPTIONAL</span> instruction. <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-92-ID-ISAR6--Instruction-Set-Attribute-Register-6?lang=en#reg_aarch32_id_isar6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-92-ID-ISAR6--Instruction-Set-Attribute-Register-6?lang=en#reg_aarch32_id_isar6">ID_ISAR6</a>.I8MM indicates whether this instruction is supported in the T32 and A32 instruction sets.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-251-VSUDOT--by-element-?lang=en#isa_vsudot_s_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-251-VSUDOT--by-element-?lang=en#isa_vsudot_s_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-251-VSUDOT--by-element-?lang=en#isa_vsudot_s_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-251-VSUDOT--by-element-?lang=en#isa_vsudot_s_iclass_t1">T1</a>).

###### A1

###### (FEAT_AA32I8MM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b70?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b70" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VSUDOT{<q>}.U8  <Dd>, <Dn>, <Dm>[<index>]

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VSUDOT{<q>}.U8  <Qd>, <Qn>, <Dm>[<index>]

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_AA32I8MM) then Undefined(); end;
    if Q == ‘1’ && (Vd[0] == ‘1’ || Vn[0] == ‘1’) then Undefined(); end;
    let op1_unsigned : boolean = (U == ‘0’);
    let op2_unsigned : boolean = (U == ‘1’);
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let m : integer = UInt(Vm);
    let i : integer = UInt(M);
    let regs : integer = if Q == ‘1’ then 2 else 1;

</div>

###### T1

###### (FEAT_AA32I8MM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b0a0?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b0a0" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VSUDOT{<q>}.U8  <Dd>, <Dn>, <Dm>[<index>]

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VSUDOT{<q>}.U8  <Qd>, <Qn>, <Dm>[<index>]

</div>

###### Decode for all variants of this encoding

<div>

    if InITBlock() then UnpredictableProcedure(); end;
    if !IsFeatureImplemented(FEAT_AA32I8MM) then Undefined(); end;
    if Q == ‘1’ && (Vd[0] == ‘1’ || Vn[0] == ‘1’) then Undefined(); end;
    let op1_unsigned : boolean = (U == ‘0’);
    let op2_unsigned : boolean = (U == ‘1’);
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let m : integer = UInt(Vm);
    let i : integer = UInt(M);
    let regs : integer = if Q == ‘1’ then 2 else 1;

</div>

###### Assembler Symbols

\<q\>  
<a href="" id="isa_vsudot_s_qw_option">​</a> <a href="" id="isa_vsudot_s_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Dd\>  
<a href="" id="isa_vsudot_s_d_vd">​</a>

Is the 64-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field.

<!-- -->

\<Dn\>  
<a href="" id="isa_vsudot_s_n_vn">​</a>

Is the 64-bit name of the first SIMD&FP source register, encoded in the “N:Vn” field.

<!-- -->

\<Dm\>  
<a href="" id="isa_vsudot_s_dm__3">​</a>

Is the 64-bit name of the second SIMD&FP source register, encoded in the “Vm” field.

<!-- -->

\<index\>  
<a href="" id="isa_vsudot_s_index__5">​</a>

Is the element index in the range 0 to 1, encoded in the “M” field.

<!-- -->

\<Qd\>  
<a href="" id="isa_vsudot_s_d_vd__4">​</a>

Is the 128-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field as \<Qd\>\*2.

<!-- -->

\<Qn\>  
<a href="" id="isa_vsudot_s_n_vn__2">​</a>

Is the 128-bit name of the first SIMD&FP source register, encoded in the “N:Vn” field as \<Qn\>\*2.

###### Operation

<div>

    CheckAdvSIMDEnabled();
    var operand1 : bits(64);
    var operand2 : bits(64);
    var result : bits(64);
    operand2 = Din(m);
    for r = 0 to regs-1 do
        operand1 = Din(n+r);
        result = Din(d+r);
        for e = 0 to 1 do
            var res : bits(32) = GetElem{32, 64}(result, e);
            for b = 0 to 3 do
                let op1elt : bits(8) = GetElem{8, 64}(operand1, 4 * e + b);
                let op2elt : bits(8) = GetElem{8, 64}(operand2, 4 * i + b);
                let element1 : integer = if op1_unsigned then UInt(op1elt) else SInt(op1elt);
                let element2 : integer = if op2_unsigned then UInt(op2elt) else SInt(op2elt);
                res = res + element1 * element2;
            end;
            result = SetElem{64, 32}(result, e, res);
        end;
        D(d+r) = result;
    end;

</div>
