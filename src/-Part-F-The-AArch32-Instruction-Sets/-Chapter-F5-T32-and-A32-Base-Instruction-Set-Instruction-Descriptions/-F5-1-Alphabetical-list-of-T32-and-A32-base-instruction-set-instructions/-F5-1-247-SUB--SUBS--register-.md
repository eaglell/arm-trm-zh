##### ​F5.1.247 SUB, SUBS (register)

##### F5.1.247 SUB, SUBS (register)

Subtract (register) subtracts an optionally-shifted register value from a register value, and writes the result to the destination register.

If the destination register is not the PC, the SUBS variant of the instruction updates the condition flags based on the result.

The field descriptions for `<Rd>` identify the encodings where the PC is permitted as the destination register. However, when the destination register is the PC:

- The SUB variant of the instruction is an interworking branch, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh">Pseudocode description of operations on the AArch32 general-purpose registers and the PC</a>.
- The SUBS variant of the instruction performs an exception return without the use of the stack. Arm deprecates use of this instruction. However, in this case:
  - The PE branches to the address written to the PC, and restores <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a> from SPSR\_\<current_mode\>.
  - The PE checks SPSR\_\<current_mode\> for an illegal return event. See <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-3-Illegal-return-events-from-AArch32-state?lang=en#chdddjdb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-3-Illegal-return-events-from-AArch32-state?lang=en#chdddjdb">Illegal return events from AArch32 state</a>.
  - The instruction is <span class="small">UNDEFINED</span> in Hyp mode.
  - The instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span> in User mode and System mode.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-247-SUB--SUBS--register-?lang=en#isa_sub_r_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-247-SUB--SUBS--register-?lang=en#isa_sub_r_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-247-SUB--SUBS--register-?lang=en#isa_sub_r_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-247-SUB--SUBS--register-?lang=en#isa_sub_r_iclass_t1">T1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-247-SUB--SUBS--register-?lang=en#isa_sub_r_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-247-SUB--SUBS--register-?lang=en#isa_sub_r_iclass_t2">T2</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b045?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b045" />

</div>

###### Encoding for the SUB, rotate right with extend variant

Applies when `(S == '0' && imm5 == '00000' && stype == '11')`

<div>

    SUB{<c>}{<q>}  {<Rd>, }<Rn>, <Rm>, RRX

</div>

###### Encoding for the SUB, shift or rotate by value variant

Applies when `(S == '0' && !(imm5 == '00000' && stype == '11'))`

<div>

    SUB{<c>}{<q>}  {<Rd>, }<Rn>, <Rm> {, <shift> #<amount>}

</div>

###### Encoding for the SUBS, rotate right with extend variant

Applies when `(S == '1' && imm5 == '00000' && stype == '11')`

<div>

    SUBS{<c>}{<q>}  {<Rd>, }<Rn>, <Rm>, RRX

</div>

###### Encoding for the SUBS, shift or rotate by value variant

Applies when `(S == '1' && !(imm5 == '00000' && stype == '11'))`

<div>

    SUBS{<c>}{<q>}  {<Rd>, }<Rn>, <Rm> {, <shift> #<amount>}

</div>

###### Decode for all variants of this encoding

<div>

    if Rn == ‘1101’ then See(“SUB (SP minus register)”); end;
    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let setflags : boolean = (S == ‘1’);
    let (shift_t, shift_n) : (SRType, integer) = DecodeImmShift(stype, imm5);

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a61?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a61" />

</div>

###### Encoding

<div>

    SUB<c>{<q>}  <Rd>, <Rn>, <Rm> // (InITBlock())

</div>

<div>

    SUBS{<q>}  {<Rd>, }<Rn>, <Rm> // (Outside IT block)

</div>

###### Decode for this encoding

<div>

    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let setflags : boolean = !InITBlock();
    let shift_t : SRType = SRType_LSL;
    let shift_n : integer = 0;

</div>

###### T2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af3e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af3e" />

</div>

###### Encoding for the SUB, rotate right with extend variant

Applies when `(S == '0' && imm3 == '000' && imm2 == '00' && stype == '11')`

<div>

    SUB{<c>}{<q>}  {<Rd>, }<Rn>, <Rm>, RRX

</div>

###### Encoding for the SUB, shift or rotate by value variant

Applies when `(S == '0' && !(imm3 == '000' && imm2 == '00' && stype == '11'))`

<div>

    SUB{<c>}{<q>}  {<Rd>, }<Rn>, <Rm> {, <shift> #<amount>}

</div>

<div>

    SUB<c>.W  {<Rd>, }<Rn>, <Rm> // (Inside IT block, and <Rd>, <Rn>, <Rm> can be represented in T1)

</div>

###### Encoding for the SUBS, rotate right with extend variant

Applies when `(S == '1' && imm3 == '000' && Rd != '1111' && imm2 == '00' && stype == '11')`

<div>

    SUBS{<c>}{<q>}  {<Rd>, }<Rn>, <Rm>, RRX

</div>

###### Encoding for the SUBS, shift or rotate by value variant

Applies when `(S == '1' && Rd != '1111' && !(imm3 == '000' && imm2 == '00' && stype == '11'))`

<div>

    SUBS{<c>}{<q>}  {<Rd>, }<Rn>, <Rm> {, <shift> #<amount>}

</div>

<div>

    SUBS.W  {<Rd>, }<Rn>, <Rm> // (Outside IT block, and <Rd>, <Rn>, <Rm> can be represented in T1)

</div>

###### Decode for all variants of this encoding

<div>

    if Rd == ‘1111’ && S == ‘1’ then See(“CMP (register)”); end;
    if Rn == ‘1101’ then See(“SUB (SP minus register)”); end;
    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let setflags : boolean = (S == ‘1’);
    let (shift_t, shift_n) : (SRType, integer) = DecodeImmShift(stype, imm3::imm2);
    // Armv8-A removes UNPREDICTABLE for R13
    if (d == 15 && !setflags) || n == 15 || m == 15 then UnpredictableProcedure(); end;

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_sub_r_c__5">​</a> <a href="" id="isa_sub_r_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_sub_r_qw_option">​</a> <a href="" id="isa_sub_r_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rd\>  
<a href="" id="isa_sub_r_rd__4">​</a>

For the “A1” variants: is the general-purpose destination register, encoded in the “Rd” field. If omitted, this register is the same as `<Rn>`. Arm deprecates using the PC as the destination register, but if the PC is used:

- For the SUB variant, the instruction is a branch to the address calculated by the operation. This is an interworking branch, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh">Pseudocode description of operations on the AArch32 general-purpose registers and the PC</a>.
- For the SUBS variant, the instruction performs an exception return, that restores <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a> from SPSR\_\<current_mode\>.

<a href="" id="isa_sub_r_rd__27">​</a>

For the “T1” and “T2” variants: is the general-purpose destination register, encoded in the “Rd” field. If omitted, this register is the same as `<Rn>`.

<!-- -->

\<Rn\>  
<a href="" id="isa_sub_r_rn__3">​</a>

For the “A1” variants: is the first general-purpose source register, encoded in the “Rn” field. The PC can be used, but this is deprecated. If the SP is used, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-250-SUB--SUBS--SP-minus-register-?lang=en#isa_sub_sp_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-250-SUB--SUBS--SP-minus-register-?lang=en#isa_sub_sp_r">SUB (SP minus register)</a>.

<a href="" id="isa_sub_r_rn__37">​</a>

For the “T1” variants: is the first general-purpose source register, encoded in the “Rn” field.

<a href="" id="isa_sub_r_rn__43">​</a>

For the “T2” variants: is the first general-purpose source register, encoded in the “Rn” field. If the SP is used, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-250-SUB--SUBS--SP-minus-register-?lang=en#isa_sub_sp_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-250-SUB--SUBS--SP-minus-register-?lang=en#isa_sub_sp_r">SUB (SP minus register)</a>.

<!-- -->

\<Rm\>  
<a href="" id="isa_sub_r_rm__4">​</a>

For the “A1” variants: is the second general-purpose source register, encoded in the “Rm” field. The PC can be used, but this is deprecated.

<a href="" id="isa_sub_r_rm__19">​</a>

For the “T1” and “T2” variants: is the second general-purpose source register, encoded in the “Rm” field.

<!-- -->

\<shift\>  
<a href="" id="isa_sub_r_shift_option__5">​</a>

Is the type of shift to be applied to the second source register, encoded in “stype”:

| **stype** | **\<shift\>** |
|-----------|---------------|
| `00`      | `LSL`         |
| `01`      | `LSR`         |
| `10`      | `ASR`         |
| `11`      | `ROR`         |

<!-- -->

\<amount\>  
<a href="" id="isa_sub_r_amount__2">​</a>

For the “A1 SUB, shift or rotate by value” and “A1 SUBS, shift or rotate by value” variants: is the shift amount, in the range 1 to 31 (when \<shift\> = LSL or ROR) or 1 to 32 (when \<shift\> = LSR or ASR) encoded in the “imm5” field as \<amount\> modulo 32.

<a href="" id="isa_sub_r_imm3_imm2">​</a>

For the “T2 SUB, shift or rotate by value” and “T2 SUBS, shift or rotate by value” variants: is the shift amount, in the range 1 to 31 (when \<shift\> = LSL or ROR) or 1 to 32 (when \<shift\> = LSR or ASR), encoded in the “imm3:imm2” field as \<amount\> modulo 32.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let shifted : bits(32) = Shift{32}(R(m), shift_t, shift_n, PSTATE.C);
        let (result, nzcv) : (bits(32), bits(4)) = AddWithCarry{32}(R(n), NOT(shifted), ‘1’);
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

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
