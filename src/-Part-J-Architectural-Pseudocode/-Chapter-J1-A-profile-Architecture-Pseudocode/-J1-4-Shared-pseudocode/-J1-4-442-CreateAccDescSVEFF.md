##### ​J1.4.442 CreateAccDescSVEFF

##### J1.4.442 CreateAccDescSVEFF

<div>

    // CreateAccDescSVEFF()
    // ====================
    // Access descriptor for first-fault SVE loads
    func CreateAccDescSVEFF(contiguous : boolean, tagchecked : boolean) => AccessDescriptor
    begin
        var accdesc : AccessDescriptor = NewAccDesc(AccessType_SVE);
        accdesc.read            = TRUE;
        accdesc.pan             = TRUE;
        accdesc.firstfault      = TRUE;
        accdesc.first           = TRUE;
        accdesc.contiguous      = contiguous;
        accdesc.streamingsve    = InStreamingMode();
        if (accdesc.streamingsve && ImpDefBool(
              “No tag checking of SIMD&FP loads and stores in Streaming SVE mode”)) then
            accdesc.tagchecked  = FALSE;
        else
            accdesc.tagchecked  = tagchecked;
        end;
        accdesc.predicated      = TRUE;
        return accdesc;
    end;

</div>
