##### ​J1.4.414 CreateAccDescAT

##### J1.4.414 CreateAccDescAT

<div>

    // CreateAccDescAT()
    // =================
    // Access descriptor for address translation operations
    func CreateAccDescAT(ss : SecurityState, el : bits(2), ataccess : ATAccess) => AccessDescriptor
    begin
        var accdesc : AccessDescriptor = NewAccDesc(AccessType_AT);
        accdesc.el              = el;
        accdesc.ss              = ss;
        if ImpDefBool(“MPAM uses the EL targeted by the AT instruction”) then
            accdesc.mpam = GenMPAMAtEL(AccessType_AT, el);
        end;
        case ataccess of
            when ATAccess_Read =>
                accdesc.(read, write, pan) = (TRUE, FALSE, FALSE);
            when ATAccess_ReadPAN =>
                accdesc.(read, write, pan) = (TRUE, FALSE, TRUE);
            when ATAccess_Write =>
                accdesc.(read, write, pan) = (FALSE, TRUE, FALSE);
            when ATAccess_WritePAN =>
                accdesc.(read, write, pan) = (FALSE, TRUE, TRUE);
            when ATAccess_Any =>
                accdesc.(read, write, pan) = (FALSE, FALSE, FALSE);
        end;
        return accdesc;
    end;

</div>
