##### ​J1.4.805 NoFault

##### J1.4.805 NoFault

<div>

    // NoFault()
    // =========
    // Return a clear fault record indicating no faults have occurred
    func NoFault() => FaultRecord
    begin
        var fault : FaultRecord;
        fault.vaddress = ARBITRARY : bits(64);
        fault.statuscode  = Fault_None;
        fault.accessdesc  = ARBITRARY : AccessDescriptor;
        fault.secondstage = FALSE;
        fault.s2fs1walk   = FALSE;
        fault.dirtybit    = FALSE;
        fault.overlay     = FALSE;
        fault.toplevel    = FALSE;
        fault.assuredonly = FALSE;
        fault.s1tagnotdata = FALSE;
        fault.tagaccess    = FALSE;
        fault.gpcfs2walk   = FALSE;
        fault.gpcf         = GPCNoFault();
        fault.hdbssf       = FALSE;
        return fault;
    end;
    // NoFault()
    // =========
    // Return a clear fault record indicating no faults have occurred for a specific access
    func NoFault(accdesc : AccessDescriptor) => FaultRecord
    begin
        var fault : FaultRecord = NoFault();
        fault.accessdesc = accdesc;
        fault.write      = !accdesc.read && accdesc.write;
        return fault;
    end;
    // NoFault()
    // =========
    func NoFault(accdesc : AccessDescriptor, vaddress : bits(64)) => FaultRecord
    begin
        var fault : FaultRecord = NoFault();
        fault.accessdesc = accdesc;
        fault.write      = !accdesc.read && accdesc.write;
        fault.vaddress   = vaddress;
        return fault;
    end;

</div>
