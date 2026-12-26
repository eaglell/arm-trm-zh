##### ​F5.1.160 RFE, RFEDA, RFEDB, RFEIA,
RFEIB

##### F5.1.160 RFE, RFEDA, RFEDB, RFEIA, RFEIB

Return From Exception loads two consecutive memory locations using an address in a base register:

- The word loaded from the lower address is treated as an instruction address. The PE branches to it.
- The word loaded from the higher address is used to restore <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a>. This word must be in the format of an SPSR.

An address adjusted by the size of the data loaded can optionally be written back to the base register.

The PE checks the value of the word loaded from the higher address for an illegal return event. See <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-3-Illegal-return-events-from-AArch32-state?lang=en#chdddjdb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-3-Illegal-return-events-from-AArch32-state?lang=en#chdddjdb">Illegal return events from AArch32 state</a>.

`RFE` is <span class="small">UNDEFINED</span> in Hyp mode and <span class="small">CONSTRAINED UNPREDICTABLE</span> in User mode.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-160-RFE--RFEDA--RFEDB--RFEIA--RFEIB?lang=en#isa_rfe_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-160-RFE--RFEDA--RFEDB--RFEIA--RFEIB?lang=en#isa_rfe_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-160-RFE--RFEDA--RFEDB--RFEIA--RFEIB?lang=en#isa_rfe_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-160-RFE--RFEDA--RFEDB--RFEIA--RFEIB?lang=en#isa_rfe_iclass_t1">T1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-160-RFE--RFEDA--RFEDB--RFEIA--RFEIB?lang=en#isa_rfe_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-160-RFE--RFEDA--RFEDB--RFEIA--RFEIB?lang=en#isa_rfe_iclass_t2">T2</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d02?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d02" />

</div>

###### Encoding for the Decrement After variant

Applies when `(P == '0' && U == '0')`

<div>

    RFEDA{<c>}{<q>}  <Rn>{!} // (Preferred syntax)

</div>

<div>

    RFEFA{<c>}{<q>}  <Rn>{!} // (Alternate syntax, Full Ascending stack)

</div>

###### Encoding for the Decrement Before variant

Applies when `(P == '1' && U == '0')`

<div>

    RFEDB{<c>}{<q>}  <Rn>{!} // (Preferred syntax)

</div>

<div>

    RFEEA{<c>}{<q>}  <Rn>{!} // (Alternate syntax, Empty Ascending stack)

</div>

###### Encoding for the Increment After variant

Applies when `(P == '0' && U == '1')`

<div>

    RFE{IA}{<c>}{<q>}  <Rn>{!} // (Preferred syntax)

</div>

<div>

    RFEFD{<c>}{<q>}  <Rn>{!} // (Alternate syntax, Full Descending stack)

</div>

###### Encoding for the Increment Before variant

Applies when `(P == '1' && U == '1')`

<div>

    RFEIB{<c>}{<q>}  <Rn>{!} // (Preferred syntax)

</div>

<div>

    RFEED{<c>}{<q>}  <Rn>{!} // (Alternate syntax, Empty Descending stack)

</div>

###### Decode for all variants of this encoding

<div>

    let n : integer = UInt(Rn);
    let wback : boolean = (W == ‘1’);
    let increment : boolean = (U == ‘1’);
    let wordhigher : boolean = (P == U);
    if n == 15 then UnpredictableProcedure(); end;

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b327?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b327" />

</div>

###### Encoding

<div>

    RFEDB{<c>}{<q>}  <Rn>{!} // (Outside or last in IT block, preferred syntax)

</div>

<div>

    RFEFA{<c>}{<q>}  <Rn>{!} // (Outside or last in IT block, alternate syntax, Full Ascending stack)

</div>

###### Decode for this encoding

<div>

    let n : integer = UInt(Rn);
    let wback : boolean = (W == ‘1’);
    let increment : boolean = FALSE;
    let wordhigher : boolean = FALSE;
    if n == 15 then UnpredictableProcedure(); end;
    if InITBlock() && !LastInITBlock() then UnpredictableProcedure(); end;

</div>

###### T2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a8db?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a8db" />

</div>

###### Encoding

<div>

    RFE{IA}{<c>}{<q>}  <Rn>{!} // (Outside or last in IT block, preferred syntax)

</div>

<div>

    RFEFD{<c>}{<q>}  <Rn>{!} // (Outside or last in IT block, alternate syntax, Full Descending stack)

</div>

###### Decode for this encoding

<div>

    let n : integer = UInt(Rn);
    let wback : boolean = (W == ‘1’);
    let increment : boolean = TRUE;
    let wordhigher : boolean = FALSE;
    if n == 15 then UnpredictableProcedure(); end;
    if InITBlock() && !LastInITBlock() then UnpredictableProcedure(); end;

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_rfe_al_option">​</a>

For the “A1” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>. `<c>` must be `AL` or omitted.

<a href="" id="isa_rfe_al_option__6">​</a>

For the “T1” and “T2” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_rfe_qw_option">​</a> <a href="" id="isa_rfe_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rn\>  
<a href="" id="isa_rfe_rn__12">​</a>

Is the general-purpose base register, encoded in the “Rn” field.

<!-- -->

!  
<a href="" id="isa_rfe_bang_choice">​</a>

The address adjusted by the size of the data loaded is written back to the base register. If specified, it is encoded in the “W” field as 1, otherwise this field defaults to 0.

<!-- -->

IA  
<a href="" id="isa_rfe_ia">​</a>

For the “Increment After” variant: is an optional suffix to indicate the Increment After variant.

<a href="" id="isa_rfe_ia__4">​</a>

For the “T2” variant: is an optional suffix for the Increment After form.

`RFEFA`, `RFEEA`, `RFEFD`, and `RFEED` are pseudo-instructions for `RFEDA`, `RFEDB`, `RFEIA`, and `RFEIB` respectively, referring to their use for popping data from Full Ascending, Empty Ascending, Full Descending, and Empty Descending stacks.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        if PSTATE.EL == EL2 then
            Undefined();
        elsif PSTATE.EL == EL0 then
            UnpredictableProcedure();                        // UNDEFINED or NOP
        else
            var address : bits(32) = if increment then R(n) else R(n)-8;
            if wordhigher then address = address+4; end;
            let new_pc_value : bits(32) = MemA{32}(address);
            let spsr : bits(32) = MemA{32}(address+4);
            if wback then R(n) = if increment then R(n)+8 else R(n)-8; end;
            AArch32_ExceptionReturn(new_pc_value, spsr);
        end;
    end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `PSTATE.EL == EL0`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.
