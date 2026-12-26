##### ​J1.4.411 CreateAccDescA32LSMD

##### J1.4.411 CreateAccDescA32LSMD

<div>

    // CreateAccDescA32LSMD()
    // ======================
    // Access descriptor for A32 loads/store multiple general purpose registers
    func CreateAccDescA32LSMD(memop : MemOp) => AccessDescriptor
    begin
        var accdesc : AccessDescriptor = NewAccDesc(AccessType_GPR);
        accdesc.read            = memop == MemOp_LOAD;
        accdesc.write           = memop == MemOp_STORE;
        accdesc.pan             = TRUE;
        accdesc.a32lsmd         = TRUE;
        return accdesc;
    end;

</div>
