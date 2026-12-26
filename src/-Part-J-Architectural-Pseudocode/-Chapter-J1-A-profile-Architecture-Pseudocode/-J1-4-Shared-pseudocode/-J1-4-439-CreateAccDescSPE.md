##### ​J1.4.439 CreateAccDescSPE

##### J1.4.439 CreateAccDescSPE

<div>

    // CreateAccDescSPE()
    // ==================
    // Access descriptor for memory accesses by Statistical Profiling unit
    func CreateAccDescSPE(owning_ss : SecurityState, owning_el : bits(2)) => AccessDescriptor
    begin
        let mpaminfo : MPAMinfo = GenMPAMAtEL(AccessType_SPE, owning_el);
        var accdesc : AccessDescriptor = NewAccDesc(AccessType_SPE, mpaminfo);
        accdesc.el              = owning_el;
        accdesc.ss              = owning_ss;
        accdesc.write           = TRUE;
        return accdesc;
    end;

</div>
