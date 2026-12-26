##### ​K10.6.5
ETE common pseudocode

##### K10.6.5 ETE common pseudocode

###### K10.6.5.1 Element ASL

**K10.6.5.1.1 Atom enumeration**

    // Atom
    // ====
    // Atom enum. Atoms are either E (taken) or N (not taken).
    type Atom of enumeration {
        Atom_E,
        Atom_N
    };

**K10.6.5.1.2 Element type**

    // ElementType
    // ===========
    // The kinds of trace elements produced by the parser and consumed by later
    // trace analyzer stages.

    type ElementType of enumeration {
        ElementType_TraceInfo,
        ElementType_Atom,
        ElementType_Exception,
        ElementType_SourceAddress,
        ElementType_Q,
        ElementType_TraceOn,
        ElementType_TargetAddress,
        ElementType_Context,
        ElementType_CycleCount,
        ElementType_TimeStamp,
        ElementType_Commit,
        ElementType_Cancel,
        ElementType_Discard,
        ElementType_Mispredict,
        ElementType_Event,
        ElementType_Overflow,
        ElementType_None
    };

    type ElementPayload of record {
        address : bits(64),
        sub_isa : SubISA,
        atomtype : Atom,
        count : integer,
        count_known : boolean,
        contextid : bits(32),
        vmid : bits(32),
        exceptionlevel : bits(2),
        security : SecurityState,
        sixtyfourbit : boolean,
        exceptiontype : bits(5),
        timestamp : bits(64),
        cyclecount : integer,
        cc_enabled : boolean,
        cc_threshold : integer,
        currentspecdepth : integer,
        events : bits(4)
    };

    type Element of record {
        kind : ElementType,
        payload : ElementPayload,
        committed : boolean
    };

    constant EL0 : bits(2) = '00';

**K10.6.5.1.3 AtomElement()**

    // AtomElement()
    // =============
    // Generates an Atom element based on the given atom.

    func AtomElement(t : Atom) => Element
    begin
        var a : Element;

        a.kind = ElementType_Atom;
        a.payload.atomtype = t;

        return a;
    end;

**K10.6.5.1.4 QElement()**

    // QElement()
    // ==========
    // Generates a Q element based on the number of elements
    // to resolve.

    func QElement(count : integer) => Element
    begin
        var a : Element;

        a.kind = ElementType_Q;
        a.payload.count = count;
        a.payload.count_known = TRUE;

        return a;
    end;

    // QElementUnknownCount()
    // ======================
    // Generates a Q element when the number of elements to resolve is not known.
    // The count value is ignored when count_known is FALSE.

    func QElementUnknownCount() => Element
    begin
        var a : Element;

        a.kind = ElementType_Q;
        a.payload.count = 0;
        a.payload.count_known = FALSE;

        return a;
    end;

**K10.6.5.1.5 CancelElement()**

    // CancelElement()
    // ===============
    // Generates a Cancel element based on a given number
    // of elements to cancel.

    func CancelElement(count : integer) => Element
    begin
        var a : Element;

        a.kind = ElementType_Cancel;
        a.payload.count = count;

        return a;
    end;

**K10.6.5.1.6 CommitElement()**

    // CommitElement()
    // ===============
    // Generates a commit element based on the
    // number of elements to commit.

    func CommitElement(count : integer) => Element
    begin
        var a : Element;

        a.kind = ElementType_Commit;
        a.payload.count = count;

        return a;
    end;

**K10.6.5.1.7 ContextElement()**

    // ContextElement()
    // ================
    // Generates a context element based on context ID, VMID,
    // Exception level, Security state and AArch32/64 state.

    func ContextElement(context_id : bits(32),
                        vmid : bits(32),
                        exception_level : bits(2),
                        secure : SecurityState,
                        sixty_four_bit : boolean) => Element
    begin
        var a : Element;

        a.kind = ElementType_Context;
        a.payload.contextid = context_id;
        a.payload.vmid = vmid;
        a.payload.exceptionlevel = exception_level;
        a.payload.security = secure;
        a.payload.sixtyfourbit = sixty_four_bit;

        return a;
    end;

**K10.6.5.1.8 CycleCountElement()**

    // CycleCountElement()
    // ===================
    // Generates a Cycle Count element based on a number of cycles.

    func CycleCountElement(count : integer) => Element
    begin
        var a : Element;

        a.kind = ElementType_CycleCount;
        a.payload.count = count;

        return a;
    end;

**K10.6.5.1.9 DiscardElement()**

    // DiscardElement()
    // ================
    // Generates a Discard element.

    func DiscardElement() => Element
    begin
        var a : Element;

        a.kind = ElementType_Discard;

        return a;
    end;

**K10.6.5.1.10 ExceptionElement()**

    // ExceptionElement()
    // ==================
    // Generates an Exception element based on the address to branch
    // to and the type of exception.

    func ExceptionElement(exception_type : bits(5), address : bits(64)) => Element
    begin
        var a : Element;

        a.kind = ElementType_Exception;
        a.payload.exceptiontype = exception_type;
        a.payload.address = address;

        return a;
    end;

**K10.6.5.1.11 EventElement()**

    // EventElement()
    // ==============
    // Generates an Event element based on the number of the event that fired.

    func EventElement(idx : bits(4)) => Element
    begin
        var a : Element;

        a.kind = ElementType_Event;
        a.payload.events = idx;

        return a;
    end;

**K10.6.5.1.12 MispredictElement()**

    // MispredictElement()
    // ===================
    // Generates a Mispredict element.

    func MispredictElement() => Element
    begin
        var a : Element;

        a.kind = ElementType_Mispredict;

        return a;
    end;

**K10.6.5.1.13 OverflowElement()**

    // OverflowElement()
    // =================
    // Generates an Overflow element.

    func OverflowElement() => Element
    begin
        var a : Element;

        a.kind = ElementType_Overflow;

        return a;
    end;

**K10.6.5.1.14 TimestampElement()**

    // TimestampElement()
    // ==================
    // Generates a Timestamp element based on a timestamp value
    // and a cycle count value.

    func TimestampElement(timestamp : bits(64), cycles : integer) => Element
    begin
        var a : Element;

        a.kind = ElementType_TimeStamp;
        a.payload.timestamp = timestamp;
        a.payload.cyclecount = cycles;

        return a;
    end;

**K10.6.5.1.15 TraceInfoElement()**

    // TraceInfoElement()
    // ==================
    // Generates a Trace Info element based on cycle counting parameters,
    // and speculation depth.

    func TraceInfoElement(cc_enabled : boolean,
                          cc_threshold : integer,
                          current_spec_depth : integer) => Element
    begin
        var a : Element;

        a.kind = ElementType_TraceInfo;
        a.payload.cc_enabled = cc_enabled;
        a.payload.cc_threshold = cc_threshold;
        a.payload.currentspecdepth = current_spec_depth;

        return a;
    end;

**K10.6.5.1.16 TraceOnElement()**

    // TraceOnElement()
    // ================
    // Generates a Trace On element.

    func TraceOnElement() => Element
    begin
        var a : Element;

        a.kind = ElementType_TraceOn;

        return a;
    end;

**K10.6.5.1.17 TargetAddressElement()**

    // TargetAddressElement()
    // ======================
    // Generates a Target Address element based on a given
    // address and sub_isa.

    func TargetAddressElement(reg : AddressHistoryBufferEntry) => Element
    begin
        var a : Element;
        a.kind = ElementType_TargetAddress;
        a.payload.address = reg.address;
        a.payload.sub_isa = reg.sub_isa;

        return a;
    end;

**K10.6.5.1.18 SourceAddressElement()**

    // SourceAddressElement()
    // ======================
    // Generates a Source Address element based on an instruction's address
    // and sub_isa.

    func SourceAddressElement(reg : AddressHistoryBufferEntry) => Element
    begin
        var a : Element;

        a.kind = ElementType_SourceAddress;
        a.payload.address = reg.address;
        a.payload.sub_isa = reg.sub_isa;

        return a;
    end;

###### K10.6.5.2 Decompressor enumerations

**K10.6.5.2.1 SubISA enumeration**

    // SubISA
    // ======
    // Represents sub instruction set.
    // IS0 = AArch32 or AArch64, IS1 = AArch32 Thumb
    type SubISA of enumeration {
        IS0,
        IS1
    };

**K10.6.5.2.2 SynchronizationState enumeration**

    // SynchronizationState
    // ====================
    // States to represent synchronization of the reconstructor, state
    // transitions as follows:
    // _______________________________________________
    // | Init State| Input             | Final State  |
    // |___________|___________________|______________|
    // | NOT_SYNC  | context element   | CONTEXT      |
    // | NOT_SYNC  | address element   | ADDRESS      |
    // | ADDRESS   | context element   | FULL_SYNC    |
    // | ADDRESS   | overflow element  | NOT_SYNC     |
    // | ADDRESS   | discard element   | NOT_SYNC     |
    // | ADDRESS   | trace on element  | NOT_SYNC     |
    // | ADDRESS   | atom element      | NOT_SYNC     |
    // | ADDRESS   | exception element | NOT_SYNC     |
    // | CONTEXT   | address element   | FULL_SYNC    |
    // | CONTEXT   | overflow element  | NOT_SYNC     |
    // | CONTEXT   | discard element   | NOT_SYNC     |
    // | CONTEXT   | trace on element  | NOT_SYNC     |
    // | FULL_SYNC | indirect branch   | CONTEXT      |
    // | FULL_SYNC | discard element   | NOT_SYNC     |
    // | FULL_SYNC | overflow element  | NOT_SYNC     |
    // | FULL_SYNC | trace on element  | NOT_SYNC     |
    // |___________|___________________|______________|

    type SynchronizationState of enumeration {
        NOT_SYNC_STATE, // Not syncing, need sync
        CONTEXT_STATE,  // Have context, need address
        ADDRESS_STATE,  // Have address, need context
        FULL_SYNC_STATE // Fully synced
    };

**K10.6.5.2.3 InstType enumeration**

    // InstType
    // ========
    // Instruction type. Cannot use BranchType as this does not cover other P0
    // non-branching instructions (WFE/WFI, ISB).
    // WFX counts as 'Other' if it is not a P0 element (see TRCIDR2.WFXMODE).

    type InstType of enumeration {
        InstType_BRANCH_DIR,   // Direct branch
        InstType_BRANCH_INDIR, // Indirect branch
        InstType_WFX,          // WFI/WFE instruction
        InstType_ISB,          // Instruction barrier
        InstType_OTHER         // Non-P0 instructions
    };

**K10.6.5.2.4 DSTATE**

    // DState
    // ======
    // Shared trace analyzer state used by the parsing, speculation resolution,
    // and analysis stages.

    type DState of record {
        IA : InstructionParserState,
        current_analyzer_state : ReconstructState,
        next_analyzer_state : ReconstructState,
        inst_out_count : integer,
        most_recent_branch_decoded_inst : DecodedInst,
        most_recent_branch_state : ReconstructState,
        most_recent_branch_was_taken : boolean,
        return_stack_clear_pending : boolean,
        stream_ptr : integer,
        sync_state : SynchronizationState
    };

    var DSTATE : DState;

###### K10.6.5.3 Decompressor functions

**K10.6.5.3.1 EndOfStream()**

    // EndOfStream()
    // =============
    // Returns TRUE if all the data in the stream has been consumed.

    impdef func EndOfStream() => boolean
    begin
        return ARBITRARY : boolean;
    end;

**K10.6.5.3.2 ReservedEncoding()**

    // ReservedEncoding()
    // ==================
    // The trace byte stream is not compliant to the protocol. The trace analyzer
    // has to stop.
    impdef func ReservedEncoding()
    begin
        ERROR("Reserved encoding");
        return;
    end;

**K10.6.5.3.3 ReadAndConsume()**

    // ReadAndConsume()
    // ================
    // Reads the next N bits from the trace byte stream and returns them.
    // The Stage 1 parser block provides the ASL1 implementation used by ASLRef.

**K10.6.5.3.4 ERROR()**

    // ERROR()
    // =======
    // Stops analysis after an unrecoverable trace error.

    impdef func ERROR(msg : string)
    begin
        assert(FALSE);
        return;
    end;

**K10.6.5.3.5 SBZ()**

    // SBZ()
    // =====
    // Raise an error if the field b is not zero.

    impdef func SBZ{N}(b : bits(N))
    begin
        if b != Zeros{N} then
            ERROR("SBZ field is not zero");
        end;
        return;
    end;

**K10.6.5.3.6 ResolutionQueue**

    // ResolutionQueue_Initialize()
    // ============================
    // If decompression starts at a Trace Info element that has a nonzero
    // speculation depth, the trace analyzer must wait until the speculation
    // of these unseen P0 elements has been resolved.
    //
    // Set the number of unseen P0 elements that are outstanding that need to be
    // resolved.

    impdef func ResolutionQueue_Initialize(i : integer)
    begin
        return;
    end;

    // ResolutionQueue_Uninitialized()
    // ===============================
    // Returns TRUE if the resolution queue is uninitialized.

    impdef func ResolutionQueue_Uninitialized() => boolean
    begin
        return FALSE;
    end;

    // ResolutionQueue_Aligned()
    // =========================
    // Returns TRUE if all the unseen P0 elements have been resolved.

    impdef func ResolutionQueue_Aligned() => boolean
    begin
        return FALSE;
    end;

    // ResolutionQueue_Align()
    // =======================
    // Mark the oldest oldest unseen P0 element as resolved.

    impdef func ResolutionQueue_Align()
    begin
        return;
    end;

    // ResolutionQueue_Length()
    // ========================
    // Returns the number of elements in the queue.

    impdef func ResolutionQueue_Length() => integer
    begin
        return 0;
    end;

    // ResolutionQueue_PopBack()
    // =========================
    // Discards the element at the back (youngest) of the queue.

    impdef func ResolutionQueue_PopBack()
    begin
        return;
    end;

    // ResolutionQueue_Back()
    // ======================
    // Returns the element at the back (youngest) of the queue.

    impdef func ResolutionQueue_Back() => Element
    begin
        return ARBITRARY : Element;
    end;

    // ResolutionQueue_PopFront()
    // ==========================
    // Removes the element at the front (oldest) from the queue.

    impdef func ResolutionQueue_PopFront()
    begin
        return;
    end;

    // ResolutionQueue_Front()
    // =======================
    // Returns the element at the front (oldest) of the queue.

    impdef func ResolutionQueue_Front() => Element
    begin
        return ARBITRARY : Element;
    end;

    // ResolutionQueue_CommitFront()
    // =============================
    // Commits the element at the front of the queue.

    impdef func ResolutionQueue_CommitFront()
    begin
        return;
    end;

    // ResolutionQueue_Push()
    // ======================
    // Add element e to the back of the queue.

    impdef func ResolutionQueue_Push(e : Element)
    begin
        return;
    end;

**K10.6.5.3.7 ReturnStack**

    // ReturnStack_Reset()
    // ====================
    // Resets the return stack.

    impdef func ReturnStack_Reset()
    begin
        return;
    end;

    // ReturnStack_Push(bits(64) addr, SubISA sub_isa)
    // ===============================================
    // Pushes onto the return stack.

    impdef func ReturnStack_Push(addr : bits(64), sub_isa : SubISA)
    begin
        return;
    end;

    // ReturnStack_Pop()
    // =================
    // Pops the top of the return stack.

    impdef func ReturnStack_Pop() => AddressHistoryBufferEntry
    begin
        return ARBITRARY : AddressHistoryBufferEntry;
    end;

    // ReturnStack_IsEmpty()
    // ======================
    // Returns TRUE iff the return stack is empty.

    impdef func ReturnStack_IsEmpty() => boolean
    begin
        return FALSE;
    end;

**K10.6.5.3.8 AddressHistoryBufferEntry()**

    // AddressHistoryBufferEntry
    // =========================
    // An entry in the address history buffer.
    type AddressHistoryBufferEntry of record {
        address : bits(64),
        sub_isa : SubISA
    };

**K10.6.5.3.9 AddressHistoryBuffer()**

    // AddressHistoryBuffer_Reset()
    // ============================
    // Resets the address history buffer.

    func AddressHistoryBuffer_Reset()
    begin
        for i = 0 to 2 do
            DSTATE.IA.address_history_buffer[[i]].address = Zeros{64};
            DSTATE.IA.address_history_buffer[[i]].sub_isa = IS0;
        end;
        return;
    end;

    // AddressHistoryBuffer_Add()
    // ==========================
    // Adds an address to the address history buffer.

    func AddressHistoryBuffer_Add(entry : AddressHistoryBufferEntry)
    begin
        DSTATE.IA.address_history_buffer[[2]] = DSTATE.IA.address_history_buffer[[1]];
        DSTATE.IA.address_history_buffer[[1]] = DSTATE.IA.address_history_buffer[[0]];
        DSTATE.IA.address_history_buffer[[0]] = entry;
        return;
    end;

    func AddressHistoryBuffer_Add(address : bits(64), sub_isa : SubISA)
    begin
        var entry : AddressHistoryBufferEntry;
        entry.address = address;
        entry.sub_isa = sub_isa;

        AddressHistoryBuffer_Add(entry);
        return;
    end;

    // AddressHistoryBuffer_Get()
    // ==========================
    // Returns the given entry from the address history buffer.
    func AddressHistoryBuffer_Get(n : integer) => AddressHistoryBufferEntry
    begin
        assert n < 3;
        return DSTATE.IA.address_history_buffer[[n]];
    end;

**K10.6.5.3.10 ProgramImage**

    // ProgramImage_DecodeNextInst()
    // ==============================
    // Returns the decoded next instruction in the program image.

    impdef func ProgramImage_DecodeNextInst() => DecodedInst
    begin
        return ARBITRARY : DecodedInst;
    end;

    // ProgramImage_DecodeAvailable()
    // ===============================
    // Returns TRUE iff we are currently inside the program image.

    impdef func ProgramImage_DecodeAvailable() => boolean
    begin
        return FALSE;
    end;

**K10.6.5.3.11 ExceptionWithUnknownAddress()**

    // ExceptionWithUnknownAddress()
    // =============================
    // Does this exception type have an unknown
    // prefered exception return address.

    func ExceptionWithUnknownAddress(e : Element) => boolean
    begin
        case e.payload.exceptiontype[4:0] of
            when '00000', '11001' =>
                return TRUE;
            otherwise =>
                return FALSE;
        end;
    end;

###### K10.6.5.4 Data encodings

**K10.6.5.4.1 POD()**

    // POD()
    // =====
    // Return data from stream in Plain Old Data Little Endian format.

    func POD{N, S}(stream : bits(S)) => bits(N)
    begin
        return ReadAndConsume{N, S}(stream);
    end;

**K10.6.5.4.2 ULEB128()**

    // ULEB128()
    // =========
    // Gets N bits of continuable data from the stream.

    func ULEB128{N, S}(stream : bits(S)) => bits(N)
    begin
        return BitReplacement{N, S}(stream, Zeros{N});
    end;

**K10.6.5.4.3 BitReplacement()**

    // BitReplacement()
    // ================
    // Gets N bits of continuable, bit replacement data from the stream.

    func BitReplacement{N, S}(stream : bits(S), original : bits(N)) => bits(N)
    begin
        var r : bits(N) = original;

        var i : integer = 0;
        var byte : bits(8);
        repeat
            byte = ReadAndConsume{8, S}(stream);
            for j = 0 to 6 do
                if i + j < N then
                    r[i + j] = byte[j];
                end;
            end;
            i = i + 7;
        until byte[7] == '0' || i >= N - 8;

        if byte[7] == '1' then
            byte = ReadAndConsume{8, S}(stream);
            for j = 0 to 7 do
                if i + j < N then
                    r[i + j] = byte[j];
                end;
            end;
            var end_stream : integer = N MOD 7;
            if end_stream == 0 then end_stream = 7; end;
            if i + 8 > N then
                for k = end_stream to 7 do
                    if byte[k] != '0' then
                        ERROR("SBZ violation");
                    end;
                end;
            end;
        end;

        return r;
    end;
