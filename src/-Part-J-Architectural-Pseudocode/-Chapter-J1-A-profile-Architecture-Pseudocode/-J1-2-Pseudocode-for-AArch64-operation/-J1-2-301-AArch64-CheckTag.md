##### ​J1.2.301 AArch64_CheckTag

##### J1.2.301 AArch64_CheckTag

<div>

    // AArch64_CheckTag()
    // ==================
    // Performs a Tag Check operation for a memory access and returns a FaultRecord indicating if
    // the check passed. If Tag Check Faults are asynchronously accumulated, a Tag Check Fault
    // exception is recorded in TFSR_ELx.
    func AArch64_CheckTag(memaddrdesc_in : AddressDescriptor, accdesc : AccessDescriptor,
                          readcheck : boolean, size : integer, ltag : bits(4)) => FaultRecord
    begin
        var memaddrdesc : AddressDescriptor = memaddrdesc_in;
        // NoFault() will set fault.write to FALSE to accesses that perform both a read and a write.
        var fault : FaultRecord            = NoFault(accdesc, memaddrdesc.vaddress);
        let granules : integer             = Max(size DIVRM TAG_GRANULE, 1);
        let forcesync : boolean            = accdesc.nonfault || (accdesc.firstfault && !accdesc.first);
        let tcf : TCFType                  = AArch64_EffectiveTCF(accdesc.el, readcheck);
        for i = 0 to granules - 1 do
            case memaddrdesc.memattrs.tags of
                when MemTag_AllocationTagged =>
                    fault = AArch64_AllocationTagCheck(memaddrdesc, accdesc, ltag);
                    if fault.statuscode == Fault_TagCheck then
                        if tcf == TCFType_Sync || forcesync then
                            fault.statuscode = Fault_TagCheck;
                            return fault;
                        elsif tcf == TCFType_Async then
                            AArch64_ReportTagCheckFault(accdesc.el, memaddrdesc.vaddress[55]);
                            fault.statuscode = Fault_None;
                            return fault;
                        else
                            // Tag Check Faults have no effect on the PE.
                            fault.statuscode = Fault_None;
                        end;
                    elsif fault.statuscode != Fault_None then
                        return fault;
                    end;
                when MemTag_CanonicallyTagged =>
                    if !AArch64_CanonicalTagCheck(memaddrdesc, ltag) then
                        if tcf == TCFType_Sync || forcesync then
                            fault.statuscode = Fault_TagCheck;
                            return fault;
                        elsif tcf == TCFType_Async then
                            AArch64_ReportTagCheckFault(accdesc.el, memaddrdesc.vaddress[55]);
                            return fault;
                        else
                            // Tag Check Faults have no effect on the PE.
                            pass;
                        end;
                    end;
                when MemTag_Untagged =>
                    pass;
                otherwise =>
                    unreachable;
            end;
            memaddrdesc.paddress.address = memaddrdesc.paddress.address + TAG_GRANULE;
            memaddrdesc.vaddress         = memaddrdesc.vaddress + TAG_GRANULE;
        end;
        return fault;
    end;

</div>
