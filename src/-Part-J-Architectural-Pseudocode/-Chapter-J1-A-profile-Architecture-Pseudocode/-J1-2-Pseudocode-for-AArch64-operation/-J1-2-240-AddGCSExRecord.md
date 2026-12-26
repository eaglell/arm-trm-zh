##### ​J1.2.240 AddGCSExRecord

##### J1.2.240 AddGCSExRecord

<div>

    // AddGCSExRecord()
    // ================
    // Generates and then writes an exception record to the
    // current Guarded Control Stack.
    func AddGCSExRecord(elr : bits(64), spsr : bits(64), lr : bits(64))
    begin
        var ptr : bits(64);
        let privileged : boolean = PSTATE.EL != EL0;
        let accdesc : AccessDescriptor = CreateAccDescGCS(MemOp_STORE, privileged);
        ptr = GetCurrentGCSPointer();
        // Store the record
        Mem{64}(ptr-8, accdesc) = lr;
        Mem{64}(ptr-16, accdesc) = spsr;
        Mem{64}(ptr-24, accdesc) = elr;
        Mem{64}(ptr-32, accdesc) = Zeros{60}::‘1001’;
        // Decrement the pointer value
        ptr = ptr - 32;
        SetCurrentGCSPointer(ptr);
        return;
    end;

</div>
