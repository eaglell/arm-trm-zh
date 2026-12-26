##### ​J1.4.433 CreateAccDescMOPS

##### J1.4.433 CreateAccDescMOPS

<div>

    // CreateAccDescMOPS()
    // ===================
    // Access descriptor for data memory copy and set instructions
    func CreateAccDescMOPS(memop : MemOp, privileged : boolean,
                           nontemporal : boolean) => AccessDescriptor
    begin
        var accdesc : AccessDescriptor = NewAccDesc(AccessType_GPR);
        accdesc.el              = if !privileged then EL0 else PSTATE.EL;
        accdesc.nontemporal     = nontemporal;
        accdesc.read            = memop == MemOp_LOAD;
        accdesc.write           = memop == MemOp_STORE;
        accdesc.pan             = TRUE;
        accdesc.mops            = TRUE;
        accdesc.tagchecked      = TRUE;
        return accdesc;
    end;

</div>
