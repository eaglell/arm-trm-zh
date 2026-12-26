##### ​F5.1.136 PLD, PLDW (register)

##### F5.1.136 PLD, PLDW (register)

Preload Data (register) signals the memory system that data memory accesses from a specified address are likely in the near future. The memory system can respond by taking actions that are expected to speed up the memory accesses when they do occur, such as preloading the cache line containing the specified address into the data cache.

The `PLD` instruction signals that the likely memory access is a read, and the `PLDW` instruction signals that it is a write.

The effect of a `PLD` or `PLDW` instruction is <span class="small">IMPLEMENTATION DEFINED</span>. For more information, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-5-Caches-and-memory-hierarchy/-E2-5-4-Prefetching-into-cache?lang=en#cegjjfca" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-5-Caches-and-memory-hierarchy/-E2-5-4-Prefetching-into-cache?lang=en#cegjjfca">Preloading caches</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-136-PLD--PLDW--register-?lang=en#isa_pld_r_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-136-PLD--PLDW--register-?lang=en#isa_pld_r_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-136-PLD--PLDW--register-?lang=en#isa_pld_r_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-136-PLD--PLDW--register-?lang=en#isa_pld_r_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b149?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b149" />

</div>

###### Encoding for the Preload read, optional shift or rotate variant

Applies when `(R == '1' && !(imm5 == '00000' && stype == '11'))`

<div>

    PLD{<c>}{<q>}  [<Rn>, {+/-}<Rm> {, <shift> #<amount>}]

</div>

###### Encoding for the Preload read, rotate right with extend variant

Applies when `(R == '1' && imm5 == '00000' && stype == '11')`

<div>

    PLD{<c>}{<q>}  [<Rn>, {+/-}<Rm> , RRX]

</div>

###### Encoding for the Preload write, optional shift or rotate variant

Applies when `(R == '0' && !(imm5 == '00000' && stype == '11'))`

<div>

    PLDW{<c>}{<q>}  [<Rn>, {+/-}<Rm> {, <shift> #<amount>}]

</div>

###### Encoding for the Preload write, rotate right with extend variant

Applies when `(R == '0' && imm5 == '00000' && stype == '11')`

<div>

    PLDW{<c>}{<q>}  [<Rn>, {+/-}<Rm> , RRX]

</div>

###### Decode for all variants of this encoding

<div>

    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let add : boolean = (U == ‘1’);
    let is_pldw : boolean = (R == ‘0’);
    let (shift_t, shift_n) : (SRType, integer) = DecodeImmShift(stype, imm5);
    if m == 15 || (n == 15 && is_pldw) then UnpredictableProcedure(); end;

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f9a?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f9a" />

</div>

###### Encoding for the Preload read variant

Applies when `(W == '0')`

<div>

    PLD{<c>}{<q>}  [<Rn>, {+}<Rm> {, LSL #<amount>}]

</div>

###### Encoding for the Preload write variant

Applies when `(W == '1')`

<div>

    PLDW{<c>}{<q>}  [<Rn>, {+}<Rm> {, LSL #<amount>}]

</div>

###### Decode for all variants of this encoding

<div>

    if Rn == ‘1111’ then See(“PLD (literal)”); end;
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let add : boolean = TRUE;
    let is_pldw : boolean = (W == ‘1’);
    let shift_t : SRType = SRType_LSL;
    let shift_n : integer = UInt(imm2);
    // Armv8-A removes UNPREDICTABLE for R13
    if m == 15 then UnpredictableProcedure(); end;

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_pld_r_al_option">​</a>

For the “A1” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>. `<c>` must be `AL` or omitted.

<a href="" id="isa_pld_r_al_option__6">​</a>

For the “T1” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_pld_r_qw_option">​</a> <a href="" id="isa_pld_r_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rn\>  
<a href="" id="isa_pld_r_rn__36">​</a>

For the “A1” variants: is the general-purpose base register, encoded in the “Rn” field. The PC can be used.

<a href="" id="isa_pld_r_rn__14">​</a>

For the “T1” variants: is the general-purpose base register, encoded in the “Rn” field.

<!-- -->

+/-  
<a href="" id="isa_pld_r_plus_or_minus_option__3">​</a>

Specifies the index register is added to or subtracted from the base register, defaulting to + if omitted and encoded in “U”:

| **U** | **+/-** |
|-------|---------|
| `0`   | `-`     |
| `1`   | `+`     |

<!-- -->

\<Rm\>  
<a href="" id="isa_pld_r_rm__16">​</a>

Is the general-purpose index register, encoded in the “Rm” field.

<!-- -->

\<shift\>  
<a href="" id="isa_pld_r_shift_option__9">​</a>

Is the type of shift to be applied to the index register, encoded in “stype”:

| **stype** | **\<shift\>** |
|-----------|---------------|
| `00`      | `LSL`         |
| `01`      | `LSR`         |
| `10`      | `ASR`         |
| `11`      | `ROR`         |

<!-- -->

\<amount\>  
<a href="" id="isa_pld_r_amount__2">​</a>

For the “Preload read, optional shift or rotate” and “Preload write, optional shift or rotate” variants: is the shift amount, in the range 1 to 31 (when \<shift\> = LSL or ROR) or 1 to 32 (when \<shift\> = LSR or ASR) encoded in the “imm5” field as \<amount\> modulo 32.

<a href="" id="isa_pld_r_amount__16">​</a>

For the “T1” variants: is the shift amount, in the range 0 to 3, defaulting to 0 and encoded in the “imm2” field.

<!-- -->

+  
<a href="" id="isa_pld_r_opt_plus">​</a>

Specifies the index register is added to the base register.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let offset : bits(32) = Shift{32}(R(m), shift_t, shift_n, PSTATE.C);
        let address : bits(32) = if add then (R(n) + offset) else (R(n) - offset);
        if is_pldw then
            Hint_PreloadDataForWrite(address);
        else
            Hint_PreloadData(address);
        end;
    end;

</div>
