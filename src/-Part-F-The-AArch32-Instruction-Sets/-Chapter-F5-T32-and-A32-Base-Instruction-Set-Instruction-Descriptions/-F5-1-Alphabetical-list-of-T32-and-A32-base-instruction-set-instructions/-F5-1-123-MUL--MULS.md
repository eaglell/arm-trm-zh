##### ​F5.1.123 MUL, MULS

##### F5.1.123 MUL, MULS

Multiply multiplies two register values. The least significant 32 bits of the result are written to the destination register. These 32 bits do not depend on whether the source register values are considered to be signed values or unsigned values.

Optionally, it can update the condition flags based on the result. In the T32 instruction set, this option is limited to only a few forms of the instruction. Use of this option adversely affects performance on many implementations.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-123-MUL--MULS?lang=en#isa_mul_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-123-MUL--MULS?lang=en#isa_mul_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-123-MUL--MULS?lang=en#isa_mul_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-123-MUL--MULS?lang=en#isa_mul_iclass_t1">T1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-123-MUL--MULS?lang=en#isa_mul_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-123-MUL--MULS?lang=en#isa_mul_iclass_t2">T2</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b2b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b2b" />

</div>

###### Encoding for the Flag setting variant

Applies when `(S == '1')`

<div>

    MULS{<c>}{<q>}  <Rd>, <Rn>{, <Rm>}

</div>

###### Encoding for the Not flag setting variant

Applies when `(S == '0')`

<div>

    MUL{<c>}{<q>}  <Rd>, <Rn>{, <Rm>}

</div>

###### Decode for all variants of this encoding

<div>

    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let setflags : boolean = (S == ‘1’);
    if d == 15 || n == 15 || m == 15 then UnpredictableProcedure(); end;

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a938?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a938" />

</div>

###### Encoding

<div>

    MUL<c>{<q>}  <Rdm>, <Rn>{, <Rdm>} // (InITBlock())

</div>

<div>

    MULS{<q>}  <Rdm>, <Rn>{, <Rdm>} // (Outside IT block)

</div>

###### Decode for this encoding

<div>

    let d : integer = UInt(Rdm);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rdm);
    let setflags : boolean = !InITBlock();

</div>

###### T2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b238?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b238" />

</div>

###### Encoding

<div>

    MUL{<c>}{<q>}  <Rd>, <Rn>{, <Rm>}

</div>

<div>

    MUL<c>.W  <Rd>, <Rn>{, <Rm>} // (Inside IT block, and <Rd>, <Rn>, <Rm> can be represented in T1)

</div>

###### Decode for this encoding

<div>

    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let setflags : boolean = FALSE;
    // Armv8-A removes UNPREDICTABLE for R13
    if d == 15 || n == 15 || m == 15 then UnpredictableProcedure(); end;

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_mul_c__5">​</a> <a href="" id="isa_mul_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_mul_qw_option">​</a> <a href="" id="isa_mul_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rd\>  
<a href="" id="isa_mul_rd">​</a>

Is the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Rn\>  
<a href="" id="isa_mul_rn__10">​</a>

Is the first general-purpose source register holding the multiplicand, encoded in the “Rn” field.

<!-- -->

\<Rm\>  
<a href="" id="isa_mul_rm__14">​</a>

Is the second general-purpose source register holding the multiplier, encoded in the “Rm” field. If omitted, `<Rd>` is used.

<!-- -->

\<Rdm\>  
<a href="" id="isa_mul_rdm__3">​</a>

Is the second general-purpose source register holding the multiplier and the destination register, encoded in the “Rdm” field.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let operand1 : integer = SInt(R(n)); // operand1 = UInt(R[n]) produces the same final results
        let operand2 : integer = SInt(R(m)); // operand2 = UInt(R[m]) produces the same final results
        let result : integer = operand1 * operand2;
        R(d) = result[31:0];
        if setflags then
            PSTATE.N = result[31];
            PSTATE.Z = IsZeroBit{32}(result[31:0]);
            // PSTATE.C, PSTATE.V unchanged
        end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
