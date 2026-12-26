##### ​F5.1.164
RORS (register)

##### F5.1.164 RORS (register)

Rotate Right, setting flags (register) provides the value of the contents of a register rotated by a variable number of bits, and updates the condition flags based on the result. The bits that are rotated off the right end are inserted into the vacated bit positions on the left. The variable number of bits is read from the bottom byte of a register.

This is an alias of <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-114-MOV--MOVS--register-shifted-register-?lang=en#isa_mov_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-114-MOV--MOVS--register-shifted-register-?lang=en#isa_mov_rr">MOV, MOVS (register-shifted register)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-114-MOV--MOVS--register-shifted-register-?lang=en#isa_mov_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-114-MOV--MOVS--register-shifted-register-?lang=en#isa_mov_rr">MOV, MOVS (register-shifted register)</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-114-MOV--MOVS--register-shifted-register-?lang=en#isa_mov_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-114-MOV--MOVS--register-shifted-register-?lang=en#isa_mov_rr">MOV, MOVS (register-shifted register)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-164-RORS--register-?lang=en#isa_rors_mov_rr_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-164-RORS--register-?lang=en#isa_rors_mov_rr_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-164-RORS--register-?lang=en#isa_rors_mov_rr_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-164-RORS--register-?lang=en#isa_rors_mov_rr_iclass_t1">T1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-164-RORS--register-?lang=en#isa_rors_mov_rr_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-164-RORS--register-?lang=en#isa_rors_mov_rr_iclass_t2">T2</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89955?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89955" />

</div>

###### Encoding for the Flag setting variant

<div>

    RORS{<c>}{<q>}  {<Rd>, }<Rm>, <Rs>

</div>

is equivalent to

<div>

    MOVS{<c>}{<q>}  <Rd>, <Rm>, ROR <Rs>

</div>

and is always the preferred disassembly.

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a976?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a976" />

</div>

###### Encoding for the Rotate right variant

<div>

    RORS{<q>}  {<Rdm>, }<Rdm>, <Rs>

</div>

is equivalent to

<div>

    MOVS{<q>}  <Rdm>, <Rdm>, ROR <Rs>

</div>

and is the preferred disassembly when `!InITBlock()`.

###### T2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aaac?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aaac" />

</div>

###### Encoding for the Flag setting variant

<div>

    RORS{<c>}{<q>}  {<Rd>, }<Rm>, <Rs>

</div>

<div>

    RORS.W  {<Rd>, }<Rm>, <Rs> // (!InITBlock() && (UInt(Rd) < 8 && Rd == Rm && UInt(Rs) < 8))

</div>

is equivalent to

<div>

    MOVS{<c>}{<q>}  <Rd>, <Rm>, ROR <Rs>

</div>

and is always the preferred disassembly.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_rors_mov_rr_c__5">​</a> <a href="" id="isa_rors_mov_rr_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_rors_mov_rr_qw_option">​</a> <a href="" id="isa_rors_mov_rr_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rd\>  
<a href="" id="isa_rors_mov_rr_rd">​</a>

Is the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Rm\>  
<a href="" id="isa_rors_mov_rr_rm__3">​</a>

Is the first general-purpose source register, encoded in the “Rm” field.

<!-- -->

\<Rs\>  
<a href="" id="isa_rors_mov_rr_rs__4">​</a>

Is the second general-purpose source register holding a rotate amount in its bottom 8 bits, encoded in the “Rs” field.

<!-- -->

\<Rdm\>  
<a href="" id="isa_rors_mov_rr_rdm__2">​</a>

Is the first general-purpose source register and the destination register, encoded in the “Rdm” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-114-MOV--MOVS--register-shifted-register-?lang=en#isa_mov_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-114-MOV--MOVS--register-shifted-register-?lang=en#isa_mov_rr">MOV, MOVS (register-shifted register)</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-114-MOV--MOVS--register-shifted-register-?lang=en#isa_mov_rr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-114-MOV--MOVS--register-shifted-register-?lang=en#isa_mov_rr">MOV, MOVS (register-shifted register)</a> gives the operational information for this instruction.
