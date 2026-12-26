##### ​J1.2.262 LoadCheckGCSRecord

##### J1.2.262 LoadCheckGCSRecord

<div>

    // LoadCheckGCSRecord()
    // ====================
    // Validates the provided address against the top entry of the
    // current Guarded Control Stack.
    func LoadCheckGCSRecord(vaddress : bits(64), gcsinst_type : GCSInstruction) => bits(64)
    begin
        var ptr : bits(64);
        var recorded_va : bits(64);
        let privileged : boolean = PSTATE.EL != EL0;
        let accdesc : AccessDescriptor = CreateAccDescGCS(MemOp_LOAD, privileged);
        ptr = GetCurrentGCSPointer();
        recorded_va = Mem{64}(ptr, accdesc);
        if GCSReturnValueCheckEnabled(PSTATE.EL) && (recorded_va != vaddress) then
            GCSDataCheckException(gcsinst_type);
        end;
        return recorded_va;
    end;

</div>
