##### ​J1.2.206 AArch64_WriteTagMem

##### J1.2.206 AArch64_WriteTagMem

<div>

    // AArch64_WriteTagMem()
    // =====================
    // Write to tag memory.
    func AArch64_WriteTagMem(regval : bits(64), cachetype : CacheType,
                             accdesc_in : AccessDescriptor, size : integer)
    begin
        assert accdesc_in.tagaccess;
        var accdesc : AccessDescriptor = accdesc_in;
        let vaddress : bits(64) = AlignDownSize{64}(regval, size as integer{16..2048});
        let count : integer     = size >> LOG2_TAG_GRANULE;
        var tag : bits(4);
        if cachetype == CacheType_TagZero then
            tag = ‘0000’;
        else
            tag = AArch64_AllocationTagFromAddress(vaddress);
        end;
        let aligned : boolean   = IsAlignedSize{64}(vaddress, TAG_GRANULE);
        assert aligned;
        accdesc.tagaccess = IsMTEEnabled(accdesc.el);
        var (memtagtype, memaddrdesc) = AArch64_TranslateTagAddress(vaddress, accdesc, aligned, size);
        // Check for aborts or debug exceptions
        if IsFault(memaddrdesc) then
            if IsDebugException(memaddrdesc.fault) then
                AArch64_Abort(memaddrdesc.fault);
            else
                memaddrdesc.fault.vaddress = regval;
                AArch64_Abort(memaddrdesc.fault);
            end;
        end;
        if !accdesc.tagaccess || memtagtype != MemTag_AllocationTagged then
            return;
        end;
        var memstatus : PhysMemRetStatus;
        for i = 0 to count-1 do
            memstatus = PhysMemTagWrite(memaddrdesc, accdesc, tag);
            if IsFault(memstatus) then
                HandleExternalWriteAbort(memstatus, memaddrdesc, 1, accdesc);
            end;
            memaddrdesc.paddress.address = memaddrdesc.paddress.address + TAG_GRANULE;
            memaddrdesc.vaddress         = memaddrdesc.vaddress + TAG_GRANULE;
        end;
        return;
    end;

</div>
