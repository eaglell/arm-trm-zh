##### ​F5.1.195 SMLAD, SMLADX

##### F5.1.195 SMLAD, SMLADX

Signed Multiply Accumulate Dual performs two signed 16 x 16-bit multiplications. It adds the products to a 32-bit accumulate operand.

Optionally, the instruction can exchange the halfwords of the second operand before performing the arithmetic. This produces top x bottom and bottom x top multiplication.

This instruction sets <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a>.Q to 1 if the accumulate operation overflows. Overflow cannot occur during the multiplications.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-195-SMLAD--SMLADX?lang=en#isa_smlad_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-195-SMLAD--SMLADX?lang=en#isa_smlad_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-195-SMLAD--SMLADX?lang=en#isa_smlad_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-195-SMLAD--SMLADX?lang=en#isa_smlad_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a210?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a210" />

</div>

###### Encoding for the SMLAD variant

Applies when `(M == '0')`

<div>

    SMLAD{<c>}{<q>}  <Rd>, <Rn>, <Rm>, <Ra>

</div>

###### Encoding for the SMLADX variant

Applies when `(M == '1')`

<div>

    SMLADX{<c>}{<q>}  <Rd>, <Rn>, <Rm>, <Ra>

</div>

###### Decode for all variants of this encoding

<div>

    if Ra == ‘1111’ then See(“SMUAD”); end;
    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let a : integer = UInt(Ra);
    let m_swap : boolean = (M == ‘1’);
    if d == 15 || n == 15 || m == 15 then UnpredictableProcedure(); end;

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad3b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad3b" />

</div>

###### Encoding for the SMLAD variant

Applies when `(M == '0')`

<div>

    SMLAD{<c>}{<q>}  <Rd>, <Rn>, <Rm>, <Ra>

</div>

###### Encoding for the SMLADX variant

Applies when `(M == '1')`

<div>

    SMLADX{<c>}{<q>}  <Rd>, <Rn>, <Rm>, <Ra>

</div>

###### Decode for all variants of this encoding

<div>

    if Ra == ‘1111’ then See(“SMUAD”); end;
    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let a : integer = UInt(Ra);
    let m_swap : boolean = (M == ‘1’);
    // Armv8-A removes UNPREDICTABLE for R13
    if d == 15 || n == 15 || m == 15 then UnpredictableProcedure(); end;

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_smlad_c__5">​</a> <a href="" id="isa_smlad_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_smlad_qw_option">​</a> <a href="" id="isa_smlad_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rd\>  
<a href="" id="isa_smlad_rd">​</a>

Is the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Rn\>  
<a href="" id="isa_smlad_rn">​</a>

Is the first general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<Rm\>  
<a href="" id="isa_smlad_rm">​</a>

Is the second general-purpose source register, encoded in the “Rm” field.

<!-- -->

\<Ra\>  
<a href="" id="isa_smlad_ra">​</a>

Is the third general-purpose source register holding the addend, encoded in the “Ra” field.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let operand2 : bits(32) = if m_swap then ROR(R(m),16) else R(m);
        let product1 : integer = SInt(R(n)[15:0]) * SInt(operand2[15:0]);
        let product2 : integer = SInt(R(n)[31:16]) * SInt(operand2[31:16]);
        let result : integer = product1 + product2 + SInt(R(a));
        R(d) = result[31:0];
        if result != SInt(result[31:0]) then  // Signed overflow
            PSTATE.Q = ‘1’;
        end;
    end;

</div>
