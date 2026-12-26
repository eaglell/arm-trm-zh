##### ​J1.4.422 CreateAccDescGCSSS1

##### J1.4.422 CreateAccDescGCSSS1

<div>

    // CreateAccDescGCSSS1()
    // =====================
    // Access descriptor for memory accesses to the Guarded Control Stack that switch stacks
    func CreateAccDescGCSSS1(privileged : boolean) => AccessDescriptor
    begin
        var accdesc : AccessDescriptor = NewAccDesc(AccessType_GCS);
        accdesc.el              = if !privileged then EL0 else PSTATE.EL;
        accdesc.atomicop        = TRUE;
        accdesc.modop           = MemAtomicOp_GCSSS1;
        accdesc.read            = TRUE;
        accdesc.write           = TRUE;
        return accdesc;
    end;

</div>
