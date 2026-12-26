##### ​J1.2.251 GCSPOPM

##### J1.2.251 GCSPOPM

<div>

    // GCSPOPM()
    // =========
    // Called to pop a GCS procedure return record.
    func GCSPOPM() => bits(64)
    begin
        var ptr : bits(64);
        let privileged : boolean = PSTATE.EL != EL0;
        let accdesc : AccessDescriptor = CreateAccDescGCS(MemOp_LOAD, privileged);
        ptr = GetCurrentGCSPointer();
        let gcs_entry : bits(64) = Mem{64}(ptr, accdesc);
        if gcs_entry[1:0] != ‘00’ then
            GCSDataCheckException(GCSInstType_POPM);
        end;
        ptr = ptr + 8;
        SetCurrentGCSPointer(ptr);
        return gcs_entry;
    end;

</div>
