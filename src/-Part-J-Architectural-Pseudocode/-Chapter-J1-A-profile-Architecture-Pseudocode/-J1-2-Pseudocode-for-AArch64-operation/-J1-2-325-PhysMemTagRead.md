##### ​J1.2.325 PhysMemTagRead

##### J1.2.325 PhysMemTagRead

<div>

    // PhysMemTagRead()
    // ================
    // This is the hardware operation which perform a single-copy atomic,
    // Allocation Tag granule aligned, memory access from the tag in PA space.
    //
    // The function address the array using desc.paddress which supplies:
    // * A 52-bit physical address
    // * A single NS bit to select between Secure and Non-secure parts of the array.
    //
    // The accdesc descriptor describes the access type: normal, exclusive, ordered, streaming,
    // etc and other parameters required to access the physical memory or for setting syndrome
    // register in the event of an External abort.
    impdef func PhysMemTagRead(desc : AddressDescriptor,
                               accdesc : AccessDescriptor) => (PhysMemRetStatus, bits(4))
    begin
        return (ARBITRARY : PhysMemRetStatus, Zeros{4});
    end;

</div>
