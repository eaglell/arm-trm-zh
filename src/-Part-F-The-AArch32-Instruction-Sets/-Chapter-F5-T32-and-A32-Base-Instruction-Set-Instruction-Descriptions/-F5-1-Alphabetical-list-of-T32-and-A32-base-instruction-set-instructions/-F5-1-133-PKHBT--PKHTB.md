##### ​F5.1.133 PKHBT, PKHTB

##### F5.1.133 PKHBT, PKHTB

Pack Halfword combines one halfword of its first operand with the other halfword of its shifted second operand.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-133-PKHBT--PKHTB?lang=en#isa_pkh_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-133-PKHBT--PKHTB?lang=en#isa_pkh_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-133-PKHBT--PKHTB?lang=en#isa_pkh_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-133-PKHBT--PKHTB?lang=en#isa_pkh_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a164?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a164" />

</div>

###### Encoding for the PKHBT variant

Applies when `(tb == '0')`

<div>

    PKHBT{<c>}{<q>}  {<Rd>, }<Rn>, <Rm> {, LSL #<imm>}

</div>

###### Encoding for the PKHTB variant

Applies when `(tb == '1')`

<div>

    PKHTB{<c>}{<q>}  {<Rd>, }<Rn>, <Rm> {, ASR #<imm>}

</div>

###### Decode for all variants of this encoding

<div>

    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let tbform : boolean = (tb == ‘1’);
    let (shift_t, shift_n) : (SRType, integer) = DecodeImmShift(tb::‘0’, imm5);
    if d == 15 || n == 15 || m == 15 then UnpredictableProcedure(); end;

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b1ac?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b1ac" />

</div>

###### Encoding for the PKHBT variant

Applies when `(tb == '0')`

<div>

    PKHBT{<c>}{<q>}  {<Rd>, }<Rn>, <Rm> {, LSL #<imm>} // (tbform == FALSE)

</div>

###### Encoding for the PKHTB variant

Applies when `(tb == '1')`

<div>

    PKHTB{<c>}{<q>}  {<Rd>, }<Rn>, <Rm> {, ASR #<imm>} // (tbform == TRUE)

</div>

###### Decode for all variants of this encoding

<div>

    if S == ‘1’ || T == ‘1’ then Undefined(); end;
    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let tbform : boolean = (tb == ‘1’);
    let (shift_t, shift_n) : (SRType, integer) = DecodeImmShift(tb::‘0’, imm3::imm2);
    // Armv8-A removes UNPREDICTABLE for R13
    if d == 15 || n == 15 || m == 15 then UnpredictableProcedure(); end;

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_pkh_c__5">​</a> <a href="" id="isa_pkh_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_pkh_qw_option">​</a> <a href="" id="isa_pkh_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rd\>  
<a href="" id="isa_pkh_rd">​</a>

Is the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Rn\>  
<a href="" id="isa_pkh_rn">​</a>

Is the first general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<Rm\>  
<a href="" id="isa_pkh_rm">​</a>

Is the second general-purpose source register, encoded in the “Rm” field.

<!-- -->

\<imm\>  
<a href="" id="isa_pkh_imm__90">​</a>

For the “A1” variants: the shift to apply to the value read from `<Rm>`, encoded in the “imm5” field.

For `PKHBT`, it is one of:

omitted  
No shift, encoded as `'00000'`.

1-31  
Left shift by specified number of bits, encoded as a binary number.

For `PKHTB`, it is one of:

omitted  
Instruction is a pseudo-instruction and is assembled as though `PKHBT{<c>}{<q>} <Rd>, <Rm>, <Rn>` had been written.

1-32  
Arithmetic right shift by specified number of bits. A shift by 32 bits is encoded as `'00000'`. Other shift amounts are encoded as binary numbers.

> #### Note
>
> An assembler can permit `<imm>` = 0 to mean the same thing as omitting the shift, but this is not standard UAL and must not be used for disassembly.

<a href="" id="isa_pkh_imm3_imm2__8">​</a>

For the “T1” variants: the shift to apply to the value read from `<Rm>`, encoded in the “imm3:imm2” field.

For `PKHBT`, it is one of:

omitted  
No shift, encoded as `'00000'`.

1-31  
Left shift by specified number of bits, encoded as a binary number.

For `PKHTB`, it is one of:

omitted  
Instruction is a pseudo-instruction and is assembled as though `PKHBT{<c>}{<q>} <Rd>, <Rm>, <Rn>` had been written.

1-32  
Arithmetic right shift by specified number of bits. A shift by 32 bits is encoded as `'00000'`. Other shift amounts are encoded as binary numbers.

> #### Note
>
> An assembler can permit `<imm>` = 0 to mean the same thing as omitting the shift, but this is not standard UAL and must not be used for disassembly.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let operand2 : bits(32) = Shift{32}(R(m), shift_t, shift_n, PSTATE.C);  // PSTATE.C ignored
        R(d)[15:0]  = if tbform then operand2[15:0] else R(n)[15:0];
        R(d)[31:16] = if tbform then R(n)[31:16]    else operand2[31:16];
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
