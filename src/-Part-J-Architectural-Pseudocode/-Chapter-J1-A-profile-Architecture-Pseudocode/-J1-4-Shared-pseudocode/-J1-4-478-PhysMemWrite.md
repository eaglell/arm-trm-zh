##### ​J1.4.478 PhysMemWrite

##### J1.4.478 PhysMemWrite

<div>

    // PhysMemWrite()
    // ==============
    // Writes the value to memory, and returns the status of the write.
    // If there is an External abort on the write, the PhysMemRetStatus indicates this.
    // Otherwise the statuscode of PhysMemRetStatus is Fault_None.
    impdef func PhysMemWrite{size : integer{4, 8, 16, 32, 64, 128, 256, 512}}(desc : AddressDescriptor,
                                                                           accdesc : AccessDescriptor,
                                                                           va4 : bit,
                                                    value : bits(size)) => PhysMemRetStatus
    begin
        return ARBITRARY : PhysMemRetStatus;
    end;
    impdef func PhysMemWrite{size : integer{8, 16, 32, 64, 128, 256, 512}}(desc : AddressDescriptor,
                                                                           accdesc : AccessDescriptor,
                                                    value : bits(size)) => PhysMemRetStatus
    begin
        let va4 : bit = ‘0’;
        return PhysMemWrite{size}(desc, accdesc, va4, value);
    end;

</div>
