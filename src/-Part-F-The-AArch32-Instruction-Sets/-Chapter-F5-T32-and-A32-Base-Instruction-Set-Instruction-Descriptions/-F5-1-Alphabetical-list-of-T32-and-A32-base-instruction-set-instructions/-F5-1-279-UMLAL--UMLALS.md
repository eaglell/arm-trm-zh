##### ​F5.1.279 UMLAL, UMLALS

##### F5.1.279 UMLAL, UMLALS

Unsigned Multiply Accumulate Long multiplies two unsigned 32-bit values to produce a 64-bit value, and accumulates this with a 64-bit value.

In A32 instructions, the condition flags can optionally be updated based on the result. Use of this option adversely affects performance on many implementations.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-279-UMLAL--UMLALS?lang=en#isa_umlal_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-279-UMLAL--UMLALS?lang=en#isa_umlal_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-279-UMLAL--UMLALS?lang=en#isa_umlal_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-279-UMLAL--UMLALS?lang=en#isa_umlal_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89971?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89971" />

</div>

###### Encoding for the Flag setting variant

Applies when `(S == '1')`

<div>

    UMLALS{<c>}{<q>}  <RdLo>, <RdHi>, <Rn>, <Rm>

</div>

###### Encoding for the Not flag setting variant

Applies when `(S == '0')`

<div>

    UMLAL{<c>}{<q>}  <RdLo>, <RdHi>, <Rn>, <Rm>

</div>

###### Decode for all variants of this encoding

<div>

    let dLo : integer = UInt(RdLo);
    let dHi : integer = UInt(RdHi);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let setflags : boolean = (S == ‘1’);
    if dLo == 15 || dHi == 15 || n == 15 || m == 15 then UnpredictableProcedure(); end;
    if dHi == dLo then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `dHi == dLo`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The value in the destination register is <span class="small">UNKNOWN</span>.

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac0f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac0f" />

</div>

###### Encoding

<div>

    UMLAL{<c>}{<q>}  <RdLo>, <RdHi>, <Rn>, <Rm>

</div>

###### Decode for this encoding

<div>

    let dLo : integer = UInt(RdLo);
    let dHi : integer = UInt(RdHi);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let setflags : boolean = FALSE;
    if dLo == 15 || dHi == 15 || n == 15 || m == 15 then UnpredictableProcedure(); end;
    // Armv8-A removes UNPREDICTABLE for R13
    if dHi == dLo then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `dHi == dLo`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The value in the destination register is <span class="small">UNKNOWN</span>.

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_umlal_c__5">​</a> <a href="" id="isa_umlal_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_umlal_qw_option">​</a> <a href="" id="isa_umlal_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<RdLo\>  
<a href="" id="isa_umlal_rdlo">​</a>

Is the general-purpose source register holding the lower 32 bits of the addend, and the destination register for the lower 32 bits of the result, encoded in the “RdLo” field.

<!-- -->

\<RdHi\>  
<a href="" id="isa_umlal_rdhi">​</a>

Is the general-purpose source register holding the upper 32 bits of the addend, and the destination register for the upper 32 bits of the result, encoded in the “RdHi” field.

<!-- -->

\<Rn\>  
<a href="" id="isa_umlal_rn__10">​</a>

Is the first general-purpose source register holding the multiplicand, encoded in the “Rn” field.

<!-- -->

\<Rm\>  
<a href="" id="isa_umlal_rm__15">​</a>

Is the second general-purpose source register holding the multiplier, encoded in the “Rm” field.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let result : integer = UInt(R(n)) * UInt(R(m)) + UInt(R(dHi)::R(dLo));
        R(dHi) = result[63:32];
        R(dLo) = result[31:0];
        if setflags then
            PSTATE.N = result[63];
            PSTATE.Z = IsZeroBit{64}(result[63:0]);
            // PSTATE.C, PSTATE.V unchanged
        end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
