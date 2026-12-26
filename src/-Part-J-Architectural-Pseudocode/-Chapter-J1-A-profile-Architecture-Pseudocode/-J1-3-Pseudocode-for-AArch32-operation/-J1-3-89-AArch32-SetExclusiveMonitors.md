##### ​J1.3.89
AArch32_SetExclusiveMonitors

##### J1.3.89 AArch32_SetExclusiveMonitors

<div>

    // AArch32_SetExclusiveMonitors()
    // ==============================
    // Sets the Exclusives monitors for the current PE to record the addresses associated
    // with the virtual address region of size bytes starting at address.
    func AArch32_SetExclusiveMonitors(address : bits(32), size : integer{1, 2, 4, 8, 16, 32})
    begin
        let acqrel : boolean = FALSE;
        let privileged : boolean = PSTATE.EL != EL0;
        let tagchecked : boolean = FALSE;
        let accdesc : AccessDescriptor = CreateAccDescExLDST(MemOp_LOAD, acqrel,
                                                                tagchecked, privileged);
        let aligned : boolean = IsAlignedSize(address, size);
        if !aligned then
            let fault : FaultRecord = AlignmentFault(accdesc, ZeroExtend{64}(address));
            AArch32_Abort(fault);
        end;
        let memaddrdesc : AddressDescriptor = AArch32_TranslateAddress(address, accdesc, aligned, size);
        // Check for aborts or debug exceptions
        if IsFault(memaddrdesc) then
            return;
        end;
        if memaddrdesc.memattrs.shareability != Shareability_NSH then
            MarkExclusiveGlobal(memaddrdesc.paddress, ProcessorID(), size);
        end;
        MarkExclusiveLocal(memaddrdesc.paddress, ProcessorID(), size);
        AArch32_MarkExclusiveVA(address, ProcessorID(), size);
    end;

</div>
