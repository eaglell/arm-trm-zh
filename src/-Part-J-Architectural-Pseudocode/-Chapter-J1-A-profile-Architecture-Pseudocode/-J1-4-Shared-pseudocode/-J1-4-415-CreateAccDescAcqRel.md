##### ​J1.4.415 CreateAccDescAcqRel

##### J1.4.415 CreateAccDescAcqRel

<div>

    // CreateAccDescAcqRel()
    // =====================
    // Access descriptor for general purpose register loads/stores with ordering semantics
    func CreateAccDescAcqRel(memop : MemOp, tagchecked : boolean, acqsc : boolean) => AccessDescriptor
    begin
        let Rt : integer = -1;
        return CreateAccDescAcqRel(memop, tagchecked, acqsc, Rt);
    end;
    func CreateAccDescAcqRel(memop : MemOp, tagchecked : boolean,
                             acqsc : boolean, Rt : integer) => AccessDescriptor
    begin
        let ispair : boolean = FALSE;
        let lscp : boolean = FALSE;
        let Rt2 : integer = -1;
        return CreateAccDescAcqRel(memop, tagchecked, ispair, acqsc, lscp, Rt, Rt2);
    end;
    func CreateAccDescAcqRel(memop : MemOp, tagchecked : boolean, ispair : boolean,
                             acqsc : boolean, lscp : boolean,
                             Rt : integer, Rt2 : integer) => AccessDescriptor
    begin
        var accdesc : AccessDescriptor = NewAccDesc(AccessType_GPR);
        accdesc.acqsc           = acqsc;
        accdesc.relsc           = memop == MemOp_STORE;
        accdesc.read            = memop == MemOp_LOAD;
        accdesc.write           = memop == MemOp_STORE;
        accdesc.pan             = TRUE;
        accdesc.tagchecked      = tagchecked;
        accdesc.ispair          = ispair;
        accdesc.lscp            = lscp;
        accdesc.Rt              = Rt;
        accdesc.Rt2             = Rt2;
        return accdesc;
    end;

</div>
