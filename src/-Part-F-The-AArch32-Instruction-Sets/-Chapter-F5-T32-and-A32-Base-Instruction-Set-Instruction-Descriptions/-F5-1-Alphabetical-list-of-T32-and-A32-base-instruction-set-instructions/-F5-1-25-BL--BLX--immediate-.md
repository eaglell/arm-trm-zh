##### ​F5.1.25 BL, BLX (immediate)

##### F5.1.25 BL, BLX (immediate)

Branch with Link and optional Exchange (immediate)

Branch with Link calls a subroutine at a PC-relative address, and setting LR to the return address.

Branch with Link and Exchange Instruction Sets (immediate) calls a subroutine at a PC-relative address, setting LR to the return address, and changes the instruction set from A32 to T32, or from T32 to A32.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-25-BL--BLX--immediate-?lang=en#isa_bl_i_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-25-BL--BLX--immediate-?lang=en#isa_bl_i_iclass_a1">A1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-25-BL--BLX--immediate-?lang=en#isa_bl_i_iclass_a2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-25-BL--BLX--immediate-?lang=en#isa_bl_i_iclass_a2">A2</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-25-BL--BLX--immediate-?lang=en#isa_bl_i_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-25-BL--BLX--immediate-?lang=en#isa_bl_i_iclass_t1">T1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-25-BL--BLX--immediate-?lang=en#isa_bl_i_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-25-BL--BLX--immediate-?lang=en#isa_bl_i_iclass_t2">T2</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b229?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b229" />

</div>

###### Encoding

<div>

    BL{<c>}{<q>}  <label>

</div>

###### Decode for this encoding

<div>

    let imm32 : bits(32) = SignExtend{32}(imm24::‘00’);
    let targetInstrSet : InstrSet = InstrSet_A32;

</div>

###### A2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89949?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89949" />

</div>

###### Encoding

<div>

    BLX{<c>}{<q>}  <label>

</div>

###### Decode for this encoding

<div>

    let imm32 : bits(32) = SignExtend{32}(imm24::H::‘0’);
    let targetInstrSet : InstrSet = InstrSet_T32;

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af4a?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af4a" />

</div>

###### Encoding

<div>

    BL{<c>}{<q>}  <label>

</div>

###### Decode for this encoding

<div>

    let I1 : bit = NOT(J1 XOR S);
    let I2 : bit = NOT(J2 XOR S);
    let imm32 : bits(32) = SignExtend{32}(S::I1::I2::imm10::imm11::‘0’);
    let targetInstrSet : InstrSet = InstrSet_T32;
    if InITBlock() && !LastInITBlock() then UnpredictableProcedure(); end;

</div>

###### T2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a387?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a387" />

</div>

###### Encoding

<div>

    BLX{<c>}{<q>}  <label>

</div>

###### Decode for this encoding

<div>

    if H == ‘1’ then Undefined(); end;
    let I1 : bit = NOT(J1 XOR S);
    let I2 : bit = NOT(J2 XOR S);
    let imm32 : bits(32) = SignExtend{32}(S::I1::I2::imm10H::imm10L::‘00’);
    let targetInstrSet : InstrSet = InstrSet_A32;
    if InITBlock() && !LastInITBlock() then UnpredictableProcedure(); end;

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_bl_i_c__4">​</a> <a href="" id="isa_bl_i_al_option__6">​</a>

For the “A1”, “T1”, and “T2” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<a href="" id="isa_bl_i_al_option">​</a>

For the “A2” variant: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>. `<c>` must be `AL` or omitted.

<!-- -->

\<q\>  
<a href="" id="isa_bl_i_qw_option">​</a> <a href="" id="isa_bl_i_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<label\>  
<a href="" id="isa_bl_i_label__3">​</a>

For the “A1” variant: the label of the instruction that is to be branched to. The assembler calculates the required value of the offset from the PC value of the `BL` instruction to this label, then selects an encoding that sets `imm32` to that offset.

Permitted offsets are multiples of 4 in the range –33554432 to 33554428.

<a href="" id="isa_bl_i_imm24_h">​</a>

For the “A2” variant: the label of the instruction that is to be branched to. The assembler calculates the required value of the offset from the PC value of the `BLX` instruction to this label, then selects an encoding with `imm32` set to that offset.

Permitted offsets are even numbers in the range –33554432 to 33554430.

<a href="" id="isa_bl_i_label__6">​</a>

For the “T1” variant: the label of the instruction that is to be branched to.

The assembler calculates the required value of the offset from the PC value of the `BL` instruction to this label, then selects an encoding with `imm32` set to that offset.

Permitted offsets are even numbers in the range –16777216 to 16777214.

<a href="" id="isa_bl_i_label__7">​</a>

For the “T2” variant: the label of the instruction that is to be branched to.

The assembler calculates the required value of the offset from the `Align(PC, 4)` value of the `BLX` instruction to this label, then selects an encoding with `imm32` set to that offset.

Permitted offsets are multiples of 4 in the range –16777216 to 16777212.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        if CurrentInstrSet() == InstrSet_A32 then
            LR() = PC32() - 4;
        else
            LR() = PC32()[31:1] :: ‘1’;
        end;
        var targetAddress : bits(32);
        if targetInstrSet == InstrSet_A32 then
            targetAddress = AlignDownSize(PC32(),4) + imm32;
        else
            targetAddress = PC32() + imm32;
        end;
        SelectInstrSet(targetInstrSet);
        BranchWritePC(targetAddress, BranchType_DIRCALL);
    end;

</div>
