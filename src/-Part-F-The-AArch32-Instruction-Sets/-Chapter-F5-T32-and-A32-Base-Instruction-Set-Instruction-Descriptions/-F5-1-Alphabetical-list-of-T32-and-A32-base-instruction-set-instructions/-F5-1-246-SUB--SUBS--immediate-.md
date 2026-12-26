##### ​F5.1.246 SUB, SUBS (immediate)

##### F5.1.246 SUB, SUBS (immediate)

Subtract (immediate) subtracts an immediate value from a register value, and writes the result to the destination register.

If the destination register is not the PC, the SUBS variant of the instruction updates the condition flags based on the result.

The field descriptions for `<Rd>` identify the encodings where the PC is permitted as the destination register. If the destination register is the PC:

- The SUB variant of the instruction is an interworking branch, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh">Pseudocode description of operations on the AArch32 general-purpose registers and the PC</a>.
- The SUBS variant of the instruction performs an exception return without the use of the stack. In this case:
  - The PE branches to the address written to the PC, and restores <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a> from SPSR\_\<current_mode\>.
  - The PE checks SPSR\_\<current_mode\> for an illegal return event. See <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-3-Illegal-return-events-from-AArch32-state?lang=en#chdddjdb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-3-Illegal-return-events-from-AArch32-state?lang=en#chdddjdb">Illegal return events from AArch32 state</a>.
  - The instruction is <span class="small">UNDEFINED</span> in Hyp mode, except for encoding T5 with `<imm8>` set to zero, which is the encoding for the `ERET` instruction, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-52-ERET?lang=en#isa_eret_a32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-52-ERET?lang=en#isa_eret_a32">ERET</a>.
  - The instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span> in User mode and System mode.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-246-SUB--SUBS--immediate-?lang=en#isa_sub_i_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-246-SUB--SUBS--immediate-?lang=en#isa_sub_i_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-246-SUB--SUBS--immediate-?lang=en#isa_sub_i_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-246-SUB--SUBS--immediate-?lang=en#isa_sub_i_iclass_t1">T1</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-246-SUB--SUBS--immediate-?lang=en#isa_sub_i_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-246-SUB--SUBS--immediate-?lang=en#isa_sub_i_iclass_t2">T2</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-246-SUB--SUBS--immediate-?lang=en#isa_sub_i_iclass_t3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-246-SUB--SUBS--immediate-?lang=en#isa_sub_i_iclass_t3">T3</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-246-SUB--SUBS--immediate-?lang=en#isa_sub_i_iclass_t4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-246-SUB--SUBS--immediate-?lang=en#isa_sub_i_iclass_t4">T4</a>, and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-246-SUB--SUBS--immediate-?lang=en#isa_sub_i_iclass_t5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-246-SUB--SUBS--immediate-?lang=en#isa_sub_i_iclass_t5">T5</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a0f0?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a0f0" />

</div>

###### Encoding for the SUB variant

Applies when `(S == '0' && Rn != '11x1')`

<div>

    SUB{<c>}{<q>}  {<Rd>, }<Rn>, #<const>

</div>

###### Encoding for the SUBS variant

Applies when `(S == '1' && Rn != '1101')`

<div>

    SUBS{<c>}{<q>}  {<Rd>, }<Rn>, #<const>

</div>

###### Decode for all variants of this encoding

<div>

    if Rn == ‘1111’ && S == ‘0’ then See(“ADR”); end;
    if Rn == ‘1101’ then See(“SUB (SP minus immediate)”); end;
    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let setflags : boolean = (S == ‘1’);
    let imm32 : bits(32) = A32ExpandImm(imm12);

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a433?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a433" />

</div>

###### Encoding

<div>

    SUB<c>{<q>}  <Rd>, <Rn>, #<imm3> // (InITBlock())

</div>

<div>

    SUBS{<q>}  <Rd>, <Rn>, #<imm3> // (Outside IT block)

</div>

###### Decode for this encoding

<div>

    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let setflags : boolean = !InITBlock();
    let imm32 : bits(32) = ZeroExtend{32}(imm3);

</div>

###### T2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8acb2?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8acb2" />

</div>

###### Encoding

<div>

    SUB<c>{<q>}  <Rdn>, #<imm8> // (InITBlock() && UInt(Rdn) < 8 && UInt(imm8) < 8)

</div>

<div>

    SUB<c>{<q>}  {<Rdn>, }<Rdn>, #<imm8> // (Inside IT block, and <Rdn>, <imm8> cannot be represented in T1)

</div>

<div>

    SUBS{<q>}  <Rdn>, #<imm8> // (Outside IT block, and <Rdn>, <imm8> can be represented in T1)

</div>

<div>

    SUBS{<q>}  {<Rdn>, }<Rdn>, #<imm8> // (Outside IT block, and <Rdn>, <imm8> cannot be represented in T1)

</div>

###### Decode for this encoding

<div>

    let d : integer = UInt(Rdn);
    let n : integer = UInt(Rdn);
    let setflags : boolean = !InITBlock();
    let imm32 : bits(32) = ZeroExtend{32}(imm8);

</div>

###### T3

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a3aa?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a3aa" />

</div>

###### Encoding for the SUB variant

Applies when `(S == '0')`

<div>

    SUB{<c>}{<q>}  {<Rd>, }<Rn>, #<const>

</div>

<div>

    SUB<c>.W  {<Rd>, }<Rn>, #<const> // (Inside IT block, and <Rd>, <Rn>, <const> can be represented in T1 or T2)

</div>

###### Encoding for the SUBS variant

Applies when `(S == '1' && Rd != '1111')`

<div>

    SUBS{<c>}{<q>}  {<Rd>, }<Rn>, #<const>

</div>

<div>

    SUBS.W  {<Rd>, }<Rn>, #<const> // (Outside IT block, and <Rd>, <Rn>, <const> can be represented in T1 or T2)

</div>

###### Decode for all variants of this encoding

<div>

    if Rd == ‘1111’ && S == ‘1’ then See(“CMP (immediate)”); end;
    if Rn == ‘1101’ then See(“SUB (SP minus immediate)”); end;
    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let setflags : boolean = (S == ‘1’);
    let imm32 : bits(32) = T32ExpandImm(i::imm3::imm8);
    // Armv8-A removes UNPREDICTABLE for R13
    if (d == 15 && !setflags) || n == 15 then UnpredictableProcedure(); end;

</div>

###### T4

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ac0?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ac0" />

</div>

###### Encoding

<div>

    SUB{<c>}{<q>}  {<Rd>, }<Rn>, #<imm12> // (<imm12> cannot be represented in T1, T2, or T3)

</div>

<div>

    SUBW{<c>}{<q>}  {<Rd>, }<Rn>, #<imm12> // (<imm12> can be represented in T1, T2, or T3)

</div>

###### Decode for this encoding

<div>

    if Rn == ‘1111’ then See(“ADR”); end;
    if Rn == ‘1101’ then See(“SUB (SP minus immediate)”); end;
    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let setflags : boolean = FALSE;
    let imm32 : bits(32) = ZeroExtend{32}(i::imm3::imm8);
    // Armv8-A removes UNPREDICTABLE for R13
    if d == 15 then UnpredictableProcedure(); end;

</div>

###### T5

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a93b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a93b" />

</div>

###### Encoding

Applies when `(!(Rn == '1110' && imm8 == '00000000'))`

<div>

    SUBS{<c>}{<q>}  PC, LR, #<imm8>

</div>

###### Decode for this encoding

<div>

    if Rn == ‘1110’ && IsZero(imm8) then See(“ERET”); end;
    let d : integer = 15;
    let n : integer = UInt(Rn);
    let setflags : boolean = TRUE;
    let imm32 : bits(32) = ZeroExtend{32}(imm8);
    if n != 14 then UnpredictableProcedure(); end;
    if InITBlock() && !LastInITBlock() then UnpredictableProcedure(); end;

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>, and particularly <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-30-CONSTRAINED-UNPREDICTABLE-behavior-for-T32-and-A32-System-instructions-in-the-base-instruction-set?lang=en#cegcdcga" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-30-CONSTRAINED-UNPREDICTABLE-behavior-for-T32-and-A32-System-instructions-in-the-base-instruction-set?lang=en#cegcdcga">SUBS PC. LR and related instructions (A32)</a> and <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-30-CONSTRAINED-UNPREDICTABLE-behavior-for-T32-and-A32-System-instructions-in-the-base-instruction-set?lang=en#cegdjhbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-30-CONSTRAINED-UNPREDICTABLE-behavior-for-T32-and-A32-System-instructions-in-the-base-instruction-set?lang=en#cegdjhbd">SUBS PC, LR and related instructions (T32)</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_sub_i_c__5">​</a> <a href="" id="isa_sub_i_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_sub_i_qw_option">​</a> <a href="" id="isa_sub_i_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rd\>  
<a href="" id="isa_sub_i_rd__21">​</a>

For the “A1” variants: is the general-purpose destination register, encoded in the “Rd” field. If omitted, this register is the same as `<Rn>`. If the PC is used:

- For the SUB variant, the instruction is a branch to the address calculated by the operation. This is an interworking branch, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh">Pseudocode description of operations on the AArch32 general-purpose registers and the PC</a>.
- For the SUBS variant, the instruction performs an exception return, that restores <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a> from SPSR\_\<current_mode\>. Arm deprecates use of this instruction unless `<Rn>` is the LR.

<a href="" id="isa_sub_i_rd__27">​</a>

For the “T1”, “T3”, and “T4” variants: is the general-purpose destination register, encoded in the “Rd” field. If omitted, this register is the same as `<Rn>`.

<!-- -->

\<Rn\>  
<a href="" id="isa_sub_i_rn__23">​</a>

For the “A1” and “T4” variants: is the general-purpose source register, encoded in the “Rn” field. If the SP is used, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-249-SUB--SUBS--SP-minus-immediate-?lang=en#isa_sub_sp_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-249-SUB--SUBS--SP-minus-immediate-?lang=en#isa_sub_sp_i">SUB (SP minus immediate)</a>. If the PC is used, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-12-ADR?lang=en#isa_adr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-12-ADR?lang=en#isa_adr">ADR</a>.

<a href="" id="isa_sub_i_rn__38">​</a>

For the “T1” variants: is the general-purpose source register, encoded in the “Rn” field.

<a href="" id="isa_sub_i_rn__45">​</a>

For the “T3” variants: is the general-purpose source register, encoded in the “Rn” field. If the SP is used, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-249-SUB--SUBS--SP-minus-immediate-?lang=en#isa_sub_sp_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-249-SUB--SUBS--SP-minus-immediate-?lang=en#isa_sub_sp_i">SUB (SP minus immediate)</a>.

<!-- -->

\<const\>  
<a href="" id="isa_sub_i_const__14">​</a>

For the “A1” variants: an immediate value. See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-7-General-information-about-the-T32-and-A32-instruction-descriptions/-F1-7-7-Modified-immediate-constants-in-T32-and-A32-instructions?lang=en#babhdajf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-7-General-information-about-the-T32-and-A32-instruction-descriptions/-F1-7-7-Modified-immediate-constants-in-T32-and-A32-instructions?lang=en#babhdajf">Modified immediate constants in A32 instructions</a> for the range of values.

<a href="" id="isa_sub_i_i_imm3_imm8">​</a>

For the “T3” variants: an immediate value. See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-7-General-information-about-the-T32-and-A32-instruction-descriptions/-F1-7-7-Modified-immediate-constants-in-T32-and-A32-instructions?lang=en#babghaga" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-7-General-information-about-the-T32-and-A32-instruction-descriptions/-F1-7-7-Modified-immediate-constants-in-T32-and-A32-instructions?lang=en#babghaga">Modified immediate constants in T32 instructions</a> for the range of values.

<!-- -->

\<imm3\>  
<a href="" id="isa_sub_i_imm3">​</a>

Is a 3-bit unsigned immediate, in the range 0 to 7, encoded in the “imm3” field.

<!-- -->

\<Rdn\>  
<a href="" id="isa_sub_i_rdn">​</a>

Is the general-purpose source and destination register, encoded in the “Rdn” field.

<!-- -->

\<imm8\>  
<a href="" id="isa_sub_i_imm8__2">​</a>

For the “T2” variants: is a 8-bit unsigned immediate, in the range 0 to 255, encoded in the “imm8” field.

<a href="" id="isa_sub_i_imm8__5">​</a>

For the “T5” variant: is a 8-bit unsigned immediate, in the range 0 to 255, encoded in the “imm8” field. If `<Rn>` is the LR, and zero is used, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-157-ERET?lang=en#isa_eret" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-157-ERET?lang=en#isa_eret">ERET</a>.

<!-- -->

\<imm12\>  
<a href="" id="isa_sub_i_i_imm3_imm8__3">​</a>

Is a 12-bit unsigned immediate, in the range 0 to 4095, encoded in the “i:imm3:imm8” field.

In the T32 instruction set, `MOVS{<c>}{<q>} PC, LR` is a pseudo-instruction for `SUBS{<c>}{<q>} PC, LR, #0`.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let (result, nzcv) : (bits(32), bits(4)) = AddWithCarry{32}(R(n), NOT(imm32), ‘1’);
        if d == 15 then
            if setflags then
                ALUExceptionReturn(result);
            else
                ALUWritePC(result);
            end;
        else
            R(d) = result;
            if setflags then
                PSTATE.[N,Z,C,V] = nzcv;
            end;
        end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
