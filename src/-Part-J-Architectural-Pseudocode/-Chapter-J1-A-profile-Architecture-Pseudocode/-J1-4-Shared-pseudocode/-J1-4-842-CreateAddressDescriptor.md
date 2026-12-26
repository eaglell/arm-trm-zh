##### ​J1.4.842 CreateAddressDescriptor

##### J1.4.842 CreateAddressDescriptor

<div>

    // CreateAddressDescriptor()
    // =========================
    // Set internal members for address descriptor type to valid values
    func CreateAddressDescriptor(pa : FullAddress, memattrs : MemoryAttributes,
                                 accdesc : AccessDescriptor) => AddressDescriptor
    begin
        var addrdesc : AddressDescriptor;
        addrdesc.paddress = pa;
        addrdesc.memattrs = memattrs;
        addrdesc.fault    = NoFault(accdesc);
        return addrdesc;
    end;
    // CreateAddressDescriptor()
    // =========================
    // Set internal members for address descriptor type to valid values
    func CreateAddressDescriptor(va : bits(64), pa : FullAddress,
                                 memattrs : MemoryAttributes,
                                 accdesc : AccessDescriptor) => AddressDescriptor
    begin
        var addrdesc : AddressDescriptor;
        addrdesc.paddress  = pa;
        addrdesc.vaddress  = va;
        addrdesc.memattrs  = memattrs;
        addrdesc.fault     = NoFault(accdesc);
        addrdesc.s1assured = FALSE;
        return addrdesc;
    end;

</div>
