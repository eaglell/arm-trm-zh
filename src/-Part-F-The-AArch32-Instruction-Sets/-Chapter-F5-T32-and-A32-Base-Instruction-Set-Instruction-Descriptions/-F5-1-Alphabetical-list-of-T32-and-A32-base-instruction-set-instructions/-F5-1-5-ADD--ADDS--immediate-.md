##### ​F5.1.5 ADD, ADDS (immediate)

##### F5.1.5 ADD, ADDS (immediate)

Add (immediate) adds an immediate value to a register value, and writes the result to the destination register.

If the destination register is not the PC, the ADDS variant of the instruction updates the condition flags based on the result.

The field descriptions for `<Rd>` identify the encodings where the PC is permitted as the destination register. If the destination register is the PC:

- The ADD variant of the instruction is an interworking branch, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh">Pseudocode description of operations on the AArch32 general-purpose registers and the PC</a>.
- The ADDS variant of the instruction performs an exception return without the use of the stack. Arm deprecates use of this instruction. However, in this case:
  - The PE branches to the address written to the PC, and restores <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a> from SPSR\_\<current_mode\>.
  - The PE checks SPSR\_\<current_mode\> for an illegal return event. See <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-3-Illegal-return-events-from-AArch32-state?lang=en#chdddjdb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-3-Illegal-return-events-from-AArch32-state?lang=en#chdddjdb">Illegal return events from AArch32 state</a>.
  - The instruction is <span class="small">UNDEFINED</span> in Hyp mode.
  - The instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span> in User mode and System mode.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-5-ADD--ADDS--immediate-?lang=en#isa_add_i_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-5-ADD--ADDS--immediate-?lang=en#isa_add_i_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-5-ADD--ADDS--immediate-?lang=en#isa_add_i_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-5-ADD--ADDS--immediate-?lang=en#isa_add_i_iclass_t1">T1</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-5-ADD--ADDS--immediate-?lang=en#isa_add_i_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-5-ADD--ADDS--immediate-?lang=en#isa_add_i_iclass_t2">T2</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-5-ADD--ADDS--immediate-?lang=en#isa_add_i_iclass_t3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-5-ADD--ADDS--immediate-?lang=en#isa_add_i_iclass_t3">T3</a>, and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-5-ADD--ADDS--immediate-?lang=en#isa_add_i_iclass_t4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-5-ADD--ADDS--immediate-?lang=en#isa_add_i_iclass_t4">T4</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8afbb?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8afbb" />

</div>

###### Encoding for the ADD variant

Applies when `(S == '0' && Rn != '11x1')`

<div>

    ADD{<c>}{<q>}  {<Rd>, }<Rn>, #<const>

</div>

###### Encoding for the ADDS variant

Applies when `(S == '1' && Rn != '1101')`

<div>

    ADDS{<c>}{<q>}  {<Rd>, }<Rn>, #<const>

</div>

###### Decode for all variants of this encoding

<div>

    if Rn == ‘1111’ && S == ‘0’ then See(“ADR”); end;
    if Rn == ‘1101’ then See(“ADD (SP plus immediate)”); end;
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

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a897?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a897" />

</div>

###### Encoding

<div>

    ADD<c>{<q>}  <Rd>, <Rn>, #<imm3> // (InITBlock())

</div>

<div>

    ADDS{<q>}  <Rd>, <Rn>, #<imm3> // (Outside IT block)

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

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed899f9?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed899f9" />

</div>

###### Encoding

<div>

    ADD<c>{<q>}  <Rdn>, #<imm8> // (InITBlock() && UInt(imm8) < 8)

</div>

<div>

    ADD<c>{<q>}  {<Rdn>, }<Rdn>, #<imm8> // (Inside IT block, and <Rdn>, <imm8> cannot be represented in T1)

</div>

<div>

    ADDS{<q>}  <Rdn>, #<imm8> // (Outside IT block, and <Rdn>, <imm8> can be represented in T1)

</div>

<div>

    ADDS{<q>}  {<Rdn>, }<Rdn>, #<imm8> // (Outside IT block, and <Rdn>, <imm8> cannot be represented in T1)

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

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed89888?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed89888" />

</div>

###### Encoding for the ADD variant

Applies when `(S == '0')`

<div>

    ADD{<c>}{<q>}  {<Rd>, }<Rn>, #<const>

</div>

<div>

    ADD<c>.W  {<Rd>, }<Rn>, #<const> // (Inside IT block, and <Rd>, <Rn>, <const> can be represented in T1 or T2)

</div>

###### Encoding for the ADDS variant

Applies when `(S == '1' && Rd != '1111')`

<div>

    ADDS{<c>}{<q>}  {<Rd>, }<Rn>, #<const>

</div>

<div>

    ADDS.W  {<Rd>, }<Rn>, #<const> // (Outside IT block, and <Rd>, <Rn>, <const> can be represented in T1 or T2)

</div>

###### Decode for all variants of this encoding

<div>

    if Rd == ‘1111’ && S == ‘1’ then See(“CMN (immediate)”); end;
    if Rn == ‘1101’ then See(“ADD (SP plus immediate)”); end;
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

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aec9?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aec9" />

</div>

###### Encoding

<div>

    ADD{<c>}{<q>}  {<Rd>, }<Rn>, #<imm12> // (<imm12> cannot be represented in T1, T2, or T3)

</div>

<div>

    ADDW{<c>}{<q>}  {<Rd>, }<Rn>, #<imm12> // (<imm12> can be represented in T1, T2, or T3)

</div>

###### Decode for this encoding

<div>

    if Rn == ‘1111’ then See(“ADR”); end;
    if Rn == ‘1101’ then See(“ADD (SP plus immediate)”); end;
    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let setflags : boolean = FALSE;
    let imm32 : bits(32) = ZeroExtend{32}(i::imm3::imm8);
    // Armv8-A removes UNPREDICTABLE for R13
    if d == 15 then UnpredictableProcedure(); end;

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_add_i_c__5">​</a> <a href="" id="isa_add_i_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_add_i_qw_option">​</a> <a href="" id="isa_add_i_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rd\>  
<a href="" id="isa_add_i_rd__7">​</a>

For the “A1” variants: is the general-purpose destination register, encoded in the “Rd” field. If omitted, this register is the same as `<Rn>`. If the PC is used:

- For the ADD variant, the instruction is a branch to the address calculated by the operation. This is an interworking branch, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh">Pseudocode description of operations on the AArch32 general-purpose registers and the PC</a>.
- For the ADDS variant, the instruction performs an exception return, that restores <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a> from SPSR\_\<current_mode\>. Arm deprecates use of this instruction.

<a href="" id="isa_add_i_rd__27">​</a>

For the “T1”, “T3”, and “T4” variants: is the general-purpose destination register, encoded in the “Rd” field. If omitted, this register is the same as `<Rn>`.

<!-- -->

\<Rn\>  
<a href="" id="isa_add_i_rn__24">​</a>

For the “A1” and “T4” variants: is the general-purpose source register, encoded in the “Rn” field. If the SP is used, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-8-ADD--ADDS--SP-plus-immediate-?lang=en#isa_add_sp_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-8-ADD--ADDS--SP-plus-immediate-?lang=en#isa_add_sp_i">ADD (SP plus immediate)</a>. If the PC is used, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-12-ADR?lang=en#isa_adr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-12-ADR?lang=en#isa_adr">ADR</a>.

<a href="" id="isa_add_i_rn__38">​</a>

For the “T1” variants: is the general-purpose source register, encoded in the “Rn” field.

<a href="" id="isa_add_i_rn__44">​</a>

For the “T3” variants: is the general-purpose source register, encoded in the “Rn” field. If the SP is used, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-8-ADD--ADDS--SP-plus-immediate-?lang=en#isa_add_sp_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-8-ADD--ADDS--SP-plus-immediate-?lang=en#isa_add_sp_i">ADD (SP plus immediate)</a>.

<!-- -->

\<const\>  
<a href="" id="isa_add_i_const__14">​</a>

For the “A1” variants: an immediate value. See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-7-General-information-about-the-T32-and-A32-instruction-descriptions/-F1-7-7-Modified-immediate-constants-in-T32-and-A32-instructions?lang=en#babhdajf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-7-General-information-about-the-T32-and-A32-instruction-descriptions/-F1-7-7-Modified-immediate-constants-in-T32-and-A32-instructions?lang=en#babhdajf">Modified immediate constants in A32 instructions</a> for the range of values.

<a href="" id="isa_add_i_i_imm3_imm8">​</a>

For the “T3” variants: an immediate value. See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-7-General-information-about-the-T32-and-A32-instruction-descriptions/-F1-7-7-Modified-immediate-constants-in-T32-and-A32-instructions?lang=en#babghaga" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-7-General-information-about-the-T32-and-A32-instruction-descriptions/-F1-7-7-Modified-immediate-constants-in-T32-and-A32-instructions?lang=en#babghaga">Modified immediate constants in T32 instructions</a> for the range of values.

<!-- -->

\<imm3\>  
<a href="" id="isa_add_i_imm3">​</a>

Is a 3-bit unsigned immediate, in the range 0 to 7, encoded in the “imm3” field.

<!-- -->

\<Rdn\>  
<a href="" id="isa_add_i_rdn">​</a>

Is the general-purpose source and destination register, encoded in the “Rdn” field.

<!-- -->

\<imm8\>  
<a href="" id="isa_add_i_imm8">​</a>

Is a 8-bit unsigned immediate, in the range 0 to 255, encoded in the “imm8” field.

<!-- -->

\<imm12\>  
<a href="" id="isa_add_i_i_imm3_imm8__3">​</a>

Is a 12-bit unsigned immediate, in the range 0 to 4095, encoded in the “i:imm3:imm8” field.

When multiple encodings of the same length are available for an instruction, encoding T3 is preferred to encoding T4 (if encoding T4 is required, use the `ADDW` syntax). Encoding T1 is preferred to encoding T2 if `<Rd>` is specified and encoding T2 is preferred to encoding T1 if `<Rd>` is omitted.

###### Operation

<div>

    if CurrentInstrSet() == InstrSet_A32 then
        if ConditionPassed() then
            EncodingSpecificOperations();
            let (result, nzcv) : (bits(32), bits(4)) = AddWithCarry{32}(R(n), imm32, ‘0’);
            if d == 15 then          // Can only occur for A32 encoding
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
    else
        if ConditionPassed() then
            EncodingSpecificOperations();
            let (result, nzcv) : (bits(32), bits(4)) = AddWithCarry{32}(R(n), imm32, ‘0’);
            R(d) = result;
            if setflags then
                PSTATE.[N,Z,C,V] = nzcv;
            end;
        end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
