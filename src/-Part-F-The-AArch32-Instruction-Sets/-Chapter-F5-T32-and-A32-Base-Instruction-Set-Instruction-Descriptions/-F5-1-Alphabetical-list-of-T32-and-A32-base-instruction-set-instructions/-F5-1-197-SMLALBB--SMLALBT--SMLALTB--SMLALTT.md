##### ​F5.1.197
SMLALBB, SMLALBT, SMLALTB, SMLALTT

##### F5.1.197 SMLALBB, SMLALBT, SMLALTB, SMLALTT

Signed Multiply Accumulate Long (halfwords)

Signed Multiply Accumulate Long (halfwords) multiplies two signed 16-bit values to produce a 32-bit value, and accumulates this with a 64-bit value. The multiply acts on two signed 16-bit quantities, taken from either the bottom or the top half of their respective source registers. The other halves of these source registers are ignored. The 32-bit product is sign-extended and accumulated with a 64-bit accumulate value.

Overflow is possible during this instruction, but only as a result of the 64-bit addition. This overflow is not detected if it occurs. Instead, the result wraps around modulo 2<sup>64</sup>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-197-SMLALBB--SMLALBT--SMLALTB--SMLALTT?lang=en#isa_smlalbb_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-197-SMLALBB--SMLALBT--SMLALTB--SMLALTT?lang=en#isa_smlalbb_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-197-SMLALBB--SMLALBT--SMLALTB--SMLALTT?lang=en#isa_smlalbb_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-197-SMLALBB--SMLALBT--SMLALTB--SMLALTT?lang=en#isa_smlalbb_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a0dc?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a0dc" />

</div>

###### Encoding for the SMLALBB variant

Applies when `(M == '0' && N == '0')`

<div>

    SMLALBB{<c>}{<q>}  <RdLo>, <RdHi>, <Rn>, <Rm>

</div>

###### Encoding for the SMLALBT variant

Applies when `(M == '1' && N == '0')`

<div>

    SMLALBT{<c>}{<q>}  <RdLo>, <RdHi>, <Rn>, <Rm>

</div>

###### Encoding for the SMLALTB variant

Applies when `(M == '0' && N == '1')`

<div>

    SMLALTB{<c>}{<q>}  <RdLo>, <RdHi>, <Rn>, <Rm>

</div>

###### Encoding for the SMLALTT variant

Applies when `(M == '1' && N == '1')`

<div>

    SMLALTT{<c>}{<q>}  <RdLo>, <RdHi>, <Rn>, <Rm>

</div>

###### Decode for all variants of this encoding

<div>

    let dLo : integer = UInt(RdLo);
    let dHi : integer = UInt(RdHi);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let n_index : integer = UInt(N);
    let m_index : integer = UInt(M);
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

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a991?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a991" />

</div>

###### Encoding for the SMLALBB variant

Applies when `(N == '0' && M == '0')`

<div>

    SMLALBB{<c>}{<q>}  <RdLo>, <RdHi>, <Rn>, <Rm>

</div>

###### Encoding for the SMLALBT variant

Applies when `(N == '0' && M == '1')`

<div>

    SMLALBT{<c>}{<q>}  <RdLo>, <RdHi>, <Rn>, <Rm>

</div>

###### Encoding for the SMLALTB variant

Applies when `(N == '1' && M == '0')`

<div>

    SMLALTB{<c>}{<q>}  <RdLo>, <RdHi>, <Rn>, <Rm>

</div>

###### Encoding for the SMLALTT variant

Applies when `(N == '1' && M == '1')`

<div>

    SMLALTT{<c>}{<q>}  <RdLo>, <RdHi>, <Rn>, <Rm>

</div>

###### Decode for all variants of this encoding

<div>

    let dLo : integer = UInt(RdLo);
    let dHi : integer = UInt(RdHi);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let n_index : integer = UInt(N);
    let m_index : integer = UInt(M);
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
<a href="" id="isa_smlalbb_c__5">​</a> <a href="" id="isa_smlalbb_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_smlalbb_qw_option">​</a> <a href="" id="isa_smlalbb_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<RdLo\>  
<a href="" id="isa_smlalbb_rdlo">​</a>

Is the general-purpose source register holding the lower 32 bits of the addend, and the destination register for the lower 32 bits of the result, encoded in the “RdLo” field.

<!-- -->

\<RdHi\>  
<a href="" id="isa_smlalbb_rdhi">​</a>

Is the general-purpose source register holding the upper 32 bits of the addend, and the destination register for the upper 32 bits of the result, encoded in the “RdHi” field.

<!-- -->

\<Rn\>  
<a href="" id="isa_smlalbb_rn__11">​</a>

For the “A1” variants: is the first general-purpose source register holding the multiplicand in the bottom or top half (selected by `<x>`), encoded in the “Rn” field.

<a href="" id="isa_smlalbb_rn__46">​</a>

For the “T1” variants: is the first general-purpose source register holding the multiplicand in the bottom or top half (selected by \<x\>), encoded in the “Rn” field.

<!-- -->

\<Rm\>  
<a href="" id="isa_smlalbb_rm__13">​</a>

For the “A1” variants: is the second general-purpose source register holding the multiplier in the bottom or top half (selected by `<y>`), encoded in the “Rm” field.

<a href="" id="isa_smlalbb_rm__25">​</a>

For the “T1” variants: is the second general-purpose source register holding the multiplier in the bottom or top half (selected by \<x\>), encoded in the “Rm” field.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let operand1 : bits(16) = GetElem{16, 32}(R(n), n_index);
        let operand2 : bits(16) = GetElem{16, 32}(R(m), m_index);
        let result : integer = SInt(operand1) * SInt(operand2) + SInt(R(dHi)::R(dLo));
        R(dHi) = result[63:32];
        R(dLo) = result[31:0];
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
