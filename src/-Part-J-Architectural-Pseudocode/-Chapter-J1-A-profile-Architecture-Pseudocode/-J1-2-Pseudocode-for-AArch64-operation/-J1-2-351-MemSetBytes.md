##### ​J1.2.351 MemSetBytes

##### J1.2.351 MemSetBytes

<div>

    // MemSetBytes()
    // =============
    // Writes a byte of data to the given address ‘bytes’ times.
    // The integer return parameter indicates the number of bytes set. The AddressDescriptor and
    // PhysMemRetStatus parameters contain Fault or Abort information for the caller to handle.
    func MemSetBytes(toaddress : bits(64), data : bits(8),
                     bytes : MOPSBlockSize,
                     accdesc : AccessDescriptor) => (integer, AddressDescriptor, PhysMemRetStatus)
    begin
        var memaddrdesc : AddressDescriptor;
        var memstatus : PhysMemRetStatus;
        memaddrdesc.fault    = NoFault();
        memstatus.statuscode = Fault_None;
        let aligned : boolean = TRUE;
        var write : integer   = 0;                            // Bytes written
        // Write until all bytes are written or a fault is encountered.
        while write < bytes && !IsFault(memaddrdesc) && !IsFault(memstatus)
                                                    looplimit MaxMOPSBlockSize do
            (memaddrdesc, memstatus) = AArch64_MemSingleWrite{8}(toaddress + write, accdesc,
                                                                 aligned, data);
            write = write + 1;
        end;
        // Check all bytes were written.
        if IsFault(memaddrdesc) || IsFault(memstatus) then
            return (write - 1, memaddrdesc, memstatus);
        end;
        return (bytes, memaddrdesc, memstatus);
    end;

</div>
