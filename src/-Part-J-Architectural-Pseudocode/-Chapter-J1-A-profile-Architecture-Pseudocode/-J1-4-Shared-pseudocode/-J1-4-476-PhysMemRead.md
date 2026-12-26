##### ​J1.4.476 PhysMemRead

##### J1.4.476 PhysMemRead

<div>

    // PhysMemRead()
    // =============
    // Returns the value read from memory, and a status.
    // Returned value is UNKNOWN if an External abort occurred while reading the
    // memory.
    // Otherwise the PhysMemRetStatus statuscode is Fault_None.
    impdef func PhysMemRead{size : integer{4, 8, 16, 32, 64, 128, 256, 512}}(
                                                        desc : AddressDescriptor,
                                                        accdesc : AccessDescriptor,
                                                        va4 : bit
                                                ) => (PhysMemRetStatus, bits(size))
    begin
        return (ARBITRARY : PhysMemRetStatus, ARBITRARY : bits(size));
    end;
    impdef func PhysMemRead{size : integer{8, 16, 32, 64, 128, 256, 512}}(
                                                        desc : AddressDescriptor,
                                                        accdesc : AccessDescriptor
                                                ) => (PhysMemRetStatus, bits(size))
    begin
        let va4 : bit = ‘0’;
        return PhysMemRead{size}(desc, accdesc, va4);
    end;

</div>
