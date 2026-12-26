##### ​J1.4.432 CreateAccDescLS64

##### J1.4.432 CreateAccDescLS64

<div>

    // CreateAccDescLS64()
    // ===================
    // Access descriptor for accelerator-supporting memory accesses
    func CreateAccDescLS64(memop : MemOp, withstatus : boolean, acqrel : boolean,
                           tagchecked : boolean) => AccessDescriptor
    begin
        var accdesc : AccessDescriptor = NewAccDesc(AccessType_GPR);
        accdesc.read            = memop == MemOp_LOAD;
        accdesc.write           = memop == MemOp_STORE;
        accdesc.acqsc           = memop == MemOp_LOAD && acqrel;
        accdesc.relsc           = memop == MemOp_STORE && acqrel;
        accdesc.pan             = TRUE;
        accdesc.ls64            = TRUE;
        accdesc.withstatus      = withstatus;
        accdesc.tagchecked      = tagchecked;
        return accdesc;
    end;

</div>
