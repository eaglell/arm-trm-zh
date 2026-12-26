##### ​J1.2.226
AArch64_ExclusiveMonitorsPass

##### J1.2.226 AArch64_ExclusiveMonitorsPass

<div>

    // AArch64_ExclusiveMonitorsPass()
    // ===============================
    // Return TRUE if the Exclusives monitors for the current PE include all of the addresses
    // associated with the virtual address region of size bytes starting at address.
    // The immediately following memory write must be to the same addresses.
    // It is IMPLEMENTATION DEFINED whether the detection of memory aborts happens
    // before or after the check on the local Exclusives monitor. As a result a failure
    // of the local monitor can occur on some implementations even if the memory
    // access would give a memory abort.
    func AArch64_ExclusiveMonitorsPass(address : bits(64), size : integer{1, 2, 4, 8, 16, 32},
                                       accdesc : AccessDescriptor) => boolean
    begin
        let aligned : boolean = IsAlignedSize(address, size);
        if AArch64_CheckAlignmentFault(address, accdesc, aligned, size) then
            let fault : FaultRecord = AlignmentFault(accdesc, address);
            AArch64_Abort(fault);
        end;
        if !AArch64_IsExclusiveVA(address, ProcessorID(), size) then
            return FALSE;
        end;
        let memaddrdesc : AddressDescriptor = AArch64_TranslateAddress(address, accdesc, aligned, size);
        // Check for aborts or debug exceptions
        if IsFault(memaddrdesc) then
            AArch64_Abort(memaddrdesc.fault);
        end;
        var passed : boolean = IsExclusiveLocal(memaddrdesc.paddress, ProcessorID(), size);
        ClearExclusiveLocal(ProcessorID());
        if passed && memaddrdesc.memattrs.shareability != Shareability_NSH then
            passed = IsExclusiveGlobal(memaddrdesc.paddress, ProcessorID(), size);
        end;
        return passed;
    end;

</div>
