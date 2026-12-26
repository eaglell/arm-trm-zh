##### ​J1.4.444 CreateAccDescTRBE

##### J1.4.444 CreateAccDescTRBE

<div>

    // CreateAccDescTRBE()
    // ===================
    // Access descriptor for memory accesses by Trace Buffer Unit
    func CreateAccDescTRBE(owning_ss : SecurityState, owning_el : bits(2)) => AccessDescriptor
    begin
        var mpam : MPAMinfo;
        if SelfHostedTraceEnabled() then
            mpam = GenMPAMAtEL(AccessType_TRBE, owning_el);
        else
            mpam = GenMPAMTRBE();
        end;
        var accdesc : AccessDescriptor = NewAccDesc(AccessType_TRBE, mpam);
        accdesc.el              = owning_el;
        accdesc.ss              = owning_ss;
        accdesc.write           = TRUE;
        return accdesc;
    end;

</div>
