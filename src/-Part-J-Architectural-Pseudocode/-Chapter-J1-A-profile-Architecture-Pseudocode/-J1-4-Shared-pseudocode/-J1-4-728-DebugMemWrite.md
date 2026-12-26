##### ​J1.4.728 DebugMemWrite

##### J1.4.728 DebugMemWrite

<div>

    // DebugMemWrite()
    // ===============
    // Write data to memory one byte at a time. Starting at the passed virtual address.
    // Used by SPE and TRBE.
    func DebugMemWrite(vaddress : bits(64), accdesc : AccessDescriptor,
                       aligned : boolean, data : bits(8)) => (PhysMemRetStatus, AddressDescriptor)
    begin
        var memstatus : PhysMemRetStatus = ARBITRARY : PhysMemRetStatus;
        // Translate virtual address
        var addrdesc : AddressDescriptor;
        let size : integer = 1;
        addrdesc = AArch64_TranslateAddress(vaddress, accdesc, aligned, size);
        if IsFault(addrdesc) then
            return (memstatus, addrdesc);
        end;
        memstatus = PhysMemWrite{8}(addrdesc, accdesc, data);
        return (memstatus, addrdesc);
    end;

</div>
