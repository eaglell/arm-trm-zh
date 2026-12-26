##### ​J1.2.308 AArch64_MemTagRead

##### J1.2.308 AArch64_MemTagRead

<div>

    // AArch64_MemTagRead()
    // ====================
    // Load an Allocation Tag from memory.
    func AArch64_MemTagRead(address : bits(64),
                            accdesc_in : AccessDescriptor
                            ) => (bits(4), AddressDescriptor, PhysMemRetStatus)
    begin
        assert accdesc_in.tagaccess;
        var accdesc : AccessDescriptor      = accdesc_in;
        var tag : bits(4)                   = ARBITRARY : bits(4);
        var memaddrdesc : AddressDescriptor = ARBITRARY : AddressDescriptor;
        var memtagtype : MemTagType         = ARBITRARY : MemTagType;
        var memstatus : PhysMemRetStatus    = ARBITRARY : PhysMemRetStatus;
        memstatus.statuscode = Fault_None;
        let aligned : boolean = TRUE;
        accdesc.tagaccess = IsMTEEnabled(accdesc.el);
        (memtagtype, memaddrdesc) = AArch64_TranslateTagAddress(address, accdesc, aligned, TAG_GRANULE);
        // Check for aborts or debug exceptions
        if IsFault(memaddrdesc) then
            return (tag, memaddrdesc, memstatus);
        end;
        if accdesc.tagaccess && memtagtype == MemTag_AllocationTagged then
            (memstatus, tag) = PhysMemTagRead(memaddrdesc, accdesc);
            return (tag, memaddrdesc, memstatus);
        elsif (IsFeatureImplemented(FEAT_MTE_CANONICAL_TAGS) &&
                 accdesc.tagaccess && memtagtype == MemTag_CanonicallyTagged) then
            tag = if address[55] == ‘0’ then ‘0000’ else ‘1111’;
            return (tag, memaddrdesc, memstatus);
        else
            // Otherwise read the tag as zero
            tag = ‘0000’;
            return (tag, memaddrdesc, memstatus);
        end;
    end;

</div>
