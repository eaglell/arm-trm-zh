##### ​J1.2.241 AddGCSRecord

##### J1.2.241 AddGCSRecord

<div>

    // AddGCSRecord()
    // ==============
    // Generates and then writes a record to the current Guarded
    // control stack.
    func AddGCSRecord(vaddress : bits(64))
    begin
        var ptr : bits(64);
        let privileged : boolean = PSTATE.EL != EL0;
        let accdesc : AccessDescriptor = CreateAccDescGCS(MemOp_STORE, privileged);
        ptr = GetCurrentGCSPointer();
        // Store the record
        Mem{64}(ptr-8, accdesc) = vaddress;
        // Decrement the pointer value
        ptr = ptr - 8;
        SetCurrentGCSPointer(ptr);
        return;
    end;

</div>
