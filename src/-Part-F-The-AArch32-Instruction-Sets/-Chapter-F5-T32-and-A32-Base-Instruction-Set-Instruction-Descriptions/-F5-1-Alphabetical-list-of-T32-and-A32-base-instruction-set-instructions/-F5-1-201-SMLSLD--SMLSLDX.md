##### ​F5.1.201 SMLSLD, SMLSLDX

##### F5.1.201 SMLSLD, SMLSLDX

Signed Multiply Subtract Long Dual

Signed Multiply Subtract Long Dual performs two signed 16 x 16-bit multiplications. It adds the difference of the products to a 64-bit accumulate operand.

Optionally, the instruction can exchange the halfwords of the second operand before performing the arithmetic. This produces top x bottom and bottom x top multiplication.

Overflow is possible during this instruction, but only as a result of the 64-bit addition. This overflow is not detected if it occurs. Instead, the result wraps around modulo 2<sup>64</sup>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-201-SMLSLD--SMLSLDX?lang=en#isa_smlsld_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-201-SMLSLD--SMLSLDX?lang=en#isa_smlsld_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-201-SMLSLD--SMLSLDX?lang=en#isa_smlsld_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-201-SMLSLD--SMLSLDX?lang=en#isa_smlsld_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a8ab?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a8ab" />

</div>

###### Encoding for the SMLSLD variant

Applies when `(M == '0')`

<div>

    SMLSLD{<c>}{<q>}  <RdLo>, <RdHi>, <Rn>, <Rm>

</div>

###### Encoding for the SMLSLDX variant

Applies when `(M == '1')`

<div>

    SMLSLDX{<c>}{<q>}  <RdLo>, <RdHi>, <Rn>, <Rm>

</div>

###### Decode for all variants of this encoding

<div>

    let dLo : integer = UInt(RdLo);
    let dHi : integer = UInt(RdHi);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let m_swap : boolean = (M == ‘1’);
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

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a842?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a842" />

</div>

###### Encoding for the SMLSLD variant

Applies when `(M == '0')`

<div>

    SMLSLD{<c>}{<q>}  <RdLo>, <RdHi>, <Rn>, <Rm>

</div>

###### Encoding for the SMLSLDX variant

Applies when `(M == '1')`

<div>

    SMLSLDX{<c>}{<q>}  <RdLo>, <RdHi>, <Rn>, <Rm>

</div>

###### Decode for all variants of this encoding

<div>

    let dLo : integer = UInt(RdLo);
    let dHi : integer = UInt(RdHi);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let m_swap : boolean = (M == ‘1’);
    if dLo == 15 || dHi == 15 || n == 15 || m == 15 then UnpredictableProcedure(); end;
    // Armv8-A removes UPREDICTABLE for R13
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
<a href="" id="isa_smlsld_c__5">​</a> <a href="" id="isa_smlsld_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_smlsld_qw_option">​</a> <a href="" id="isa_smlsld_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<RdLo\>  
<a href="" id="isa_smlsld_rdlo">​</a>

Is the general-purpose source register holding the lower 32 bits of the addend, and the destination register for the lower 32 bits of the result, encoded in the “RdLo” field.

<!-- -->

\<RdHi\>  
<a href="" id="isa_smlsld_rdhi">​</a>

Is the general-purpose source register holding the upper 32 bits of the addend, and the destination register for the upper 32 bits of the result, encoded in the “RdHi” field.

<!-- -->

\<Rn\>  
<a href="" id="isa_smlsld_rn">​</a>

Is the first general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<Rm\>  
<a href="" id="isa_smlsld_rm">​</a>

Is the second general-purpose source register, encoded in the “Rm” field.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let operand2 : bits(32) = if m_swap then ROR(R(m),16) else R(m);
        let product1 : integer = SInt(R(n)[15:0]) * SInt(operand2[15:0]);
        let product2 : integer = SInt(R(n)[31:16]) * SInt(operand2[31:16]);
        let result : integer = (product1 - product2) + SInt(R(dHi)::R(dLo));
        R(dHi) = result[63:32];
        R(dLo) = result[31:0];
    end;

</div>
