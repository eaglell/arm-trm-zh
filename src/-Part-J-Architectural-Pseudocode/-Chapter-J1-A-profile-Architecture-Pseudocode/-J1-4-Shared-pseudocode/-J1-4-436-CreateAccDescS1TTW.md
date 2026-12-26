##### ​J1.4.436 CreateAccDescS1TTW

##### J1.4.436 CreateAccDescS1TTW

<div>

    // CreateAccDescS1TTW()
    // ====================
    // Access descriptor for stage 1 translation table walks
    func CreateAccDescS1TTW(toplevel : boolean,
                            varange : VARange,
                            accdesc_in : AccessDescriptor) => AccessDescriptor
    begin
        var accdesc : AccessDescriptor = NewAccDesc(AccessType_TTW, accdesc_in.mpam);
        accdesc.el              = accdesc_in.el;
        accdesc.ss              = accdesc_in.ss;
        accdesc.read            = TRUE;
        accdesc.toplevel        = toplevel;
        accdesc.varange         = varange;
        return accdesc;
    end;

</div>
