##### ​J1.4.441 CreateAccDescSVE

##### J1.4.441 CreateAccDescSVE

<div>

    // CreateAccDescSVE()
    // ==================
    // Access descriptor for general SVE loads/stores
    func CreateAccDescSVE(memop : MemOp, nontemporal : boolean, contiguous : boolean,
                          tagchecked : boolean) => AccessDescriptor
    begin
        let predicated : boolean = FALSE;
        return CreateAccDescSVE(memop, nontemporal, contiguous, predicated, tagchecked);
    end;
    func CreateAccDescSVE(memop : MemOp, nontemporal : boolean, contiguous : boolean,
                          predicated : boolean, tagchecked : boolean) => AccessDescriptor
    begin
        var accdesc : AccessDescriptor = NewAccDesc(AccessType_SVE);
        accdesc.nontemporal     = nontemporal;
        accdesc.read            = memop == MemOp_LOAD;
        accdesc.write           = memop == MemOp_STORE;
        accdesc.pan             = TRUE;
        accdesc.contiguous      = contiguous;
        accdesc.streamingsve    = InStreamingMode();
        if (accdesc.streamingsve && ImpDefBool(
              “No tag checking of SIMD&FP loads and stores in Streaming SVE mode”)) then
            accdesc.tagchecked  = FALSE;
        else
            accdesc.tagchecked  = tagchecked;
        end;
        accdesc.predicated      = predicated;
        return accdesc;
    end;

</div>
