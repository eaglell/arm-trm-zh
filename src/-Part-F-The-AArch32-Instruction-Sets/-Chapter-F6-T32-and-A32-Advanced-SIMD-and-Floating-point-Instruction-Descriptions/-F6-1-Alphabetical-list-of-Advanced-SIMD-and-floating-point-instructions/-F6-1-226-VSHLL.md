##### ​F6.1.226 VSHLL

##### F6.1.226 VSHLL

Vector Shift Left Long takes each element in a doubleword vector, left shifts them by an immediate value, and places the results in a quadword vector.

The operand elements can be:

- 8-bit, 16-bit, or 32-bit signed integers.
- 8-bit, 16-bit, or 32-bit unsigned integers.
- 8-bit, 16-bit, or 32-bit untyped integers, maximum shift only.

The result elements are twice the length of the operand elements.

Depending on settings in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr">CPACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr">NSACR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a> registers, and the Security state and PE mode in which the instruction is executed, an attempt to execute the instruction might be <span class="small">UNDEFINED</span>, or trapped to Hyp mode. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff">Enabling Advanced SIMD and floating-point support</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-226-VSHLL?lang=en#isa_vshll_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-226-VSHLL?lang=en#isa_vshll_iclass_a1">A1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-226-VSHLL?lang=en#isa_vshll_iclass_a2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-226-VSHLL?lang=en#isa_vshll_iclass_a2">A2</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-226-VSHLL?lang=en#isa_vshll_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-226-VSHLL?lang=en#isa_vshll_iclass_t1">T1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-226-VSHLL?lang=en#isa_vshll_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-226-VSHLL?lang=en#isa_vshll_iclass_t2">T2</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89dbc?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89dbc" />

</div>

###### Encoding

Applies when `(imm6 IN {'100001', '10001x', '1001xx', '101xxx', '11xxxx', '010001', '01001x', '0101xx', '011xxx', '001001', '00101x', '0011xx'})`

<div>

    VSHLL{<c>}{<q>}.<type><size>  <Qd>, <Dm>, #<imm>

</div>

###### Decode for this encoding

<div>

    if imm6 == ‘000xxx’ then See(“Related encodings”); end;
    if imm6 IN {‘001000’, ‘010000’, ‘100000’} then See(“VMOVL”); end;
    if Vd[0] == ‘1’ then Undefined(); end;
    let esize : integer{} = 8 << HighestSetBitNZ(imm6[5:3]);
    let elements : integer = 64 DIV esize;
    let shift_amount : integer = UInt(imm6) - esize;
    let unsigned : boolean = (U == ‘1’);
    let d : integer = UInt(D::Vd);
    let m : integer = UInt(M::Vm);

</div>

###### A2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed89843?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed89843" />

</div>

###### Encoding

<div>

    VSHLL{<c>}{<q>}.<type><size>  <Qd>, <Dm>, #<imm>

</div>

###### Decode for this encoding

<div>

    if size == ‘11’ || Vd[0] == ‘1’ then Undefined(); end;
    let esize : integer{} = 8 << UInt(size);
    let elements : integer = 64 DIV esize;
    let shift_amount : integer = esize;
    let unsigned : boolean = FALSE;  // Or TRUE without change of functionality
    let d : integer = UInt(D::Vd);
    let m : integer = UInt(M::Vm);

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed897ec?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed897ec" />

</div>

###### Encoding

Applies when `(imm6 IN {'100001', '10001x', '1001xx', '101xxx', '11xxxx', '010001', '01001x', '0101xx', '011xxx', '001001', '00101x', '0011xx'})`

<div>

    VSHLL{<c>}{<q>}.<type><size>  <Qd>, <Dm>, #<imm>

</div>

###### Decode for this encoding

<div>

    if imm6 == ‘000xxx’ then See(“Related encodings”); end;
    if imm6 IN {‘001000’, ‘010000’, ‘100000’} then See(“VMOVL”); end;
    if Vd[0] == ‘1’ then Undefined(); end;
    let esize : integer{} = 8 << HighestSetBitNZ(imm6[5:3]);
    let elements : integer = 64 DIV esize;
    let shift_amount : integer = UInt(imm6) - esize;
    let unsigned : boolean = (U == ‘1’);
    let d : integer = UInt(D::Vd);
    let m : integer = UInt(M::Vm);

</div>

###### T2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b16e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b16e" />

</div>

###### Encoding

<div>

    VSHLL{<c>}{<q>}.<type><size>  <Qd>, <Dm>, #<imm>

</div>

###### Decode for this encoding

<div>

    if size == ‘11’ || Vd[0] == ‘1’ then Undefined(); end;
    let esize : integer{} = 8 << UInt(size);
    let elements : integer = 64 DIV esize;
    let shift_amount : integer = esize;
    let unsigned : boolean = FALSE;  // Or TRUE without change of functionality
    let d : integer = UInt(D::Vd);
    let m : integer = UInt(M::Vm);

</div>

Related encodings: See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-10-Advanced-SIMD-shifts-and-immediate-generation?lang=en#t32_encoding_index_simd_1r_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-10-Advanced-SIMD-shifts-and-immediate-generation?lang=en#t32_encoding_index_simd_1r_imm">Advanced SIMD one register and modified immediate</a> for the T32 instruction set, or <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-22-Advanced-SIMD-shifts-and-immediate-generation?lang=en#a32_encoding_index_simd1reg_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-22-Advanced-SIMD-shifts-and-immediate-generation?lang=en#a32_encoding_index_simd1reg_imm">Advanced SIMD one register and modified immediate</a> for the A32 instruction set.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_vshll_al_option__3">​</a>

For the “A1” and “A2” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>. This encoding must be unconditional.

<a href="" id="isa_vshll_al_option__6">​</a>

For the “T1” and “T2” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_vshll_qw_option">​</a> <a href="" id="isa_vshll_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<size\>  
<a href="" id="isa_vshll_size__5">​</a>

The data size for the elements of the operand. The following table shows the permitted values and their encodings:

| \<size\> | Encoding T1/A1                   | Encoding T2/A2           |
|----------|----------------------------------|--------------------------|
| 8        | Encoded as imm6\<5:3\> = `'001'` | Encoded as size = `'00'` |
| 16       | Encoded as imm6\<5:4\> = `'01'`  | Encoded as size = `'01'` |
| 32       | Encoded as imm6\<5\> = 1         | Encoded as size = `'10'` |

<!-- -->

\<Qd\>  
<a href="" id="isa_vshll_d_vd__4">​</a>

Is the 128-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field as \<Qd\>\*2.

<!-- -->

\<Dm\>  
<a href="" id="isa_vshll_m_vm__2">​</a>

Is the 64-bit name of the SIMD&FP source register, encoded in the “M:Vm” field.

<!-- -->

\<imm\>  
<a href="" id="isa_vshll_imm__108">​</a>

The immediate value. `<imm>` must lie in the range 1 to `<size>`, and:

- If `<size>` == `<imm>`, the encoding is T2/A2.

- Otherwise, the encoding is T1/A1, and:

  - If `<size>` == 8, `<imm>` is encoded in imm6\<2:0\>.
  - If `<size>` == 16, `<imm>` is encoded in imm6\<3:0\>.
  - If `<size>` == 32, `<imm>` is encoded in imm6\<4:0\>.

<!-- -->

\<type\>  
<a href="" id="isa_vshll_type">​</a>

The data type for the elements of the operand. It must be one of:

S  
Signed. In encoding T1/A1, encoded as U = 0.

U  
Unsigned. In encoding T1/A1, encoded as U = 1.

I  
Untyped integer, Available only in encoding T2/A2.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        CheckAdvSIMDEnabled();
        for e = 0 to elements-1 do
            let opelt : bits(esize) = GetElem{esize, 64}(Din(m), e);
            let element : integer = if unsigned then UInt(opelt) else SInt(opelt);
            let result : integer = element << shift_amount;
            let dest : bits(128) = Q(d>>1);
            Q(d>>1) = SetElem{128, 2*esize}(dest, e, result[2*esize-1:0]);
        end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
