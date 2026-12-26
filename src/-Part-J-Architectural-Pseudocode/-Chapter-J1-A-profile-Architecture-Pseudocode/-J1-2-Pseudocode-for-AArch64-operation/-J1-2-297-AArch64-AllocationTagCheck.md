##### ​J1.2.297
AArch64_AllocationTagCheck

##### J1.2.297 AArch64_AllocationTagCheck

<div>

    // AArch64_AllocationTagCheck()
    // ============================
    // Performs an Allocation Tag Check operation for a memory access and
    // returns whether the check passed.
    func AArch64_AllocationTagCheck(dataaddrdesc : AddressDescriptor,
                                    dataaccdesc : AccessDescriptor,
                                    ltag : bits(4)) => FaultRecord
    begin
        var fault : FaultRecord = NoFault(dataaccdesc, dataaddrdesc.vaddress);
        if dataaddrdesc.memattrs.tags == MemTag_AllocationTagged then
            var memstatus : PhysMemRetStatus;
            var readtag : bits(4);
            // Physical tagging needs no further translation, use the data PA to read the tag
            (memstatus, readtag) = PhysMemTagRead(dataaddrdesc, dataaccdesc);
            if IsFault(memstatus) then
                let iswrite : boolean = FALSE;
                return ExternalFault(memstatus, iswrite, dataaddrdesc, 1, dataaccdesc);
            end;
            if ltag != readtag then
                fault.statuscode = Fault_TagCheck;
            end;
        end;
        return fault;
    end;

</div>
