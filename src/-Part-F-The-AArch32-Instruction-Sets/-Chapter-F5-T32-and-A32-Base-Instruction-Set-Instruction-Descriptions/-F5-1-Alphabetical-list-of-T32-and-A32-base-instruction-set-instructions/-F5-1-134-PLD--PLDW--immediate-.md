##### ​F5.1.134 PLD, PLDW (immediate)

##### F5.1.134 PLD, PLDW (immediate)

Preload Data (immediate) signals the memory system that data memory accesses from a specified address are likely in the near future. The memory system can respond by taking actions that are expected to speed up the memory accesses when they do occur, such as preloading the cache line containing the specified address into the data cache.

The `PLD` instruction signals that the likely memory access is a read, and the `PLDW` instruction signals that it is a write.

The effect of a `PLD` or `PLDW` instruction is <span class="small">IMPLEMENTATION DEFINED</span>. For more information, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-5-Caches-and-memory-hierarchy/-E2-5-4-Prefetching-into-cache?lang=en#cegjjfca" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-5-Caches-and-memory-hierarchy/-E2-5-4-Prefetching-into-cache?lang=en#cegjjfca">Preloading caches</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-134-PLD--PLDW--immediate-?lang=en#isa_pld_i_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-134-PLD--PLDW--immediate-?lang=en#isa_pld_i_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-134-PLD--PLDW--immediate-?lang=en#isa_pld_i_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-134-PLD--PLDW--immediate-?lang=en#isa_pld_i_iclass_t1">T1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-134-PLD--PLDW--immediate-?lang=en#isa_pld_i_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-134-PLD--PLDW--immediate-?lang=en#isa_pld_i_iclass_t2">T2</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d78?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d78" />

</div>

###### Encoding for the Preload read variant

Applies when `(R == '1')`

<div>

    PLD{<c>}{<q>}  [<Rn> {, #{+/-}<imm>}]

</div>

###### Encoding for the Preload write variant

Applies when `(R == '0')`

<div>

    PLDW{<c>}{<q>}  [<Rn> {, #{+/-}<imm>}]

</div>

###### Decode for all variants of this encoding

<div>

    if Rn == ‘1111’ then See(“PLD (literal)”); end;
    let n : integer = UInt(Rn);
    let imm32 : bits(32) = ZeroExtend{32}(imm12);
    let add : boolean = (U == ‘1’);
    let is_pldw : boolean = (R == ‘0’);

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b079?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b079" />

</div>

###### Encoding for the Preload read variant

Applies when `(W == '0')`

<div>

    PLD{<c>}{<q>}  [<Rn> {, #{+}<imm>}]

</div>

###### Encoding for the Preload write variant

Applies when `(W == '1')`

<div>

    PLDW{<c>}{<q>}  [<Rn> {, #{+}<imm>}]

</div>

###### Decode for all variants of this encoding

<div>

    if Rn == ‘1111’ then See(“PLD (literal)”); end;
    let n : integer = UInt(Rn);
    let imm32 : bits(32) = ZeroExtend{32}(imm12);
    let add : boolean = TRUE;
    let is_pldw : boolean = (W == ‘1’);

</div>

###### T2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d4c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d4c" />

</div>

###### Encoding for the Preload read variant

Applies when `(W == '0')`

<div>

    PLD{<c>}{<q>}  [<Rn> {, #-<imm>}]

</div>

###### Encoding for the Preload write variant

Applies when `(W == '1')`

<div>

    PLDW{<c>}{<q>}  [<Rn> {, #-<imm>}]

</div>

###### Decode for all variants of this encoding

<div>

    if Rn == ‘1111’ then See(“PLD (literal)”); end;
    let n : integer = UInt(Rn);
    let imm32 : bits(32) = ZeroExtend{32}(imm8);
    let add : boolean = FALSE;
    let is_pldw : boolean = (W == ‘1’);

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_pld_i_al_option__2">​</a>

For the “A1” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>. Must be `AL` or omitted.

<a href="" id="isa_pld_i_al_option__6">​</a>

For the “T1” and “T2” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_pld_i_qw_option">​</a> <a href="" id="isa_pld_i_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rn\>  
<a href="" id="isa_pld_i_rn__35">​</a>

Is the general-purpose base register, encoded in the “Rn” field. If the PC is used, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-135-PLD--literal-?lang=en#isa_pld_l" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-135-PLD--literal-?lang=en#isa_pld_l">PLD (literal)</a>.

<!-- -->

+/-  
<a href="" id="isa_pld_i_plus_or_minus_option">​</a>

Specifies the offset is added to or subtracted from the base register, defaulting to + if omitted and encoded in “U”:

| **U** | **+/-** |
|-------|---------|
| `0`   | `-`     |
| `1`   | `+`     |

<!-- -->

\<imm\>  
<a href="" id="isa_pld_i_imm__104">​</a>

For the “A1” variants: is the optional 12-bit unsigned immediate byte offset, in the range 0 to 4095, defaulting to 0 and encoded in the “imm12” field.

<a href="" id="isa_pld_i_imm__135">​</a>

For the “T1” variants: is an optional 12-bit unsigned immediate byte offset, in the range 0 to 4095, defaulting to 0 and encoded in the “imm12” field.

<a href="" id="isa_pld_i_imm__134">​</a>

For the “T2” variants: is an 8-bit unsigned immediate byte offset, in the range 0 to 255, defaulting to 0 if omitted, and encoded in the “imm8” field.

<!-- -->

+  
<a href="" id="isa_pld_i_opt_plus__2">​</a>

Specifies the offset is added to the base register.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let address : bits(32) = if add then (R(n) + imm32) else (R(n) - imm32);
        if is_pldw then
            Hint_PreloadDataForWrite(address);
        else
            Hint_PreloadData(address);
        end;
    end;

</div>
