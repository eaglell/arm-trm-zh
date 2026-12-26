##### ​J1.4.428 CreateAccDescIFetch

##### J1.4.428 CreateAccDescIFetch

<div>

    // CreateAccDescIFetch()
    // =====================
    // Access descriptor for instruction fetches
    func CreateAccDescIFetch() => AccessDescriptor
    begin
        let accdesc : AccessDescriptor = NewAccDesc(AccessType_IFETCH);
        return accdesc;
    end;

</div>
