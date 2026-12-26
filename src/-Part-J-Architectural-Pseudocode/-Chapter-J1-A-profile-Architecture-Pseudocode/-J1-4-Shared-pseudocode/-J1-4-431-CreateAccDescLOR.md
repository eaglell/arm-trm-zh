##### ​J1.4.431 CreateAccDescLOR

##### J1.4.431 CreateAccDescLOR

<div>

    // CreateAccDescLOR()
    // ==================
    // Access descriptor for general purpose register loads/stores with limited ordering semantics
    func CreateAccDescLOR(memop : MemOp, tagchecked : boolean,
                          acqsc : boolean, Rt : integer) => AccessDescriptor
    begin
        var accdesc : AccessDescriptor = NewAccDesc(AccessType_GPR);
        accdesc.acqsc           = acqsc;
        accdesc.relsc           = memop == MemOp_STORE;
        accdesc.limitedordered  = TRUE;
        accdesc.read            = memop == MemOp_LOAD;
        accdesc.write           = memop == MemOp_STORE;
        accdesc.pan             = TRUE;
        accdesc.tagchecked      = tagchecked;
        accdesc.Rt              = Rt;
        return accdesc;
    end;

</div>
