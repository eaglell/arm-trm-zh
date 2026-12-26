##### ​F5.1.110 MLA, MLAS

##### F5.1.110 MLA, MLAS

Multiply Accumulate multiplies two register values, and adds a third register value. The least significant 32 bits of the result are written to the destination register. These 32 bits do not depend on whether the source register values are considered to be signed values or unsigned values.

In an A32 instruction, the condition flags can optionally be updated based on the result. Use of this option adversely affects performance on many implementations.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-110-MLA--MLAS?lang=en#isa_mla_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-110-MLA--MLAS?lang=en#isa_mla_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-110-MLA--MLAS?lang=en#isa_mla_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-110-MLA--MLAS?lang=en#isa_mla_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89de2?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89de2" />

</div>

###### Encoding for the Flag setting variant

Applies when `(S == '1')`

<div>

    MLAS{<c>}{<q>}  <Rd>, <Rn>, <Rm>, <Ra>

</div>

###### Encoding for the Not flag setting variant

Applies when `(S == '0')`

<div>

    MLA{<c>}{<q>}  <Rd>, <Rn>, <Rm>, <Ra>

</div>

###### Decode for all variants of this encoding

<div>

    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let a : integer = UInt(Ra);
    let setflags : boolean = (S == ‘1’);
    if d == 15 || n == 15 || m == 15 || a == 15 then UnpredictableProcedure(); end;

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a67d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a67d" />

</div>

###### Encoding

<div>

    MLA{<c>}{<q>}  <Rd>, <Rn>, <Rm>, <Ra>

</div>

###### Decode for this encoding

<div>

    if Ra == ‘1111’ then See(“MUL”); end;
    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let a : integer = UInt(Ra);
    let setflags : boolean = FALSE;
    // Armv8-A removes UNPREDICTABLE for R13
    if d == 15 || n == 15 || m  == 15 then UnpredictableProcedure(); end;

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_mla_c__5">​</a> <a href="" id="isa_mla_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_mla_qw_option">​</a> <a href="" id="isa_mla_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rd\>  
<a href="" id="isa_mla_rd">​</a>

Is the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Rn\>  
<a href="" id="isa_mla_rn__10">​</a>

Is the first general-purpose source register holding the multiplicand, encoded in the “Rn” field.

<!-- -->

\<Rm\>  
<a href="" id="isa_mla_rm__15">​</a>

Is the second general-purpose source register holding the multiplier, encoded in the “Rm” field.

<!-- -->

\<Ra\>  
<a href="" id="isa_mla_ra">​</a>

Is the third general-purpose source register holding the addend, encoded in the “Ra” field.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let operand1 : integer = SInt(R(n)); // operand1 = UInt(R[n]) produces the same final results
        let operand2 : integer = SInt(R(m)); // operand2 = UInt(R[m]) produces the same final results
        let addend : integer   = SInt(R(a)); // addend   = UInt(R[a]) produces the same final results
        let result : integer = operand1 * operand2 + addend;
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
