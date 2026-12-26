##### ​F5.1.26 BLX (register)

##### F5.1.26 BLX (register)

Branch with Link and Exchange (register) calls a subroutine at an address specified in the register, and if necessary changes to the instruction set indicated by bit\[0\] of the register value. If the value in bit\[0\] is 0, the instruction set after the branch will be A32. If the value in bit\[0\] is 1, the instruction set after the branch will be T32.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-26-BLX--register-?lang=en#isa_blx_r_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-26-BLX--register-?lang=en#isa_blx_r_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-26-BLX--register-?lang=en#isa_blx_r_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-26-BLX--register-?lang=en#isa_blx_r_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b2c8?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b2c8" />

</div>

###### Encoding

<div>

    BLX{<c>}{<q>}  <Rm>

</div>

###### Decode for this encoding

<div>

    let m : integer = UInt(Rm);
    if m == 15 then UnpredictableProcedure(); end;

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed89886?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed89886" />

</div>

###### Encoding

<div>

    BLX{<c>}{<q>}  <Rm>

</div>

###### Decode for this encoding

<div>

    let m : integer = UInt(Rm);
    if m == 15 then UnpredictableProcedure(); end;
    if InITBlock() && !LastInITBlock() then UnpredictableProcedure(); end;

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_blx_r_c__5">​</a> <a href="" id="isa_blx_r_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_blx_r_qw_option">​</a> <a href="" id="isa_blx_r_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rm\>  
<a href="" id="isa_blx_r_rm__9">​</a>

Is the general-purpose register holding the address to be branched to, encoded in the “Rm” field.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let target : bits(32) = R(m);
        var next_instr_addr : bits(32);
        if CurrentInstrSet() == InstrSet_A32 then
            next_instr_addr = PC32() - 4;
            LR() = next_instr_addr;
        else
            next_instr_addr = PC32() - 2;
            LR() = next_instr_addr[31:1] :: ‘1’;
        end;
        BXWritePC(target, BranchType_INDCALL);
    end;

</div>
