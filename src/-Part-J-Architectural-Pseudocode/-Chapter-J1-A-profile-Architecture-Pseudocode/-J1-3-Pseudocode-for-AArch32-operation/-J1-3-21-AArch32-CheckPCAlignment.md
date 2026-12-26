##### ​J1.3.21 AArch32_CheckPCAlignment

##### J1.3.21 AArch32_CheckPCAlignment

<div>

    // AArch32_CheckPCAlignment()
    // ==========================
    func AArch32_CheckPCAlignment()
    begin
        let pc : bits(32) = ThisInstrAddr{32}();
        if (CurrentInstrSet() == InstrSet_A32 && pc[1] == ‘1’) || pc[0] == ‘1’ then
            if AArch32_GeneralExceptionsToAArch64() then AArch64_PCAlignmentFault(); end;
            let accdesc : AccessDescriptor = CreateAccDescIFetch();
            var fault : FaultRecord = NoFault(accdesc, ZeroExtend{64}(pc));
            // Generate an Alignment fault Prefetch Abort exception
            fault.statuscode = Fault_Alignment;
            AArch32_Abort(fault);
        end;
    end;

</div>
