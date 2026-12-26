##### ​J1.4.183 IsFault

##### J1.4.183 IsFault

<div>

    // IsFault()
    // =========
    // Return TRUE if a fault is associated with an address descriptor
    pure func IsFault(addrdesc : AddressDescriptor) => boolean
    begin
        return addrdesc.fault.statuscode != Fault_None;
    end;
    // IsFault()
    // =========
    // Return TRUE if a fault is associated with a memory access.
    pure func IsFault(fault : Fault) => boolean
    begin
        return fault != Fault_None;
    end;
    // IsFault()
    // =========
    // Return TRUE if a fault is associated with status returned by memory.
    pure func IsFault(retstatus : PhysMemRetStatus) => boolean
    begin
        return retstatus.statuscode != Fault_None;
    end;

</div>
