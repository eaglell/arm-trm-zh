##### ​J1.4.434 CreateAccDescNV2

##### J1.4.434 CreateAccDescNV2

<div>

    // CreateAccDescNV2()
    // ==================
    // Access descriptor nested virtualization memory indirection loads/stores
    func CreateAccDescNV2(memop : MemOp) => AccessDescriptor
    begin
        var accdesc : AccessDescriptor = NewAccDesc(AccessType_NV2);
        accdesc.el              = EL2;
        accdesc.ss              = SecurityStateAtEL(EL2);
        accdesc.read            = memop == MemOp_LOAD;
        accdesc.write           = memop == MemOp_STORE;
        return accdesc;
    end;

</div>
