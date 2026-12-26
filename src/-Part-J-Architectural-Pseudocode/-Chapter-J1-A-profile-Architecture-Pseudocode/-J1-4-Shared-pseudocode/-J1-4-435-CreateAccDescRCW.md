##### ​J1.4.435 CreateAccDescRCW

##### J1.4.435 CreateAccDescRCW

<div>

    // CreateAccDescRCW()
    // ==================
    // Access descriptor for atomic read-check-write memory accesses
    func CreateAccDescRCW(modop : MemAtomicOp, soft : boolean, acquire : boolean,
                          release : boolean, tagchecked : boolean,
                          Rt : integer, Rs : integer) => AccessDescriptor
    begin
        let Rt2 : integer = -1;
        let Rs2 : integer = -1;
        return CreateAccDescRCW(modop, soft, acquire, release, tagchecked, Rt, Rt2, Rs, Rs2);
    end;
    func CreateAccDescRCW(modop : MemAtomicOp, soft : boolean, acquire : boolean,
                          release : boolean, tagchecked : boolean, Rt : integer, Rt2 : integer,
                          Rs : integer, Rs2 : integer) => AccessDescriptor
    begin
        var accdesc : AccessDescriptor = NewAccDesc(AccessType_GPR);
        accdesc.acqsc           = acquire;
        accdesc.relsc           = release;
        accdesc.rcw             = TRUE;
        accdesc.rcws            = soft;
        accdesc.atomicop        = TRUE;
        accdesc.modop           = modop;
        accdesc.read            = TRUE;
        accdesc.write           = TRUE;
        accdesc.pan             = TRUE;
        accdesc.tagchecked      = tagchecked;
        accdesc.Rt              = Rt;
        accdesc.Rt2             = Rt2;
        accdesc.Rs              = Rs;
        accdesc.Rs2             = Rs2;
        return accdesc;
    end;

</div>
