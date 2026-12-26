##### ​F5.1.249 SUB,
SUBS (SP minus immediate)

##### F5.1.249 SUB, SUBS (SP minus immediate)

Subtract from SP (immediate) subtracts an immediate value from the SP value, and writes the result to the destination register.

If the destination register is not the PC, the SUBS variant of the instruction updates the condition flags based on the result.

The field descriptions for `<Rd>` identify the encodings where the PC is permitted as the destination register. If the destination register is the PC:

- The SUB variant of the instruction is an interworking branch, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh">Pseudocode description of operations on the AArch32 general-purpose registers and the PC</a>.
- The SUBS variant of the instruction performs an exception return without the use of the stack. Arm deprecates use of this instruction. However, in this case:
  - The PE branches to the address written to the PC, and restores <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a> from SPSR\_\<current_mode\>.
  - The PE checks SPSR\_\<current_mode\> for an illegal return event. See <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-3-Illegal-return-events-from-AArch32-state?lang=en#chdddjdb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-3-Illegal-return-events-from-AArch32-state?lang=en#chdddjdb">Illegal return events from AArch32 state</a>.
  - The instruction is <span class="small">UNDEFINED</span> in Hyp mode.
  - The instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span> in User mode and System mode.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-249-SUB--SUBS--SP-minus-immediate-?lang=en#isa_sub_sp_i_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-249-SUB--SUBS--SP-minus-immediate-?lang=en#isa_sub_sp_i_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-249-SUB--SUBS--SP-minus-immediate-?lang=en#isa_sub_sp_i_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-249-SUB--SUBS--SP-minus-immediate-?lang=en#isa_sub_sp_i_iclass_t1">T1</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-249-SUB--SUBS--SP-minus-immediate-?lang=en#isa_sub_sp_i_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-249-SUB--SUBS--SP-minus-immediate-?lang=en#isa_sub_sp_i_iclass_t2">T2</a>, and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-249-SUB--SUBS--SP-minus-immediate-?lang=en#isa_sub_sp_i_iclass_t3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-249-SUB--SUBS--SP-minus-immediate-?lang=en#isa_sub_sp_i_iclass_t3">T3</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af89?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af89" />

</div>

###### Encoding for the SUB variant

Applies when `(S == '0')`

<div>

    SUB{<c>}{<q>}  {<Rd>, }SP, #<const>

</div>

###### Encoding for the SUBS variant

Applies when `(S == '1')`

<div>

    SUBS{<c>}{<q>}  {<Rd>, }SP, #<const>

</div>

###### Decode for all variants of this encoding

<div>

    let d : integer = UInt(Rd);
    let setflags : boolean = (S == ‘1’);
    let imm32 : bits(32) = A32ExpandImm(imm12);

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a869?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a869" />

</div>

###### Encoding

<div>

    SUB{<c>}{<q>}  {SP, }SP, #<imm7>

</div>

###### Decode for this encoding

<div>

    let d : integer = 13;
    let setflags : boolean = FALSE;
    let imm32 : bits(32) = ZeroExtend{32}(imm7::‘00’);

</div>

###### T2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a9d7?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a9d7" />

</div>

###### Encoding for the SUB variant

Applies when `(S == '0')`

<div>

    SUB{<c>}{<q>}  {<Rd>, }SP, #<const>

</div>

<div>

    SUB{<c>}.W  {<Rd>, }SP, #<const> // (<Rd>, <const> can be represented in T1)

</div>

###### Encoding for the SUBS variant

Applies when `(S == '1' && Rd != '1111')`

<div>

    SUBS{<c>}{<q>}  {<Rd>, }SP, #<const>

</div>

###### Decode for all variants of this encoding

<div>

    if Rd == ‘1111’ && S == ‘1’ then See(“CMP (immediate)”); end;
    let d : integer = UInt(Rd);
    let setflags : boolean = (S == ‘1’);
    let imm32 : bits(32) = T32ExpandImm(i::imm3::imm8);
    if d == 15 && !setflags then UnpredictableProcedure(); end;

</div>

###### T3

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed898d5?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed898d5" />

</div>

###### Encoding

<div>

    SUB{<c>}{<q>}  {<Rd>, }SP, #<imm12> // (<imm12> cannot be represented in T1, T2, or T3)

</div>

<div>

    SUBW{<c>}{<q>}  {<Rd>, }SP, #<imm12> // (<imm12> can be represented in T1, T2, or T3)

</div>

###### Decode for this encoding

<div>

    let d : integer = UInt(Rd);
    let setflags : boolean = FALSE;
    let imm32 : bits(32) = ZeroExtend{32}(i::imm3::imm8);
    if d == 15 then UnpredictableProcedure(); end;

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_sub_sp_i_c__5">​</a> <a href="" id="isa_sub_sp_i_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_sub_sp_i_qw_option">​</a> <a href="" id="isa_sub_sp_i_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rd\>  
<a href="" id="isa_sub_sp_i_rd__22">​</a>

For the “A1” variants: is the general-purpose destination register, encoded in the “Rd” field. If omitted, this register is the SP. If the PC is used:

- For the SUB variant, the instruction is a branch to the address calculated by the operation. This is an interworking branch, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh">Pseudocode description of operations on the AArch32 general-purpose registers and the PC</a>.
- For the SUBS variant, the instruction performs an exception return, that restores <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a> from SPSR\_\<current_mode\>. Arm deprecates use of this instruction unless `<Rn>` is the LR.

<a href="" id="isa_sub_sp_i_rd__28">​</a>

For the “T2” and “T3” variants: is the general-purpose destination register, encoded in the “Rd” field. If omitted, this register is the SP.

<!-- -->

\<const\>  
<a href="" id="isa_sub_sp_i_const__14">​</a>

For the “A1” variants: an immediate value. See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-7-General-information-about-the-T32-and-A32-instruction-descriptions/-F1-7-7-Modified-immediate-constants-in-T32-and-A32-instructions?lang=en#babhdajf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-7-General-information-about-the-T32-and-A32-instruction-descriptions/-F1-7-7-Modified-immediate-constants-in-T32-and-A32-instructions?lang=en#babhdajf">Modified immediate constants in A32 instructions</a> for the range of values.

<a href="" id="isa_sub_sp_i_i_imm3_imm8">​</a>

For the “T2” variants: an immediate value. See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-7-General-information-about-the-T32-and-A32-instruction-descriptions/-F1-7-7-Modified-immediate-constants-in-T32-and-A32-instructions?lang=en#babghaga" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-7-General-information-about-the-T32-and-A32-instruction-descriptions/-F1-7-7-Modified-immediate-constants-in-T32-and-A32-instructions?lang=en#babghaga">Modified immediate constants in T32 instructions</a> for the range of values.

<!-- -->

SP  
<a href="" id="isa_sub_sp_i_sp__2">​</a>

Is the stack pointer.

<!-- -->

\<imm7\>  
<a href="" id="isa_sub_sp_i_imm7">​</a>

Is the unsigned immediate, a multiple of 4, in the range 0 to 508, encoded in the “imm7” field as \<imm7\>/4.

<!-- -->

\<imm12\>  
<a href="" id="isa_sub_sp_i_i_imm3_imm8__3">​</a>

Is a 12-bit unsigned immediate, in the range 0 to 4095, encoded in the “i:imm3:imm8” field.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let (result, nzcv) : (bits(32), bits(4)) = AddWithCarry{32}(R(13), NOT(imm32), ‘1’);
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

</div>
