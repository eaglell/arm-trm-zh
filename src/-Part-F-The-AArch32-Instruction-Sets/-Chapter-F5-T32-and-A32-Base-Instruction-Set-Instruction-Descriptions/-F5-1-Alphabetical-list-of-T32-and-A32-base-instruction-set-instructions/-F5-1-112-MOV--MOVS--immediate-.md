##### ​F5.1.112 MOV, MOVS (immediate)

##### F5.1.112 MOV, MOVS (immediate)

Move (immediate) writes an immediate value to the destination register.

If the destination register is not the PC, the MOVS variant of the instruction updates the condition flags based on the result.

The field descriptions for `<Rd>` identify the encodings where the PC is permitted as the destination register. Arm deprecates any use of these encodings. However, when the destination register is the PC:

- The MOV variant of the instruction is an interworking branch, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh">Pseudocode description of operations on the AArch32 general-purpose registers and the PC</a>.
- The MOVS variant of the instruction performs an exception return without the use of the stack. In this case:
  - The PE branches to the address written to the PC, and restores <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a> from SPSR\_\<current_mode\>.
  - The PE checks SPSR\_\<current_mode\> for an illegal return event. See <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-3-Illegal-return-events-from-AArch32-state?lang=en#chdddjdb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-3-Illegal-return-events-from-AArch32-state?lang=en#chdddjdb">Illegal return events from AArch32 state</a>.
  - The instruction is <span class="small">UNDEFINED</span> in Hyp mode.
  - The instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span> in User mode and System mode.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-112-MOV--MOVS--immediate-?lang=en#isa_mov_i_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-112-MOV--MOVS--immediate-?lang=en#isa_mov_i_iclass_a1">A1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-112-MOV--MOVS--immediate-?lang=en#isa_mov_i_iclass_a2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-112-MOV--MOVS--immediate-?lang=en#isa_mov_i_iclass_a2">A2</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-112-MOV--MOVS--immediate-?lang=en#isa_mov_i_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-112-MOV--MOVS--immediate-?lang=en#isa_mov_i_iclass_t1">T1</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-112-MOV--MOVS--immediate-?lang=en#isa_mov_i_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-112-MOV--MOVS--immediate-?lang=en#isa_mov_i_iclass_t2">T2</a>, and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-112-MOV--MOVS--immediate-?lang=en#isa_mov_i_iclass_t3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-112-MOV--MOVS--immediate-?lang=en#isa_mov_i_iclass_t3">T3</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a0a9?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a0a9" />

</div>

###### Encoding for the MOV variant

Applies when `(S == '0')`

<div>

    MOV{<c>}{<q>}  <Rd>, #<const>

</div>

###### Encoding for the MOVS variant

Applies when `(S == '1')`

<div>

    MOVS{<c>}{<q>}  <Rd>, #<const>

</div>

###### Decode for all variants of this encoding

<div>

    let d : integer = UInt(Rd);
    let setflags : boolean = (S == ‘1’);
    let (imm32, carry) : (bits(32), bit) = A32ExpandImm_C(imm12, PSTATE.C);

</div>

###### A2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a4a5?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a4a5" />

</div>

###### Encoding

<div>

    MOV{<c>}{<q>}  <Rd>, #<imm16> // (<imm16> can not be represented in A1)

</div>

<div>

    MOVW{<c>}{<q>}  <Rd>, #<imm16> // (<imm16> can be represented in A1)

</div>

###### Decode for this encoding

<div>

    let d : integer = UInt(Rd);
    let setflags : boolean = FALSE;
    let imm32 : bits(32) = ZeroExtend{32}(imm4::imm12);
    let carry : bit = ARBITRARY : bit;
    if d == 15 then UnpredictableProcedure(); end;

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a156?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a156" />

</div>

###### Encoding

<div>

    MOV<c>{<q>}  <Rd>, #<imm8> // (InITBlock())

</div>

<div>

    MOVS{<q>}  <Rd>, #<imm8> // (Outside IT block)

</div>

###### Decode for this encoding

<div>

    let d : integer = UInt(Rd);
    let setflags : boolean = !InITBlock();
    let imm32 : bits(32) = ZeroExtend{32}(imm8);
    let carry : bit = PSTATE.C;

</div>

###### T2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a6b1?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a6b1" />

</div>

###### Encoding for the MOV variant

Applies when `(S == '0')`

<div>

    MOV{<c>}{<q>}  <Rd>, #<const>

</div>

<div>

    MOV<c>.W  <Rd>, #<const> // (Inside IT block, and <Rd>, <const> can be represented in T1)

</div>

###### Encoding for the MOVS variant

Applies when `(S == '1')`

<div>

    MOVS{<c>}{<q>}  <Rd>, #<const>

</div>

<div>

    MOVS.W  <Rd>, #<const> // (Outside IT block, and <Rd>, <const> can be represented in T1)

</div>

###### Decode for all variants of this encoding

<div>

    let d : integer = UInt(Rd);
    let setflags : boolean = (S == ‘1’);
    let (imm32, carry) : (bits(32), bit) = T32ExpandImm_C(i::imm3::imm8, PSTATE.C);
    // Armv8-A removes UNPREDICTABLE for R13
    if d == 15 then UnpredictableProcedure(); end;

</div>

###### T3

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b240?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b240" />

</div>

###### Encoding

<div>

    MOV{<c>}{<q>}  <Rd>, #<imm16> // (<imm16> cannot be represented in T1 or T2)

</div>

<div>

    MOVW{<c>}{<q>}  <Rd>, #<imm16> // (<imm16> can be represented in T1 or T2)

</div>

###### Decode for this encoding

<div>

    let d : integer = UInt(Rd);
    let setflags : boolean = FALSE;
    let imm32 : bits(32) = ZeroExtend{32}(imm4::i::imm3::imm8);
    let carry : bit = ARBITRARY : bit;
    // Armv8-A removes UNPREDICTABLE for R13
    if d == 15 then UnpredictableProcedure(); end;

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_mov_i_c__5">​</a> <a href="" id="isa_mov_i_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_mov_i_qw_option">​</a> <a href="" id="isa_mov_i_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rd\>  
<a href="" id="isa_mov_i_rd__24">​</a>

For the “A1” variants: is the general-purpose destination register, encoded in the “Rd” field. Arm deprecates using the PC as the destination register, but if the PC is used:

- For the MOV variant, the instruction is a branch to the address calculated by the operation. This is an interworking branch, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh">Pseudocode description of operations on the AArch32 general-purpose registers and the PC</a>.
- For the MOVS variant, the instruction performs an exception return, that restores <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a> from SPSR\_\<current_mode\>.

<a href="" id="isa_mov_i_rd__25">​</a>

For the “A2”, “T1”, “T2”, and “T3” variants: is the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<const\>  
<a href="" id="isa_mov_i_const__14">​</a>

For the “A1” variants: an immediate value. See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-7-General-information-about-the-T32-and-A32-instruction-descriptions/-F1-7-7-Modified-immediate-constants-in-T32-and-A32-instructions?lang=en#babhdajf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-7-General-information-about-the-T32-and-A32-instruction-descriptions/-F1-7-7-Modified-immediate-constants-in-T32-and-A32-instructions?lang=en#babhdajf">Modified immediate constants in A32 instructions</a> for the range of values.

<a href="" id="isa_mov_i_i_imm3_imm8">​</a>

For the “T2” variants: an immediate value. See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-7-General-information-about-the-T32-and-A32-instruction-descriptions/-F1-7-7-Modified-immediate-constants-in-T32-and-A32-instructions?lang=en#babghaga" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-7-General-information-about-the-T32-and-A32-instruction-descriptions/-F1-7-7-Modified-immediate-constants-in-T32-and-A32-instructions?lang=en#babghaga">Modified immediate constants in T32 instructions</a> for the range of values.

<!-- -->

\<imm16\>  
<a href="" id="isa_mov_i_imm4_imm12">​</a>

For the “A2” variants: is a 16-bit unsigned immediate, in the range 0 to 65535, encoded in the “imm4:imm12” field.

<a href="" id="isa_mov_i_imm4_i_imm3_imm8">​</a>

For the “T3” variants: is a 16-bit unsigned immediate, in the range 0 to 65535, encoded in the “imm4:i:imm3:imm8” field.

<!-- -->

\<imm8\>  
<a href="" id="isa_mov_i_imm8">​</a>

Is a 8-bit unsigned immediate, in the range 0 to 255, encoded in the “imm8” field.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let result : bits(32) = imm32;
        if d == 15 then          // Can only occur for encoding A1
            if setflags then
                ALUExceptionReturn(result);
            else
                ALUWritePC(result);
            end;
        else
            R(d) = result;
            if setflags then
                PSTATE.N = result[31];
                PSTATE.Z = IsZeroBit{32}(result);
                PSTATE.C = carry;
                // PSTATE.V unchanged
            end;
        end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
