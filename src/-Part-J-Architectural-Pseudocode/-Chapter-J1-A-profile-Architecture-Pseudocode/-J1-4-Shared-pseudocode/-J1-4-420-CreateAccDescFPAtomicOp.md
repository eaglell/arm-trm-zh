##### ​J1.4.420 CreateAccDescFPAtomicOp

##### J1.4.420 CreateAccDescFPAtomicOp

<div>

    // CreateAccDescFPAtomicOp()
    // =========================
    // Access descriptor for FP atomic read-modify-write memory accesses
    func CreateAccDescFPAtomicOp(modop : MemAtomicOp, acquire : boolean, release : boolean,
                                 tagchecked : boolean) => AccessDescriptor
    begin
        var accdesc : AccessDescriptor = NewAccDesc(AccessType_FP);
        accdesc.acqsc           = acquire;
        accdesc.relsc           = release;
        accdesc.atomicop        = TRUE;
        accdesc.modop           = modop;
        accdesc.read            = TRUE;
        accdesc.write           = TRUE;
        accdesc.pan             = TRUE;
        accdesc.streamingsve    = InStreamingMode();
        if (accdesc.streamingsve && ImpDefBool(
              “No tag checking of SIMD&FP loads and stores in Streaming SVE mode”)) then
            accdesc.tagchecked  = FALSE;
        else
            accdesc.tagchecked  = tagchecked;
        end;
        return accdesc;
    end;

</div>
