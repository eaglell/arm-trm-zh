##### ​F5.1.199 SMLAWB, SMLAWT

##### F5.1.199 SMLAWB, SMLAWT

Signed Multiply Accumulate (word by halfword) performs a signed multiply accumulate operation. The multiply acts on a signed 32-bit quantity and a signed 16-bit quantity. The signed 16-bit quantity is taken from either the bottom or the top half of its source register. The other half of the second source register is ignored. The top 32 bits of the 48-bit product are added to a 32-bit accumulate value and the result is written to the destination register. The bottom 16 bits of the 48-bit product are ignored.

If overflow occurs during the addition of the accumulate value, the instruction sets <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a>.Q to 1. No overflow can occur during the multiplication.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-199-SMLAWB--SMLAWT?lang=en#isa_smlawb_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-199-SMLAWB--SMLAWT?lang=en#isa_smlawb_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-199-SMLAWB--SMLAWT?lang=en#isa_smlawb_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-199-SMLAWB--SMLAWT?lang=en#isa_smlawb_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e2b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e2b" />

</div>

###### Encoding for the SMLAWB variant

Applies when `(M == '0')`

<div>

    SMLAWB{<c>}{<q>}  <Rd>, <Rn>, <Rm>, <Ra>

</div>

###### Encoding for the SMLAWT variant

Applies when `(M == '1')`

<div>

    SMLAWT{<c>}{<q>}  <Rd>, <Rn>, <Rm>, <Ra>

</div>

###### Decode for all variants of this encoding

<div>

    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let a : integer = UInt(Ra);
    let m_high : boolean = (M == ‘1’);
    if d == 15 || n == 15 || m == 15 || a == 15 then UnpredictableProcedure(); end;

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ef8?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ef8" />

</div>

###### Encoding for the SMLAWB variant

Applies when `(M == '0')`

<div>

    SMLAWB{<c>}{<q>}  <Rd>, <Rn>, <Rm>, <Ra>

</div>

###### Encoding for the SMLAWT variant

Applies when `(M == '1')`

<div>

    SMLAWT{<c>}{<q>}  <Rd>, <Rn>, <Rm>, <Ra>

</div>

###### Decode for all variants of this encoding

<div>

    if Ra == ‘1111’ then See(“SMULWB, SMULWT”); end;
    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let a : integer = UInt(Ra);
    let m_high : boolean = (M == ‘1’);
    // Armv8-A removes UNPREDICTABLE for R13
    if d == 15 || n == 15 || m == 15 then UnpredictableProcedure(); end;

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_smlawb_c__5">​</a> <a href="" id="isa_smlawb_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_smlawb_qw_option">​</a> <a href="" id="isa_smlawb_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rd\>  
<a href="" id="isa_smlawb_rd">​</a>

Is the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Rn\>  
<a href="" id="isa_smlawb_rn__10">​</a>

Is the first general-purpose source register holding the multiplicand, encoded in the “Rn” field.

<!-- -->

\<Rm\>  
<a href="" id="isa_smlawb_rm__12">​</a>

Is the second general-purpose source register holding the multiplier in the bottom or top half (selected by `<y>`), encoded in the “Rm” field.

<!-- -->

\<Ra\>  
<a href="" id="isa_smlawb_ra">​</a>

Is the third general-purpose source register holding the addend, encoded in the “Ra” field.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let operand2 : bits(16) = if m_high then R(m)[31:16] else R(m)[15:0];
        let result : integer = SInt(R(n)) * SInt(operand2) + (SInt(R(a)) << 16);
        R(d) = result[47:16];
        if (result >> 16) != SInt(R(d)) then  // Signed overflow
            PSTATE.Q = ‘1’;
        end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
