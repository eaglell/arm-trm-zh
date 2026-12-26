##### ​F5.1.194 SMLABB, SMLABT, SMLATB,
SMLATT

##### F5.1.194 SMLABB, SMLABT, SMLATB, SMLATT

Signed Multiply Accumulate (halfwords) performs a signed multiply accumulate operation. The multiply acts on two signed 16-bit quantities, taken from either the bottom or the top half of their respective source registers. The other halves of these source registers are ignored. The 32-bit product is added to a 32-bit accumulate value and the result is written to the destination register.

If overflow occurs during the addition of the accumulate value, the instruction sets <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a>.Q to 1. It is not possible for overflow to occur during the multiplication.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-194-SMLABB--SMLABT--SMLATB--SMLATT?lang=en#isa_smlabb_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-194-SMLABB--SMLABT--SMLATB--SMLATT?lang=en#isa_smlabb_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-194-SMLABB--SMLABT--SMLATB--SMLATT?lang=en#isa_smlabb_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-194-SMLABB--SMLABT--SMLATB--SMLATT?lang=en#isa_smlabb_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a41e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a41e" />

</div>

###### Encoding for the SMLABB variant

Applies when `(M == '0' && N == '0')`

<div>

    SMLABB{<c>}{<q>}  <Rd>, <Rn>, <Rm>, <Ra>

</div>

###### Encoding for the SMLABT variant

Applies when `(M == '1' && N == '0')`

<div>

    SMLABT{<c>}{<q>}  <Rd>, <Rn>, <Rm>, <Ra>

</div>

###### Encoding for the SMLATB variant

Applies when `(M == '0' && N == '1')`

<div>

    SMLATB{<c>}{<q>}  <Rd>, <Rn>, <Rm>, <Ra>

</div>

###### Encoding for the SMLATT variant

Applies when `(M == '1' && N == '1')`

<div>

    SMLATT{<c>}{<q>}  <Rd>, <Rn>, <Rm>, <Ra>

</div>

###### Decode for all variants of this encoding

<div>

    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let a : integer = UInt(Ra);
    let n_index : integer = UInt(N);
    let m_index : integer = UInt(M);
    if d == 15 || n == 15 || m == 15 || a == 15 then UnpredictableProcedure(); end;

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89bca?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89bca" />

</div>

###### Encoding for the SMLABB variant

Applies when `(N == '0' && M == '0')`

<div>

    SMLABB{<c>}{<q>}  <Rd>, <Rn>, <Rm>, <Ra>

</div>

###### Encoding for the SMLABT variant

Applies when `(N == '0' && M == '1')`

<div>

    SMLABT{<c>}{<q>}  <Rd>, <Rn>, <Rm>, <Ra>

</div>

###### Encoding for the SMLATB variant

Applies when `(N == '1' && M == '0')`

<div>

    SMLATB{<c>}{<q>}  <Rd>, <Rn>, <Rm>, <Ra>

</div>

###### Encoding for the SMLATT variant

Applies when `(N == '1' && M == '1')`

<div>

    SMLATT{<c>}{<q>}  <Rd>, <Rn>, <Rm>, <Ra>

</div>

###### Decode for all variants of this encoding

<div>

    if Ra == ‘1111’ then See(“SMULBB, SMULBT, SMULTB, SMULTT”); end;
    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let a : integer = UInt(Ra);
    let n_index : integer = UInt(N);
    let m_index : integer = UInt(M);
    // Armv8-A removes UNPREDICTABLE for R13
    if d == 15 || n == 15 || m == 15 then UnpredictableProcedure(); end;

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_smlabb_c__5">​</a> <a href="" id="isa_smlabb_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_smlabb_qw_option">​</a> <a href="" id="isa_smlabb_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rd\>  
<a href="" id="isa_smlabb_rd">​</a>

Is the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Rn\>  
<a href="" id="isa_smlabb_rn__9">​</a>

Is the first general-purpose source register holding the multiplicand in the bottom or top half (selected by `<x>`), encoded in the “Rn” field.

<!-- -->

\<Rm\>  
<a href="" id="isa_smlabb_rm__12">​</a>

Is the second general-purpose source register holding the multiplier in the bottom or top half (selected by `<y>`), encoded in the “Rm” field.

<!-- -->

\<Ra\>  
<a href="" id="isa_smlabb_ra">​</a>

Is the third general-purpose source register holding the addend, encoded in the “Ra” field.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let operand1 : bits(16) = GetElem{16, 32}(R(n), n_index);
        let operand2 : bits(16) = GetElem{16, 32}(R(m), m_index);
        let result : integer = SInt(operand1) * SInt(operand2) + SInt(R(a));
        R(d) = result[31:0];
        if result != SInt(result[31:0]) then  // Signed overflow
            PSTATE.Q = ‘1’;
        end;
    end;

</div>
