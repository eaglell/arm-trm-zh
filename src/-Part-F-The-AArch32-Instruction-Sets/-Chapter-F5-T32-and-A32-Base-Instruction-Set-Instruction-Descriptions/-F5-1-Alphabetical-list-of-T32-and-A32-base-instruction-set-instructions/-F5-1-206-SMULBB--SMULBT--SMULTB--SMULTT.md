##### ​F5.1.206 SMULBB, SMULBT, SMULTB,
SMULTT

##### F5.1.206 SMULBB, SMULBT, SMULTB, SMULTT

Signed Multiply (halfwords)

Signed Multiply (halfwords) multiplies two signed 16-bit quantities, taken from either the bottom or the top half of their respective source registers. The other halves of these source registers are ignored. The 32-bit product is written to the destination register. No overflow is possible during this instruction.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-206-SMULBB--SMULBT--SMULTB--SMULTT?lang=en#isa_smulbb_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-206-SMULBB--SMULBT--SMULTB--SMULTT?lang=en#isa_smulbb_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-206-SMULBB--SMULBT--SMULTB--SMULTT?lang=en#isa_smulbb_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-206-SMULBB--SMULBT--SMULTB--SMULTT?lang=en#isa_smulbb_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a810?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a810" />

</div>

###### Encoding for the SMULBB variant

Applies when `(M == '0' && N == '0')`

<div>

    SMULBB{<c>}{<q>}  {<Rd>, }<Rn>, <Rm>

</div>

###### Encoding for the SMULBT variant

Applies when `(M == '1' && N == '0')`

<div>

    SMULBT{<c>}{<q>}  {<Rd>, }<Rn>, <Rm>

</div>

###### Encoding for the SMULTB variant

Applies when `(M == '0' && N == '1')`

<div>

    SMULTB{<c>}{<q>}  {<Rd>, }<Rn>, <Rm>

</div>

###### Encoding for the SMULTT variant

Applies when `(M == '1' && N == '1')`

<div>

    SMULTT{<c>}{<q>}  {<Rd>, }<Rn>, <Rm>

</div>

###### Decode for all variants of this encoding

<div>

    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let n_index : integer = UInt(N);
    let m_index : integer = UInt(M);
    if d == 15 || n == 15 || m == 15 then UnpredictableProcedure(); end;

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab9a?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab9a" />

</div>

###### Encoding for the SMULBB variant

Applies when `(N == '0' && M == '0')`

<div>

    SMULBB{<c>}{<q>}  {<Rd>, }<Rn>, <Rm>

</div>

###### Encoding for the SMULBT variant

Applies when `(N == '0' && M == '1')`

<div>

    SMULBT{<c>}{<q>}  {<Rd>, }<Rn>, <Rm>

</div>

###### Encoding for the SMULTB variant

Applies when `(N == '1' && M == '0')`

<div>

    SMULTB{<c>}{<q>}  {<Rd>, }<Rn>, <Rm>

</div>

###### Encoding for the SMULTT variant

Applies when `(N == '1' && M == '1')`

<div>

    SMULTT{<c>}{<q>}  {<Rd>, }<Rn>, <Rm>

</div>

###### Decode for all variants of this encoding

<div>

    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let n_index : integer = UInt(N);
    let m_index : integer = UInt(M);
    // Armv8-A removes UNPREDICTABLE for R13
    if d == 15 || n == 15 || m == 15 then UnpredictableProcedure(); end;

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_smulbb_c__5">​</a> <a href="" id="isa_smulbb_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_smulbb_qw_option">​</a> <a href="" id="isa_smulbb_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rd\>  
<a href="" id="isa_smulbb_rd">​</a>

Is the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Rn\>  
<a href="" id="isa_smulbb_rn__9">​</a>

Is the first general-purpose source register holding the multiplicand in the bottom or top half (selected by `<x>`), encoded in the “Rn” field.

<!-- -->

\<Rm\>  
<a href="" id="isa_smulbb_rm__12">​</a>

Is the second general-purpose source register holding the multiplier in the bottom or top half (selected by `<y>`), encoded in the “Rm” field.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let operand1 : bits(16) = GetElem{16, 32}(R(n), n_index);
        let operand2 : bits(16) = GetElem{16, 32}(R(m), m_index);
        let result : integer = SInt(operand1) * SInt(operand2);
        R(d) = result[31:0];
        // Signed overflow cannot occur
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
