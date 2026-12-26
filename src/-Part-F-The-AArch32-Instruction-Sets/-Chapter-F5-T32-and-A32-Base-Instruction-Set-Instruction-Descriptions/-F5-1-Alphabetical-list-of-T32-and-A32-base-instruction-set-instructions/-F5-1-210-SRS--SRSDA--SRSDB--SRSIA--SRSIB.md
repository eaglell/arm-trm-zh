##### ​F5.1.210 SRS, SRSDA, SRSDB, SRSIA,
SRSIB

##### F5.1.210 SRS, SRSDA, SRSDB, SRSIA, SRSIB

Store Return State stores the LR\_\<current_mode\> and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-10-AArch32-general-purpose-registers--the-PC--and-the-Special-purpose-registers/-G1-10-2-Saved-Program-Status-Registers--SPSRs-?lang=en#chddaabb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-10-AArch32-general-purpose-registers--the-PC--and-the-Special-purpose-registers/-G1-10-2-Saved-Program-Status-Registers--SPSRs-?lang=en#chddaabb">SPSR</a>\_\<current_mode\> to the stack of a specified mode. For information about memory accesses, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-5-Memory-accesses?lang=en#chddjfjf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-5-Memory-accesses?lang=en#chddjfjf">Memory accesses</a>.

`SRS` is <span class="small">UNDEFINED</span> in Hyp mode.

`SRS` is <span class="small">CONSTRAINED UNPREDICTABLE</span> if it is executed in User or System mode, or if the specified mode is any of the following:

- Not implemented.
- A mode that <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-9-AArch32-state-PE-modes?lang=en#tbl_cihghdgi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-9-AArch32-state-PE-modes?lang=en#tbl_cihghdgi">AArch32 PE modes</a> does not show.
- Hyp mode.
- Monitor mode, if the `SRS` instruction is executed in Non-secure state.

If EL3 is using AArch64 and an `SRS` instruction that is executed in a Secure EL1 mode specifies Monitor mode, it is trapped to EL3.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-210-SRS--SRSDA--SRSDB--SRSIA--SRSIB?lang=en#isa_srs_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-210-SRS--SRSDA--SRSDB--SRSIA--SRSIB?lang=en#isa_srs_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-210-SRS--SRSDA--SRSDB--SRSIA--SRSIB?lang=en#isa_srs_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-210-SRS--SRSDA--SRSDB--SRSIA--SRSIB?lang=en#isa_srs_iclass_t1">T1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-210-SRS--SRSDA--SRSDB--SRSIA--SRSIB?lang=en#isa_srs_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-210-SRS--SRSDA--SRSDB--SRSIA--SRSIB?lang=en#isa_srs_iclass_t2">T2</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac16?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac16" />

</div>

###### Encoding for the Decrement After variant

Applies when `(P == '0' && U == '0')`

<div>

    SRSDA{<c>}{<q>}  SP{!}, #<mode>

</div>

###### Encoding for the Decrement Before variant

Applies when `(P == '1' && U == '0')`

<div>

    SRSDB{<c>}{<q>}  SP{!}, #<mode>

</div>

###### Encoding for the Increment After variant

Applies when `(P == '0' && U == '1')`

<div>

    SRS{IA}{<c>}{<q>}  SP{!}, #<mode>

</div>

###### Encoding for the Increment Before variant

Applies when `(P == '1' && U == '1')`

<div>

    SRSIB{<c>}{<q>}  SP{!}, #<mode>

</div>

###### Decode for all variants of this encoding

<div>

    let wback : boolean = (W == ‘1’);
    let increment : boolean = (U == ‘1’);
    let wordhigher : boolean = (P == U);

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a059?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a059" />

</div>

###### Encoding

<div>

    SRSDB{<c>}{<q>}  SP{!}, #<mode>

</div>

###### Decode for this encoding

<div>

    let wback : boolean = (W == ‘1’);
    let increment : boolean = FALSE;
    let wordhigher : boolean = FALSE;

</div>

###### T2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a270?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a270" />

</div>

###### Encoding

<div>

    SRS{IA}{<c>}{<q>}  SP{!}, #<mode>

</div>

###### Decode for this encoding

<div>

    let wback : boolean = (W == ‘1’);
    let increment : boolean = TRUE;
    let wordhigher : boolean = FALSE;

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>, and particularly <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-30-CONSTRAINED-UNPREDICTABLE-behavior-for-T32-and-A32-System-instructions-in-the-base-instruction-set?lang=en#cegdfdhj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-30-CONSTRAINED-UNPREDICTABLE-behavior-for-T32-and-A32-System-instructions-in-the-base-instruction-set?lang=en#cegdfdhj">SRS (T32)</a> and <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-30-CONSTRAINED-UNPREDICTABLE-behavior-for-T32-and-A32-System-instructions-in-the-base-instruction-set?lang=en#cegjifif" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-30-CONSTRAINED-UNPREDICTABLE-behavior-for-T32-and-A32-System-instructions-in-the-base-instruction-set?lang=en#cegjifif">SRS (A32)</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_srs_al_option">​</a>

For the “A1” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>. `<c>` must be `AL` or omitted.

<a href="" id="isa_srs_al_option__6">​</a>

For the “T1” and “T2” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_srs_qw_option">​</a> <a href="" id="isa_srs_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

!  
<a href="" id="isa_srs_bang_choice">​</a>

The address adjusted by the size of the data loaded is written back to the base register. If specified, it is encoded in the “W” field as 1, otherwise this field defaults to 0.

<!-- -->

\<mode\>  
<a href="" id="isa_srs_mode">​</a>

Is the number of the mode whose Banked SP is used as the base register, encoded in the “mode” field. For details of PE modes and their numbers see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-9-AArch32-state-PE-modes?lang=en#cihbgjdi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-9-AArch32-state-PE-modes?lang=en#cihbgjdi">AArch32 state PE modes</a>.

<!-- -->

IA  
<a href="" id="isa_srs_ia">​</a>

For the “Increment After” variant: is an optional suffix to indicate the Increment After variant.

<a href="" id="isa_srs_ia__4">​</a>

For the “T2” variant: is an optional suffix for the Increment After form.

`SRSFA`, `SRSEA`, `SRSFD`, and `SRSED` are pseudo-instructions for `SRSIB`, `SRSIA`, `SRSDB`, and `SRSDA` respectively, referring to their use for pushing data onto Full Ascending, Empty Ascending, Full Descending, and Empty Descending stacks.

###### Operation

<div>

    if CurrentInstrSet() == InstrSet_A32 then
        if ConditionPassed() then
            EncodingSpecificOperations();
            if PSTATE.EL == EL2 then          // UNDEFINED at EL2
                Undefined();
            end;
            // Check for UNPREDICTABLE cases. The definition of UNPREDICTABLE does not permit these
            // to be security holes
            if PSTATE.M IN {M32_User,M32_System} then
                UnpredictableProcedure();
            elsif mode == M32_Hyp then        // Check for attempt to access Hyp mode SP
                UnpredictableProcedure();
            elsif mode == M32_Monitor then    // Check for attempt to access Monitor mode SP
                if !HaveEL(EL3) || CurrentSecurityState() != SS_Secure then
                    UnpredictableProcedure();
                elsif !ELUsingAArch32(EL3) then
                    AArch64_MonitorModeTrap();
                end;
            elsif BadMode(mode) then
                UnpredictableProcedure();
            end;
            let base : bits(32) = Rmode(13,mode);
            var address : bits(32) = if increment then base else base-8;
            if wordhigher then address = address+4; end;
            MemA{32}(address)   = LR();
            MemA{32}(address+4) = SPSR_curr();
            if wback then Rmode(13,mode) = if increment then base+8 else base-8; end;
        end;
    else
        if ConditionPassed() then
            EncodingSpecificOperations();
            if PSTATE.EL == EL2 then          // UNDEFINED at EL2
                Undefined();
            end;
            // Check for UNPREDICTABLE cases. The definition of UNPREDICTABLE does not permit these
            // to be security holes
            if PSTATE.M IN {M32_User,M32_System} then
                UnpredictableProcedure();
            elsif mode == M32_Hyp then        // Check for attempt to access Hyp mode SP
                UnpredictableProcedure();
            elsif mode == M32_Monitor then    // Check for attempt to access Monitor mode SP
                if !HaveEL(EL3) || CurrentSecurityState() != SS_Secure then
                    UnpredictableProcedure();
                elsif !ELUsingAArch32(EL3) then
                    AArch64_MonitorModeTrap();
                end;
            elsif BadMode(mode) then
                UnpredictableProcedure();
            end;
            let base : bits(32) = Rmode(13,mode);
            var address : bits(32) = if increment then base else base-8;
            if wordhigher then address = address+4; end;
            MemA{32}(address)   = LR();
            MemA{32}(address+4) = SPSR_curr();
            if wback then Rmode(13,mode) = if increment then base+8 else base-8; end;
        end;
    end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `PSTATE.M IN {M32_User,M32_System}`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

If `mode == M32_Hyp`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

If `mode == M32_Monitor && (!HaveEL(EL3) || CurrentSecurityState() != SS_Secure)`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

If `BadMode(mode)`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction stores to the stack of the mode in which it is executed.

- The instruction stores to an <span class="small">UNKNOWN</span> address, and if the instruction specifies writeback then any general-purpose register that can be accessed from the current Exception level without a privilege violation becomes <span class="small">UNKNOWN</span>.
