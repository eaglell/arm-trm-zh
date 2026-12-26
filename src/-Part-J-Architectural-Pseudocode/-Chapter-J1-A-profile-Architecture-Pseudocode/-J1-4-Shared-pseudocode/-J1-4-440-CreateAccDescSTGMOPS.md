##### ​J1.4.440 CreateAccDescSTGMOPS

##### J1.4.440 CreateAccDescSTGMOPS

<div>

    // CreateAccDescSTGMOPS()
    // ======================
    // Access descriptor for tag memory set instructions
    func CreateAccDescSTGMOPS(privileged : boolean, nontemporal : boolean) => AccessDescriptor
    begin
        var accdesc : AccessDescriptor = NewAccDesc(AccessType_GPR);
        accdesc.el              = if !privileged then EL0 else PSTATE.EL;
        accdesc.nontemporal     = nontemporal;
        accdesc.write           = TRUE;
        accdesc.pan             = TRUE;
        accdesc.mops            = TRUE;
        accdesc.tagaccess       = TRUE;
        return accdesc;
    end;

</div>
