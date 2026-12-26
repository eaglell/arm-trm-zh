##### ​J1.2.252 GCSPOPX

##### J1.2.252 GCSPOPX

<div>

    // GCSPOPX()
    // =========
    // Called to pop a GCS exception return record.
    func GCSPOPX()
    begin
        var ptr : bits(64);
        let privileged : boolean = PSTATE.EL != EL0;
        let accdesc : AccessDescriptor = CreateAccDescGCS(MemOp_LOAD, privileged);
        ptr = GetCurrentGCSPointer();
        // Check the lowest doubleword is correctly formatted
        let recorded_first_dword : bits(64) = Mem{64}(ptr, accdesc);
        if recorded_first_dword != Zeros{60}::‘1001’ then
            GCSDataCheckException(GCSInstType_POPX);
        end;
        // Ignore these loaded values, however they might have
        // faulted which is why we load them anyway
        let recorded_elr : bits(64) = Mem{64}(ptr+8, accdesc);
        let recorded_spsr : bits(64) = Mem{64}(ptr+16, accdesc);
        let recorded_lr : bits(64) = Mem{64}(ptr+24, accdesc);
        // Increment the pointer value
        ptr = ptr + 32;
        SetCurrentGCSPointer(ptr);
        return;
    end;

</div>
