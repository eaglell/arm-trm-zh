##### ​K10.6.4 Stage
3, analysis

##### K10.6.4 Stage 3, analysis

###### K10.6.4.1 Analyze element

**K10.6.4.1.1 AnalyzeElement()**

    // AnalyzeElement()
    // ================
    // Analyzes any element.

    func AnalyzeElement(e : Element)
    begin
        case e.kind of
            when ElementType_TargetAddress => AnalyzeTargetAddress(e);
            when ElementType_Context       => AnalyzeContext(e);
            when ElementType_Mispredict    => AnalyzeMispredict(e);
            when ElementType_TraceOn       => AnalyzeTraceOn(e);
            when ElementType_Atom          => AnalyzeAtom(e);
            when ElementType_Exception     => AnalyzeException(e);
            when ElementType_Q             => AnalyzeQ(e);
            when ElementType_Cancel        => unreachable; // Cancel element reached analysis stage
            when ElementType_Commit        => unreachable; // Commit element reached analysis stage
            when ElementType_Discard       => AnalyzeDiscard(e);
            when ElementType_Overflow      => AnalyzeOverflow(e);
            when ElementType_Event         => AnalyzeEvent(e);
            when ElementType_TraceInfo     => AnalyzeTraceInfo(e);
            when ElementType_TimeStamp     => AnalyzeTimestamp(e);
            when ElementType_CycleCount    => AnalyzeCycleCount(e);
            when ElementType_SourceAddress => AnalyzeSourceAddress(e);
            otherwise                      => unreachable; // Unrecognised element in analysis stage
        end;

        return;
    end;

###### K10.6.4.2 Retained state

<div class="documents-inline-definition-list">

R <sub>GWFMZ</sub>  
<div id="gwfmz">

The trace analyzer must maintain a copy of the context:

- Context identifier.

- Virtual context identifier.

- Execution state.

- Exception level.

- Security state.

</div>

</div>

**K10.6.4.2.1 ReconstructState()**

    // ReconstructState
    // ================
    // Temporary storage of reconstructor state, can change after resolution.

    type ReconstructState of record {
        address : bits(64),           // Current address
        context_id : bits(32),        // Current context ID
        vmid : bits(32),              // Current VMID
        exception_level : bits(2),    // Current Exception level
        security : SecurityState,     // Current Security state
        sixty_four_bit : boolean,     // Are we in AArch64?
        sub_isa : SubISA              // Current sub_isa
    };

###### K10.6.4.3 Operation of the return stack

<div class="documents-inline-definition-list">

I <sub>SZYZF</sub>  
<div id="szyzf">

The trace analyzer maintains an independent copy of the return stack which is used to determine when *Target Address elements* have been removed and then infer the target of indirect *P0 instructions*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LGKYD</sub>  
<div id="lgkyd">

The trace analyzer return stack only operates after a certain point in the tracing flow, that is after the trace analyzer has decoded the trace packets and after all the elements that indicate speculative execution, except for *Mispredict elements*, have been removed from the trace element stream.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HYMQH</sub>  
<div id="hymqh">

Whenever a Branch with Link instruction is initially traced with an E *Atom element*, the link return address and sub_isa are pushed onto the trace analyzer return stack. This means that the trace unit return stack grows with each new entry, until its maximum depth is reached and the oldest entries start being discarded.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MGHSB</sub>  
<div id="mghsb">

Whenever an indirect *P0 instruction* is traced with a final E *Atom element*, and no *Target Address element* is traced before the next *P0 element*, the top entry of the trace analyzer return stack is removed and the value of that entry is the target of the indirect *P0 instruction*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XSVZC</sub>  
<div id="xsvzc">

A trace analyzer is not required to be aware of the depth of the trace unit return stack, and implements a return stack depth of 15 entries.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GBVND</sub>  
<div id="gbvnd">

A trace analyzer return stack push always occurs whenever a Branch with Link instruction is traced with an E *Atom element*, even if the status of the E *Atom element* later changes to be an N *Atom element* as a result of a subsequent *Mispredict element*.

For example, the following sequence might occur:

1.  The PE speculatively executes a Branch with Link instruction that the trace unit traces with an E *Atom element*. The trace unit pushes the target address of the Branch with Link instruction onto the trace unit return stack.

2.  The trace analyzer receives the E *Atom element* and pushes the target address of the Branch with Link instruction onto the trace analyzer return stack.

3.  The PE then cancels the speculative execution. The trace unit generates a *Mispredict element*.

4.  The trace analyzer receives the *Mispredict element* and changes the status of the E *Atom element* so that it becomes an N *Atom element*. The trace analyzer then knows which direction the program flow has taken, and also knows that the target address stored at the top of the trace analyzer return stack is mispredicted.

Note: Whenever the trace unit generates a *Mispredict element* to correct a Branch with Link instruction to an N *Atom element*, the mispredicted address remains in the return stack because there is no reason to remove it. There are no adverse consequences of leaving such a mispredicted address in the stack.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GMTBD</sub>  
<div id="gmtbd">

If more than one *Mispredict element* is output corresponding to a particular *Atom element*, the status of the *Atom element* alternates between E and N until it settles in its final E or N state. If the final state of the *Atom element* is E, then when the PE executes an indirect *P0 instruction* and the trace unit compares the target address with the top entry in its return stack, an address match might occur. An address match can only occur if the final status of the *Atom element* is E.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MPGDD</sub>  
<div id="mpgdd">

The trace analyzer never needs to discard the entries in its copy of the return stack. If the trace unit discards the entries in its return stack then the entries in the trace analyzer return stack remain. As more entries are pushed on to the return stack, the old entries are discarded when they are pushed off the end of the stack.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WJLDR</sub>  
<div id="wjldr">

The trace analyzer does not need to prevent the return stack from being modified while in a branch broadcasting region. The fact that the trace unit discards the entries in its return stack when entering the branch broadcasting region ensures that the return stack in the trace unit and the return stack in the trace analyzer remain synchronized.

</div>

</div>

**K10.6.4.3.1 UpdateReturnStack()**

    // UpdateReturnStack()
    // ===================

    // Push the given instruction to the return stack if necessary.

    func UpdateReturnStack(inst : DecodedInst)
    begin
        if inst.is_link then
            var nxt_state : ReconstructState = DSTATE.current_analyzer_state;
            nxt_state.address = nxt_state.address + inst.size;
            if !nxt_state.sixty_four_bit then
                nxt_state.address[63:32] = Zeros{32};
            end;

            ReturnStack_Push(nxt_state.address, nxt_state.sub_isa);
        end;

        return;
    end;

###### K10.6.4.4 Atom element

<div class="documents-inline-definition-list">

R <sub>SKGMZ</sub>  
<div id="skgmz">

An *Atom element* implies that one or more instructions have been traced, up to and including the next *P0 instruction*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VHHGW</sub>  
<div id="vhhgw">

A trace analyzer must analyze each instruction in the program image from the current address until it observes a *P0 instruction*. This indicates that the PE has executed each instruction between the current address and the *P0 instruction*.

</div>

</div>

**K10.6.4.4.1 AnalyzeAtom()**

    // AnalyzeAtom()
    // =============
    // Analyzes an atom element.

    func AnalyzeAtom(e : Element)
    begin
        if e.payload.atomtype == Atom_E then
            DSTATE.most_recent_branch_was_taken = TRUE;
        else
            DSTATE.most_recent_branch_was_taken = FALSE;
        end;

        CheckForReturnStackMatch();

        if DSTATE.sync_state == ADDRESS_STATE then
            DSTATE.sync_state = NOT_SYNC_STATE;
        end;
        if DSTATE.sync_state != FULL_SYNC_STATE then
            // If we are unsure of context or address then we cannot meaningfully analyze the atom.
            return;
        end;

        var cur_inst_is_branch : boolean = FALSE;

        // Continue logging instructions until we hit a P0 instruction.
        while !cur_inst_is_branch do
            if !ProgramImage_DecodeAvailable() then
                DSTATE.sync_state = CONTEXT_STATE;
                if DSTATE.return_stack_clear_pending then
                    ReturnStack_Reset();
                end;
                return;
            end;

            let decoded_inst : DecodedInst = ProgramImage_DecodeNextInst();

            case decoded_inst.branchtype of
                when InstType_BRANCH_DIR, InstType_BRANCH_INDIR =>
                    ProcessBranchInstruction(decoded_inst, DSTATE.most_recent_branch_was_taken);
                    cur_inst_is_branch = TRUE;
                    UpdateReturnStack(decoded_inst);
                when InstType_WFX, InstType_ISB =>
                    ProcessBranchInstruction(decoded_inst, DSTATE.most_recent_branch_was_taken);
                    cur_inst_is_branch = TRUE;
                when InstType_OTHER =>
                    var nxt_state : ReconstructState = DSTATE.current_analyzer_state;
                    nxt_state.address = nxt_state.address + decoded_inst.size;
                    if !nxt_state.sixty_four_bit then
                        nxt_state.address[63:32] = Zeros{32};
                    end;
                    DSTATE.next_analyzer_state = nxt_state;
            end;

            OutputInstruction(decoded_inst);
            DSTATE.current_analyzer_state = DSTATE.next_analyzer_state;
        end;

        if DSTATE.return_stack_clear_pending then
            ReturnStack_Reset();
        end;
        return;
    end;

###### K10.6.4.5 Context element

**K10.6.4.5.1 AnalyzeContext()**

    // AnalyzeContext()
    // ================
    // Analyzes a context element.

    func AnalyzeContext(e : Element)
    begin
        DSTATE.current_analyzer_state.context_id = e.payload.contextid;
        DSTATE.current_analyzer_state.vmid = e.payload.vmid;
        DSTATE.current_analyzer_state.security = e.payload.security;
        DSTATE.current_analyzer_state.exception_level = e.payload.exceptionlevel;
        DSTATE.current_analyzer_state.sixty_four_bit = e.payload.sixtyfourbit;

        case DSTATE.sync_state of
            when NOT_SYNC_STATE => DSTATE.sync_state = CONTEXT_STATE;
            when ADDRESS_STATE  => DSTATE.sync_state = FULL_SYNC_STATE;
            otherwise           => pass;
        end;

        return;
    end;

###### K10.6.4.6 Exception element

<div class="documents-inline-definition-list">

R <sub>PJFBL</sub>  
<div id="pjfbl">

For an *Exception element*, a trace analyzer must analyze each instruction from the current address, up to but not including the exception return address that the element provides. The PE has executed each instruction in that address range. The number of instructions that are executed can be zero.

Note: Trace analysis tools must be aware, that if PE execution is at the top of memory space, the address that the *Exception element* provides might be lower than the target address of the most recent *P0 element*.

</div>

</div>

**K10.6.4.6.1 AnalyzeException()**

    // AnalyzeException()
    // ==================
    // Analyzes an exception element.

    func AnalyzeException(e : Element)
    begin
        CheckForReturnStackMatch();

        if DSTATE.sync_state == CONTEXT_STATE then
            DSTATE.sync_state = NOT_SYNC_STATE;
        end;
        if DSTATE.sync_state != FULL_SYNC_STATE then
            return;
        end;

        let per : integer = UInt(e.payload.address);
        var continue_forward : boolean;
        if ExceptionWithUnknownAddress(e) then
            continue_forward = FALSE;
        elsif UInt(DSTATE.current_analyzer_state.address) < per then
            continue_forward = TRUE;
        else
            continue_forward = FALSE;
        end;

        // Continue logging instructions until we reach the specified address.
        while continue_forward do
            if !ProgramImage_DecodeAvailable() then
                DSTATE.sync_state = CONTEXT_STATE;
                if DSTATE.return_stack_clear_pending then
                    ReturnStack_Reset();
                end;
                return;
            end;

            let decoded_inst : DecodedInst = ProgramImage_DecodeNextInst();

            if decoded_inst.branchtype == InstType_OTHER then
                var nxt_state : ReconstructState = DSTATE.current_analyzer_state;
                nxt_state.address = nxt_state.address + decoded_inst.size;
                DSTATE.next_analyzer_state = nxt_state;
                if !DSTATE.next_analyzer_state.sixty_four_bit then
                    DSTATE.next_analyzer_state.address[63:32] = Zeros{32};
                end;
            else
                ProcessBranchInstruction(decoded_inst, FALSE);
                UpdateReturnStack(decoded_inst);
            end;

            OutputInstruction(decoded_inst);

            let next_addr : bits(64) = DSTATE.current_analyzer_state.address + decoded_inst.size;
            DSTATE.current_analyzer_state.address = next_addr;
            if !DSTATE.current_analyzer_state.sixty_four_bit then
                DSTATE.current_analyzer_state.address[63:32] = Zeros{32};
            end;

            if UInt(DSTATE.current_analyzer_state.address) >= per then
               continue_forward = FALSE;
            end;
        end;

        if DSTATE.return_stack_clear_pending then
            ReturnStack_Reset();
        end;

        return;
    end;

###### K10.6.4.7 Source address element

<div class="documents-inline-definition-list">

R <sub>VDRPP</sub>  
<div id="vdrpp">

A *Source Address element* indicates that one or more instructions have been traced, up to and including the instruction at the address associated with the element.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YJHMV</sub>  
<div id="yjhmv">

A *Source Address element* indicates that the instruction at the address associated with the element was taken.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GWZMF</sub>  
<div id="gwzmf">

A trace analyzer must analyze each instruction in the program image from the current address until it analyzes the instruction at the address associated with the *Source Address element*. This indicates that the PE has executed each instruction between the current address and that instruction, and each *P0 instruction* except the final instruction was not taken.

</div>

</div>

**K10.6.4.7.1 AnalyzeSourceAddress()**

    // AnalyzeSourceAddress()
    // ======================
    // Analyzes a source address element.

    func AnalyzeSourceAddress(e : Element)
    begin
        CheckForReturnStackMatch();

        if DSTATE.sync_state == ADDRESS_STATE then
            DSTATE.sync_state = NOT_SYNC_STATE;
        end;
        if DSTATE.sync_state != FULL_SYNC_STATE then
            // If we are unsure of context or address then we cannot meaningfully
            // analyze the source address.
            return;
        end;

        DSTATE.most_recent_branch_was_taken = FALSE;
        let address : integer = UInt(e.payload.address);

        // Continue logging instructions until we hit the specified address.
        while UInt(DSTATE.current_analyzer_state.address) <= address do
            if !ProgramImage_DecodeAvailable() then
                DSTATE.sync_state = CONTEXT_STATE;
                if DSTATE.return_stack_clear_pending then
                    ReturnStack_Reset();
                end;
                return;
            end;

            let decoded_inst : DecodedInst = ProgramImage_DecodeNextInst();

            if decoded_inst.branchtype == InstType_OTHER then
                var nxt_state : ReconstructState = DSTATE.current_analyzer_state;
                nxt_state.address = nxt_state.address + decoded_inst.size;
                DSTATE.next_analyzer_state = nxt_state;
                if !DSTATE.next_analyzer_state.sixty_four_bit then
                    DSTATE.next_analyzer_state.address[63:32] = Zeros{32};
                end;
            else
                if DSTATE.current_analyzer_state.address == e.payload.address then
                     DSTATE.most_recent_branch_was_taken = TRUE;
                end;
                ProcessBranchInstruction(decoded_inst, DSTATE.most_recent_branch_was_taken);

                UpdateReturnStack(decoded_inst);
            end;

            OutputInstruction(decoded_inst);

            DSTATE.current_analyzer_state = DSTATE.next_analyzer_state;
        end;

        if DSTATE.return_stack_clear_pending then
            ReturnStack_Reset();
        end;
        return;
    end;

###### K10.6.4.8 Target Address element

**K10.6.4.8.1 AnalyzeTargetAddress()**

    // AnalyzeTargetAddress()
    // ======================
    // Analyzes a target address element.

    func AnalyzeTargetAddress(e : Element)
    begin
        DSTATE.current_analyzer_state.address = e.payload.address;
        DSTATE.current_analyzer_state.sub_isa = e.payload.sub_isa;

        case DSTATE.sync_state of
            when NOT_SYNC_STATE => DSTATE.sync_state = ADDRESS_STATE;
            when CONTEXT_STATE  => DSTATE.sync_state = FULL_SYNC_STATE;
            otherwise           => pass;
        end;

        return;
    end;

###### K10.6.4.9 Trace Info element

**K10.6.4.9.1 AnalyzeTraceInfo()**

    // AnalyzeTraceInfo()
    // ==================
    // Analyzes a trace info element.

    func AnalyzeTraceInfo(e : Element)
    begin
        CheckForReturnStackMatch();
        DSTATE.return_stack_clear_pending = TRUE;
        return;
    end;

###### K10.6.4.10 Trace On element

**K10.6.4.10.1 AnalyzeTraceOn()**

    // AnalyzeTraceOn()
    // ================
    // Analyzes a trace on element.

    func AnalyzeTraceOn(e : Element)
    begin
        DSTATE.return_stack_clear_pending = TRUE;
        DSTATE.sync_state = NOT_SYNC_STATE;
        return;
    end;

###### K10.6.4.11 Mispredict element

<div class="documents-inline-definition-list">

R <sub>ZRVMZ</sub>  
<div id="zrvmz">

When a *Mispredict element* corresponds to an *Atom element* for a direct *P0 instruction*, before the trace analyzer can calculate the target of the direct *P0 instruction*, it must apply any applicable *Mispredict elements* so that it can determine whether it is an E *Atom element* or an N *Atom element*.

</div>

</div>

**K10.6.4.11.1 AnalyzeMispredict()**

    // AnalyzeMispredict()
    // ===================
    // Analyzes a mispredict element.

    func AnalyzeMispredict(e : Element)
    begin
        DSTATE.most_recent_branch_was_taken = !DSTATE.most_recent_branch_was_taken;
        DSTATE.current_analyzer_state = UpdateBranchState(DSTATE.most_recent_branch_decoded_inst,
                                                          DSTATE.most_recent_branch_state,
                                                          DSTATE.most_recent_branch_was_taken);
        return;
    end;

###### K10.6.4.12 ETEEvent element

**K10.6.4.12.1 AnalyzeEvent()**

    // AnalyzeEvent()
    // ==============
    // Analyzes an event element.

    impdef func AnalyzeEvent(e : Element)
    begin
        return;
    end;

###### K10.6.4.13 Discard element

<div class="documents-inline-definition-list">

I <sub>JYPQC</sub>  
<div id="jypqc">

When a trace analyzer encounters a *Discard element* it must be aware that if the last committed *P0 element* is a conditional *P0 instruction*, the E or N status of that *Atom element* might not be correct. This is because the trace unit might be unable to generate any *Mispredict elements* that the conditional *P0 instruction* might require.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HPQFK</sub>  
<div id="hpqfk">

If the last *P0 instruction* is an indirect *P0 instruction* then the target address indicated in the trace stream might be incorrect. This is because the trace unit might be unable to generate any *Target Address elements* that the indirect *P0 instruction* might require.

</div>

</div>

**K10.6.4.13.1 AnalyzeDiscard()**

    // AnalyzeDiscard()
    // ================
    // Analyzes a discard element.

    func AnalyzeDiscard(e : Element)
    begin
        DSTATE.sync_state = NOT_SYNC_STATE;
        return;
    end;

###### K10.6.4.14 Overflow element

**K10.6.4.14.1 AnalyzeOverflow()**

    // AnalyzeOverflow()
    // =================
    // Analyzes an overflow element.

    func AnalyzeOverflow(e : Element)
    begin
        DSTATE.sync_state = NOT_SYNC_STATE;
        return;
    end;

###### K10.6.4.15 Q element

<div class="documents-inline-definition-list">

I <sub>TXGPZ</sub>  
<div id="txgpz">

When a trace analyzer encounters a *Q element* which has a count of M executed instructions, it must proceed through the program image, analyzing each instruction until it has analyzed M instructions. If it encounters a conditional *P0 instruction*, the status of the condition code check for that instruction is <span class="small">UNKNOWN</span>. The status of these *P0 instructions* is not explicitly given in the trace element stream but it might be possible to infer the status of a given *P0 instruction* that is based on other trace that is generated. After the trace analyzer has analyzed M instructions, the following *Target Address element* indicates where PE execution continues.

</div>

</div>

**K10.6.4.15.1 AnalyzeQ()**

    // AnalyzeQ()
    // ==========
    // Analyzes a Q element.

    func AnalyzeQ(e : Element)
    begin
        CheckForReturnStackMatch();

        var further_analysis_possible : boolean;
        if e.payload.count > 0 then
            further_analysis_possible = TRUE;
        else
            further_analysis_possible = FALSE;
            DSTATE.sync_state = CONTEXT_STATE;
            // If we have no count then just wait to resync, it is not safe to guess
        end;

        var i : integer = 0;
        var decoded_inst : DecodedInst;
        while further_analysis_possible do
            if ProgramImage_DecodeAvailable() then
                decoded_inst = ProgramImage_DecodeNextInst();
                let addr : bits(64) = DSTATE.current_analyzer_state.address + decoded_inst.size;
                DSTATE.current_analyzer_state.address = addr;
            else
                DSTATE.sync_state = CONTEXT_STATE;
                return;
            end;

            i = i + 1;

            further_analysis_possible = (i < e.payload.count);
            OutputInstruction(decoded_inst);
        end;

        return;
    end;

###### K10.6.4.16 Timestamp element

**K10.6.4.16.1 AnalyzeTimestamp()**

    // AnalyzeTimestamp()
    // ==================
    // Analyzes a timestamp element.

    impdef func AnalyzeTimestamp(e : Element)
    begin
        return;
    end;

###### K10.6.4.17 Cycle Count element

<div class="documents-inline-definition-list">

I <sub>HTQDP</sub>  
<div id="htqdp">

To produce a total cycle count, a trace analyzer can cumulatively add the values from all *Cycle Count elements*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TVWLZ</sub>  
<div id="tvwlz">

A trace analyzer must not use the cycle count values in *Timestamp elements* to produce a total cycle count. Such cycle count values are not a *Cycle Count element*.

</div>

</div>

**K10.6.4.17.1 AnalyzeCycleCount()**

    // AnalyzeCycleCount()
    // ===================
    // Analyzes a cycle count element.

    impdef func AnalyzeCycleCount(e : Element)
    begin
        return;
    end;

###### K10.6.4.18 Functions

**K10.6.4.18.1 OutputInstruction()**

    // OutputInstruction()
    // ===================
    // Log that an instruction has been executed.

    func OutputInstruction(inst : DecodedInst)
    begin
        DSTATE.inst_out_count = DSTATE.inst_out_count + 1;
        return;
    end;

**K10.6.4.18.2 CheckReturnStackMatch()**

    // CheckForReturnStackMatch()
    // ==========================
    // Check if there is a return stack match, and log the result.

    func CheckForReturnStackMatch()
    begin
        if DSTATE.sync_state == CONTEXT_STATE then
            if !ReturnStack_IsEmpty() then
                let top : AddressHistoryBufferEntry = ReturnStack_Pop();
                DSTATE.current_analyzer_state.address = top.address;
                DSTATE.current_analyzer_state.sub_isa = top.sub_isa;
                DSTATE.sync_state = FULL_SYNC_STATE;
            end;
        end;

        return;
    end;

**K10.6.4.18.3 UpdateBranchState()**

    // UpdateBranchState()
    // ===================
    // Returns an updated state based on what was executed.

    func UpdateBranchState(inst : DecodedInst,
                           in_state : ReconstructState,
                           branch_was_taken : boolean) => ReconstructState
    begin
        var out_state : ReconstructState = DSTATE.current_analyzer_state;
        out_state.address        = in_state.address;
        out_state.sixty_four_bit = in_state.sixty_four_bit;
        out_state.sub_isa        = in_state.sub_isa;

        if branch_was_taken then
            if inst.branchtype == InstType_BRANCH_INDIR then
                DSTATE.sync_state = CONTEXT_STATE;
            else
                if inst.branchtype == InstType_BRANCH_DIR then
                    out_state.address = out_state.address + inst.addressoffset;
                else
                    out_state.address = out_state.address + inst.size;
                end;
                if !in_state.sixty_four_bit then
                    out_state.address[63:32] = Zeros{32};
                end;
                out_state.sub_isa = inst.next_sub_isa;
            end;
        else
            out_state.address = out_state.address + inst.size;
            if !out_state.sixty_four_bit then
                out_state.address[63:32] = Zeros{32};
            end;
        end;

        return out_state;
    end;

**K10.6.4.18.4 ProcessBranchInstruction()**

    // ProcessBranchInstruction()
    // ==========================
    // Store current state before a branch instruction, as it could change if there
    // is a misprediction.

    func ProcessBranchInstruction(inst : DecodedInst, branch_was_taken : boolean)
    begin
            DSTATE.most_recent_branch_state        = DSTATE.current_analyzer_state;
            DSTATE.most_recent_branch_decoded_inst = inst;
            DSTATE.most_recent_branch_was_taken    = branch_was_taken;
            DSTATE.next_analyzer_state = UpdateBranchState(inst, DSTATE.current_analyzer_state,
                                                           branch_was_taken);
            return;
    end;

**K10.6.4.18.5 DecodedInst()**

    // DecodedInst
    // ===========
    // Data extracted from an instruction.

    type DecodedInst of record {
        instruction : bits(32),    // The instruction itself
        branchtype : InstType,     // Type of P0 instruction
        is_link : boolean,         // Is it a linking branch?
        size : integer,            // Size (32 or 16)
        next_sub_isa : SubISA,     // sub_isa of the following instruction to be executed
        addressoffset : bits(64)
    };
