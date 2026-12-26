##### ​J1.2.229
AArch64_SetExclusiveMonitors

##### J1.2.229 AArch64_SetExclusiveMonitors

<div>

    // AArch64_SetExclusiveMonitors()
    // ==============================
    // Sets the Exclusives monitors for the current PE to record the addresses associated
    // with the virtual address region of size bytes starting at address.
    func AArch64_SetExclusiveMonitors(address : bits(64), size : integer{1, 2, 4, 8, 16, 32},
                                      accdesc : AccessDescriptor)
    begin
        let aligned : boolean = IsAlignedSize(address, size);
        if AArch64_CheckAlignmentFault(address, accdesc, aligned, size) then
            let fault : FaultRecord = AlignmentFault(accdesc, address);
            AArch64_Abort(fault);
        end;
        let memaddrdesc : AddressDescriptor = AArch64_TranslateAddress(address, accdesc, aligned, size);
        // Check for aborts or debug exceptions
        if IsFault(memaddrdesc) then
            return;
        end;
        if memaddrdesc.memattrs.shareability != Shareability_NSH then
            MarkExclusiveGlobal(memaddrdesc.paddress, ProcessorID(), size);
        end;
        MarkExclusiveLocal(memaddrdesc.paddress, ProcessorID(), size);
        AArch64_MarkExclusiveVA(address, ProcessorID(), size);
    end;

</div>
