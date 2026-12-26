##### ​J1.4.437 CreateAccDescS2TTW

##### J1.4.437 CreateAccDescS2TTW

<div>

    // CreateAccDescS2TTW()
    // ====================
    // Access descriptor for stage 2 translation table walks
    func CreateAccDescS2TTW(accdesc_in : AccessDescriptor) => AccessDescriptor
    begin
        var accdesc : AccessDescriptor = NewAccDesc(AccessType_TTW, accdesc_in.mpam);
        accdesc.el              = accdesc_in.el;
        accdesc.ss              = accdesc_in.ss;
        accdesc.read            = TRUE;
        return accdesc;
    end;

</div>
