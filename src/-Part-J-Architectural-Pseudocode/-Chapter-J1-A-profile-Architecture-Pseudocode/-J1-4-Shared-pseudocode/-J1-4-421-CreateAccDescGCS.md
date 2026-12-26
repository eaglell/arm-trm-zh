##### ​J1.4.421 CreateAccDescGCS

##### J1.4.421 CreateAccDescGCS

<div>

    // CreateAccDescGCS()
    // ==================
    // Access descriptor for memory accesses to the Guarded Control Stack
    func CreateAccDescGCS(memop : MemOp, privileged : boolean) => AccessDescriptor
    begin
        var accdesc : AccessDescriptor = NewAccDesc(AccessType_GCS);
        accdesc.el              = if !privileged then EL0 else PSTATE.EL;
        accdesc.read            = memop == MemOp_LOAD;
        accdesc.write           = memop == MemOp_STORE;
        return accdesc;
    end;

</div>
