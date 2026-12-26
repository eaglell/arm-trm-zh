##### ​J1.2.326 PhysMemTagWrite

##### J1.2.326 PhysMemTagWrite

<div>

    // PhysMemTagWrite()
    // =================
    // This is the hardware operation which perform a single-copy atomic,
    // Allocation Tag granule aligned, memory access to the tag in PA space.
    //
    // The function address the array using desc.paddress which supplies:
    // * A 52-bit physical address
    // * A single NS bit to select between Secure and Non-secure parts of the array.
    //
    // The accdesc descriptor describes the access type: normal, exclusive, ordered, streaming,
    // etc and other parameters required to access the physical memory or for setting syndrome
    // register in the event of an External abort.
    impdef func PhysMemTagWrite(desc : AddressDescriptor,
                                accdesc : AccessDescriptor,
                                value : bits(4)) => PhysMemRetStatus
    begin
        return ARBITRARY : PhysMemRetStatus;
    end;

</div>
