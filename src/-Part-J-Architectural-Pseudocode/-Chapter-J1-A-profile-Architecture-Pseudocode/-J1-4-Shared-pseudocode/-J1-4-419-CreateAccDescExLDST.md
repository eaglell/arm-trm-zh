##### ​J1.4.419 CreateAccDescExLDST

##### J1.4.419 CreateAccDescExLDST

<div>

    // CreateAccDescExLDST()
    // =====================
    // Access descriptor for general purpose register loads/stores with exclusive semantics
    func CreateAccDescExLDST(memop : MemOp, acqrel : boolean, tagchecked : boolean,
                             privileged : boolean) => AccessDescriptor
    begin
        let Rt : integer = -1;
        return CreateAccDescExLDST(memop, acqrel, tagchecked, privileged, Rt);
    end;
    // CreateAccDescExLDST()
    // =====================
    func CreateAccDescExLDST(memop : MemOp, acqrel : boolean, tagchecked : boolean,
                             privileged : boolean, Rt : integer) => AccessDescriptor
    begin
        let ispair : boolean = FALSE;
        let Rt2 : integer = -1;
        return CreateAccDescExLDST(memop, acqrel, tagchecked, privileged, ispair, Rt, Rt2);
    end;
    // CreateAccDescExLDST()
    // =====================
    func CreateAccDescExLDST(memop : MemOp, acqrel : boolean, tagchecked : boolean,
                             privileged : boolean, ispair : boolean,
                             Rt : integer, Rt2 : integer) => AccessDescriptor
    begin
        var accdesc : AccessDescriptor = NewAccDesc(AccessType_GPR);
        accdesc.acqsc           = acqrel && memop == MemOp_LOAD;
        accdesc.relsc           = acqrel && memop == MemOp_STORE;
        accdesc.exclusive       = TRUE;
        accdesc.el              = if !privileged then EL0 else PSTATE.EL;
        accdesc.read            = memop == MemOp_LOAD;
        accdesc.write           = memop == MemOp_STORE;
        accdesc.ispair          = ispair;
        accdesc.pan             = TRUE;
        accdesc.tagchecked      = tagchecked;
        accdesc.Rt              = Rt;
        accdesc.Rt2             = Rt2;
        return accdesc;
    end;

</div>
