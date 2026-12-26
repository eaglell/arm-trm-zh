##### ​F6.1.34 VBIC (immediate)

##### F6.1.34 VBIC (immediate)

Vector Bitwise Bit Clear (immediate) performs a bitwise AND between a register value and the complement of an immediate value, and returns the result into the destination vector.

Depending on settings in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr">CPACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr">NSACR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a> registers, and the Security state and PE mode in which the instruction is executed, an attempt to execute the instruction might be <span class="small">UNDEFINED</span>, or trapped to Hyp mode. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff">Enabling Advanced SIMD and floating-point support</a>.

This instruction is used by the pseudo-instruction <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-33-VAND--immediate-?lang=en#isa_vand_vbic_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-33-VAND--immediate-?lang=en#isa_vand_vbic_i">VAND (immediate)</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-34-VBIC--immediate-?lang=en#isa_vbic_i_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-34-VBIC--immediate-?lang=en#isa_vbic_i_iclass_a1">A1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-34-VBIC--immediate-?lang=en#isa_vbic_i_iclass_a2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-34-VBIC--immediate-?lang=en#isa_vbic_i_iclass_a2">A2</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-34-VBIC--immediate-?lang=en#isa_vbic_i_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-34-VBIC--immediate-?lang=en#isa_vbic_i_iclass_t1">T1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-34-VBIC--immediate-?lang=en#isa_vbic_i_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-34-VBIC--immediate-?lang=en#isa_vbic_i_iclass_t2">T2</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a895?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a895" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VBIC{<c>}{<q>}.I32  {<Dd>, }<Dd>, #<imm>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VBIC{<c>}{<q>}.I32  {<Qd>, }<Qd>, #<imm>

</div>

###### Decode for all variants of this encoding

<div>

    if cmode[0] == ‘0’ || cmode[3:2] == ‘11’ then See(“Related encodings”); end;
    if Q == ‘1’ && Vd[0] == ‘1’ then Undefined(); end;
    let imm64 : bits(64) = AdvSIMDExpandImm(‘1’, cmode, i::imm3::imm4);
    let d : integer = UInt(D::Vd);
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

###### A2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a65?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a65" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VBIC{<c>}{<q>}.I16  {<Dd>, }<Dd>, #<imm>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VBIC{<c>}{<q>}.I16  {<Qd>, }<Qd>, #<imm>

</div>

###### Decode for all variants of this encoding

<div>

    if cmode[0] == ‘0’ || cmode[3:2] == ‘11’ then See(“Related encodings”); end;
    if Q == ‘1’ && Vd[0] == ‘1’ then Undefined(); end;
    let imm64 : bits(64) = AdvSIMDExpandImm(‘1’, cmode, i::imm3::imm4);
    let d : integer = UInt(D::Vd);
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aedd?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aedd" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VBIC{<c>}{<q>}.I32  {<Dd>, }<Dd>, #<imm>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VBIC{<c>}{<q>}.I32  {<Qd>, }<Qd>, #<imm>

</div>

###### Decode for all variants of this encoding

<div>

    if cmode[0] == ‘0’ || cmode[3:2] == ‘11’ then See(“Related encodings”); end;
    if Q == ‘1’ && Vd[0] == ‘1’ then Undefined(); end;
    let imm64 : bits(64) = AdvSIMDExpandImm(‘1’, cmode, i::imm3::imm4);
    let d : integer = UInt(D::Vd);
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

###### T2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a8d9?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a8d9" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VBIC{<c>}{<q>}.I16  {<Dd>, }<Dd>, #<imm>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VBIC{<c>}{<q>}.I16  {<Qd>, }<Qd>, #<imm>

</div>

###### Decode for all variants of this encoding

<div>

    if cmode[0] == ‘0’ || cmode[3:2] == ‘11’ then See(“Related encodings”); end;
    if Q == ‘1’ && Vd[0] == ‘1’ then Undefined(); end;
    let imm64 : bits(64) = AdvSIMDExpandImm(‘1’, cmode, i::imm3::imm4);
    let d : integer = UInt(D::Vd);
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

Related encodings: See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-10-Advanced-SIMD-shifts-and-immediate-generation?lang=en#t32_encoding_index_simd_1r_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-10-Advanced-SIMD-shifts-and-immediate-generation?lang=en#t32_encoding_index_simd_1r_imm">Advanced SIMD one register and modified immediate</a> for the T32 instruction set, or <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-22-Advanced-SIMD-shifts-and-immediate-generation?lang=en#a32_encoding_index_simd1reg_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-22-Advanced-SIMD-shifts-and-immediate-generation?lang=en#a32_encoding_index_simd1reg_imm">Advanced SIMD one register and modified immediate</a> for the A32 instruction set.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_vbic_i_al_option__3">​</a>

For the “A1” and “A2” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>. This encoding must be unconditional.

<a href="" id="isa_vbic_i_al_option__6">​</a>

For the “T1” and “T2” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_vbic_i_qw_option">​</a> <a href="" id="isa_vbic_i_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Dd\>  
<a href="" id="isa_vbic_i_d_vd">​</a>

Is the 64-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field.

<!-- -->

\<imm\>  
<a href="" id="isa_vbic_i_imm__114">​</a>

Is a constant of the specified type that is replicated to fill the destination register. For details of the range of constants available and the encoding of `<imm>`, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-7-General-information-about-the-T32-and-A32-instruction-descriptions/-F1-7-7-Modified-immediate-constants-in-T32-and-A32-instructions?lang=en#cjaidjdj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-7-General-information-about-the-T32-and-A32-instruction-descriptions/-F1-7-7-Modified-immediate-constants-in-T32-and-A32-instructions?lang=en#cjaidjdj">Modified immediate constants in T32 and A32 Advanced SIMD instructions</a>.

<!-- -->

\<Qd\>  
<a href="" id="isa_vbic_i_d_vd__4">​</a>

Is the 128-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field as \<Qd\>\*2.

The I8, I64, and F32 data types are permitted as pseudo-instructions, if the immediate can be represented by this instruction, and are encoded using a permitted encoding of the I16 or I32 data type.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        CheckAdvSIMDEnabled();
        for r = 0 to regs-1 do
            D(d+r) = D(d+r) AND NOT(imm64);
        end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
