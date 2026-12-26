##### ​F6.1.186 VQSHL,
VQSHLU (immediate)

##### F6.1.186 VQSHL, VQSHLU (immediate)

Vector Saturating Shift Left (immediate) takes each element in a vector of integers, left shifts them by an immediate value, and places the results in a second vector.

The operand elements must all be the same size, and can be any one of:

- 8-bit, 16-bit, 32-bit, or 64-bit signed integers.
- 8-bit, 16-bit, 32-bit, or 64-bit unsigned integers.

The result elements are the same size as the operand elements. If the operand elements are signed, the results can be either signed or unsigned. If the operand elements are unsigned, the result elements must also be unsigned.

If any of the results overflow, they are saturated. The cumulative saturation bit, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr">FPSCR</a>.QC, is set if saturation occurs. For details, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-2-Core-data-types-and-arithmetic-in-AArch32-state?lang=en#beihabgj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-2-Core-data-types-and-arithmetic-in-AArch32-state?lang=en#beihabgj">Pseudocode details of saturation</a>.

Depending on settings in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr">CPACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr">NSACR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a> registers, and the Security state and PE mode in which the instruction is executed, an attempt to execute the instruction might be <span class="small">UNDEFINED</span>, or trapped to Hyp mode. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff">Enabling Advanced SIMD and floating-point support</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-186-VQSHL--VQSHLU--immediate-?lang=en#isa_vqshl_i_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-186-VQSHL--VQSHLU--immediate-?lang=en#isa_vqshl_i_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-186-VQSHL--VQSHLU--immediate-?lang=en#isa_vqshl_i_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-186-VQSHL--VQSHLU--immediate-?lang=en#isa_vqshl_i_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8995b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8995b" />

</div>

###### Encoding for the 64-bit SIMD vector, signed result variant

Applies when `(op == '1' && Q == '0' && !(imm6[5:3] == '000' && L == '0'))`

<div>

    VQSHL{<c>}{<q>}.<type><size>  {<Dd>, }<Dm>, #<imm>

</div>

###### Encoding for the 64-bit SIMD vector, unsigned result variant

Applies when `(U == '1' && op == '0' && Q == '0' && !(imm6[5:3] == '000' && L == '0'))`

<div>

    VQSHLU{<c>}{<q>}.<type><size>  {<Dd>, }<Dm>, #<imm>

</div>

###### Encoding for the 128-bit SIMD vector, signed result variant

Applies when `(op == '1' && Q == '1' && !(imm6[5:3] == '000' && L == '0'))`

<div>

    VQSHL{<c>}{<q>}.<type><size>  {<Qd>, }<Qm>, #<imm>

</div>

###### Encoding for the 128-bit SIMD vector, unsigned result variant

Applies when `(U == '1' && op == '0' && Q == '1' && !(imm6[5:3] == '000' && L == '0'))`

<div>

    VQSHLU{<c>}{<q>}.<type><size>  {<Qd>, }<Qm>, #<imm>

</div>

###### Decode for all variants of this encoding

<div>

    if (L::imm6) == ‘0000xxx’ then See(“Related encodings”); end;
    if U == ‘0’ && op == ‘0’ then Undefined(); end;
    if Q == ‘1’ && (Vd[0] == ‘1’ || Vm[0] == ‘1’) then Undefined(); end;
    let esize : integer{} = 8 << HighestSetBitNZ((L::imm6)[6:3]);
    let elements : integer = 64 DIV esize;
    let shift_amount : integer = UInt(L::imm6) - esize;
    let src_unsigned : boolean = (U == ‘1’ && op == ‘1’);
    let dest_unsigned : boolean = (U == ‘1’);
    let d : integer = UInt(D::Vd);
    let m : integer = UInt(M::Vm);
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a205?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a205" />

</div>

###### Encoding for the 64-bit SIMD vector, signed result variant

Applies when `(op == '1' && Q == '0' && !(imm6[5:3] == '000' && L == '0'))`

<div>

    VQSHL{<c>}{<q>}.<type><size>  {<Dd>, }<Dm>, #<imm>

</div>

###### Encoding for the 64-bit SIMD vector, unsigned result variant

Applies when `(U == '1' && op == '0' && Q == '0' && !(imm6[5:3] == '000' && L == '0'))`

<div>

    VQSHLU{<c>}{<q>}.<type><size>  {<Dd>, }<Dm>, #<imm>

</div>

###### Encoding for the 128-bit SIMD vector, signed result variant

Applies when `(op == '1' && Q == '1' && !(imm6[5:3] == '000' && L == '0'))`

<div>

    VQSHL{<c>}{<q>}.<type><size>  {<Qd>, }<Qm>, #<imm>

</div>

###### Encoding for the 128-bit SIMD vector, unsigned result variant

Applies when `(U == '1' && op == '0' && Q == '1' && !(imm6[5:3] == '000' && L == '0'))`

<div>

    VQSHLU{<c>}{<q>}.<type><size>  {<Qd>, }<Qm>, #<imm>

</div>

###### Decode for all variants of this encoding

<div>

    if (L::imm6) == ‘0000xxx’ then See(“Related encodings”); end;
    if U == ‘0’ && op == ‘0’ then Undefined(); end;
    if Q == ‘1’ && (Vd[0] == ‘1’ || Vm[0] == ‘1’) then Undefined(); end;
    let esize : integer{} = 8 << HighestSetBitNZ((L::imm6)[6:3]);
    let elements : integer = 64 DIV esize;
    let shift_amount : integer = UInt(L::imm6) - esize;
    let src_unsigned : boolean = (U == ‘1’ && op == ‘1’);
    let dest_unsigned : boolean = (U == ‘1’);
    let d : integer = UInt(D::Vd);
    let m : integer = UInt(M::Vm);
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

Related encodings: See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-10-Advanced-SIMD-shifts-and-immediate-generation?lang=en#t32_encoding_index_simd_1r_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-10-Advanced-SIMD-shifts-and-immediate-generation?lang=en#t32_encoding_index_simd_1r_imm">Advanced SIMD one register and modified immediate</a> for the T32 instruction set, or <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-22-Advanced-SIMD-shifts-and-immediate-generation?lang=en#a32_encoding_index_simd1reg_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-22-Advanced-SIMD-shifts-and-immediate-generation?lang=en#a32_encoding_index_simd1reg_imm">Advanced SIMD one register and modified immediate</a> for the A32 instruction set.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_vqshl_i_al_option__3">​</a>

For the “A1” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>. This encoding must be unconditional.

<a href="" id="isa_vqshl_i_al_option__6">​</a>

For the “T1” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_vqshl_i_qw_option">​</a> <a href="" id="isa_vqshl_i_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<type\>  
<a href="" id="isa_vqshl_i_type_option__2">​</a>

Is the data type for the elements of the vectors, encoded in “U”:

| **U** | **\<type\>** |
|-------|--------------|
| `0`   | `S`          |
| `1`   | `U`          |

<!-- -->

\<size\>  
<a href="" id="isa_vqshl_i_size_option__4">​</a>

Is the data size for the elements of the vectors, encoded in “L:imm6”:

| **L** | **imm6** | **\<size\>** |
|-------|----------|--------------|
| `0`   | `001xxx` | `8`          |
| `0`   | `01xxxx` | `16`         |
| `0`   | `1xxxxx` | `32`         |
| `1`   | `xxxxxx` | `64`         |

<!-- -->

\<Dd\>  
<a href="" id="isa_vqshl_i_d_vd">​</a>

Is the 64-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field.

<!-- -->

\<Dm\>  
<a href="" id="isa_vqshl_i_m_vm__2">​</a>

Is the 64-bit name of the SIMD&FP source register, encoded in the “M:Vm” field.

<!-- -->

\<imm\>  
<a href="" id="isa_vqshl_i_imm__116">​</a>

Is an immediate value, in the range 0 to `<size>`-1, encoded in the “imm6” field.

<!-- -->

\<Qd\>  
<a href="" id="isa_vqshl_i_d_vd__4">​</a>

Is the 128-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field as \<Qd\>\*2.

<!-- -->

\<Qm\>  
<a href="" id="isa_vqshl_i_m_vm__8">​</a>

Is the 128-bit name of the SIMD&FP source register, encoded in the “M:Vm” field as \<Qm\>\*2.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        CheckAdvSIMDEnabled();
        for r = 0 to regs-1 do
            for e = 0 to elements-1 do
                let opelt : bits(esize) = GetElem{esize, 64}(D(m+r), e);
                let element : integer = if src_unsigned then UInt(opelt) else SInt(opelt);
                let (result, sat) : (bits(esize), boolean) = SatQ{esize}(element << shift_amount,
                                                                         dest_unsigned);
                let dest : bits(64) = D(d+r);
                D(d+r) = SetElem{64, esize}(dest, e, result);
                if sat then FPSCR().QC = ‘1’; end;
            end;
        end;
    end;

</div>
