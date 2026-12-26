##### ​J1.2.309 AArch64_MemTagWrite

##### J1.2.309 AArch64_MemTagWrite

<div>

    // AArch64_MemTagWrite()
    // =====================
    // Store an Allocation Tag to memory.
    func AArch64_MemTagWrite(address : bits(64),
                             accdesc_in : AccessDescriptor,
                             value : bits(4)) => (AddressDescriptor, PhysMemRetStatus)
    begin
        assert accdesc_in.tagaccess;
        var accdesc : AccessDescriptor      = accdesc_in;
        var memaddrdesc : AddressDescriptor = ARBITRARY : AddressDescriptor;
        var memtagtype : MemTagType         = ARBITRARY : MemTagType;
        var memstatus : PhysMemRetStatus    = ARBITRARY : PhysMemRetStatus;
        memstatus.statuscode = Fault_None;
        let aligned : boolean = IsAlignedSize(address, TAG_GRANULE);
        // Stores of allocation tags must be aligned
        if !aligned then
            memaddrdesc.fault = AlignmentFault(accdesc, address);
            return (memaddrdesc, memstatus);
        end;
        accdesc.tagaccess = IsMTEEnabled(accdesc.el);
        (memtagtype, memaddrdesc) = AArch64_TranslateTagAddress(address, accdesc, aligned, TAG_GRANULE);
        // Check for aborts or debug exceptions
        if IsFault(memaddrdesc) then
            return (memaddrdesc, memstatus);
        end;
        if accdesc.tagaccess && memtagtype == MemTag_AllocationTagged then
            memstatus = PhysMemTagWrite(memaddrdesc, accdesc, value);
        end;
        return (memaddrdesc, memstatus);
    end;

</div>
