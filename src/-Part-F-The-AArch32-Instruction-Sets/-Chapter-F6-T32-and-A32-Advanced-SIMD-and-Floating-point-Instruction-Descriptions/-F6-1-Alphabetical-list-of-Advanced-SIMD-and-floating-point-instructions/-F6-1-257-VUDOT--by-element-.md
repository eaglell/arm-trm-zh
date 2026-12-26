##### ​F6.1.257 VUDOT
(by element)

##### F6.1.257 VUDOT (by element)

Dot Product index form with unsigned integers. This instruction performs the dot product of the four 8-bit elements in each 32-bit element of the first source register with the four 8-bit elements of an indexed 32-bit element in the second source register, accumulating the result into the corresponding 32-bit element of the destination register.

In Armv8.2 and Armv8.3, this is an <span class="small">OPTIONAL</span> instruction. From Armv8.4 it is mandatory for all implementations to support it.

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-92-ID-ISAR6--Instruction-Set-Attribute-Register-6?lang=en#reg_aarch32_id_isar6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-92-ID-ISAR6--Instruction-Set-Attribute-Register-6?lang=en#reg_aarch32_id_isar6">ID_ISAR6</a>.DP indicates whether this instruction is supported.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-257-VUDOT--by-element-?lang=en#isa_vudot_s_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-257-VUDOT--by-element-?lang=en#isa_vudot_s_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-257-VUDOT--by-element-?lang=en#isa_vudot_s_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-257-VUDOT--by-element-?lang=en#isa_vudot_s_iclass_t1">T1</a>).

###### A1

###### (FEAT_DotProd)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b348?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b348" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VUDOT{<q>}.U8  <Dd>, <Dn>, <Dm>[<index>]

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VUDOT{<q>}.U8  <Qd>, <Qn>, <Dm>[<index>]

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_DotProd) then Undefined(); end;
    if Q == ‘1’ && (Vd[0] == ‘1’ || Vn[0] == ‘1’) then Undefined(); end;
    let signed : boolean = (U==‘0’);
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let m : integer = UInt(Vm[3:0]);
    let index : integer = UInt(M);
    let esize : integer{} = 32;
    let regs : integer = if Q == ‘1’ then 2 else 1;

</div>

###### T1

###### (FEAT_DotProd)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad49?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad49" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VUDOT{<q>}.U8  <Dd>, <Dn>, <Dm>[<index>]

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VUDOT{<q>}.U8  <Qd>, <Qn>, <Dm>[<index>]

</div>

###### Decode for all variants of this encoding

<div>

    if InITBlock() then UnpredictableProcedure(); end;
    if !IsFeatureImplemented(FEAT_DotProd) then Undefined(); end;
    if Q == ‘1’ && (Vd[0] == ‘1’ || Vn[0] == ‘1’) then Undefined(); end;
    let signed : boolean = (U==‘0’);
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let m : integer = UInt(Vm[3:0]);
    let index : integer = UInt(M);
    let esize : integer{} = 32;
    let regs : integer = if Q == ‘1’ then 2 else 1;

</div>

###### Assembler Symbols

\<q\>  
<a href="" id="isa_vudot_s_qw_option">​</a> <a href="" id="isa_vudot_s_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Dd\>  
<a href="" id="isa_vudot_s_d_vd">​</a>

Is the 64-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field.

<!-- -->

\<Dn\>  
<a href="" id="isa_vudot_s_n_vn">​</a>

Is the 64-bit name of the first SIMD&FP source register, encoded in the “N:Vn” field.

<!-- -->

\<Dm\>  
<a href="" id="isa_vudot_s_dm__3">​</a>

Is the 64-bit name of the second SIMD&FP source register, encoded in the “Vm” field.

<!-- -->

\<index\>  
<a href="" id="isa_vudot_s_index__5">​</a>

Is the element index in the range 0 to 1, encoded in the “M” field.

<!-- -->

\<Qd\>  
<a href="" id="isa_vudot_s_d_vd__4">​</a>

Is the 128-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field as \<Qd\>\*2.

<!-- -->

\<Qn\>  
<a href="" id="isa_vudot_s_n_vn__2">​</a>

Is the 128-bit name of the first SIMD&FP source register, encoded in the “N:Vn” field as \<Qn\>\*2.

###### Operation

<div>

    var operand1 : bits(64);
    let operand2 : bits(64) = D(m);
    var result : bits(64);
    CheckAdvSIMDEnabled();
    for r = 0 to regs-1 do
        operand1 = D(n+r);
        result = D(d+r);
        var element1, element2 : integer;
        for e = 0 to 1 do
            var res : integer = 0;
            for i = 0 to 3 do
                if signed then
                    element1 = SInt(GetElem{esize DIV 4, 64}(operand1, 4 * e + i));
                    element2 = SInt(GetElem{esize DIV 4, 64}(operand2, 4 * index + i));
                else
                    element1 = UInt(GetElem{esize DIV 4, 64}(operand1, 4 * e + i));
                    element2 = UInt(GetElem{esize DIV 4, 64}(operand2, 4 * index + i));
                end;
                res = res + element1 * element2;
            end;
            let reselt : bits(esize) = GetElem{esize, 64}(result, e);
            result = SetElem{64, esize}(result, e, reselt + res);
        end;
        D(d+r) = result;
    end;

</div>
