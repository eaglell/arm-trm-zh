##### ​J1.4.443 CreateAccDescSVENF

##### J1.4.443 CreateAccDescSVENF

<div>

    // CreateAccDescSVENF()
    // ====================
    // Access descriptor for non-fault SVE loads
    func CreateAccDescSVENF(contiguous : boolean, tagchecked : boolean) => AccessDescriptor
    begin
        var accdesc : AccessDescriptor = NewAccDesc(AccessType_SVE);
        accdesc.read            = TRUE;
        accdesc.pan             = TRUE;
        accdesc.nonfault        = TRUE;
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
