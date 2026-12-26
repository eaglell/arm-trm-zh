##### ​J1.4.426 CreateAccDescHDBSS

##### J1.4.426 CreateAccDescHDBSS

<div>

    // CreateAccDescHDBSS()
    // ====================
    // Access descriptor for appending entries to the HDBSS
    func CreateAccDescHDBSS(accdesc_in : AccessDescriptor) => AccessDescriptor
    begin
        var accdesc : AccessDescriptor = NewAccDesc(AccessType_HDBSS, accdesc_in.mpam);
        accdesc.el              = accdesc_in.el;
        accdesc.ss              = accdesc_in.ss;
        accdesc.write           = TRUE;
        return accdesc;
    end;

</div>
