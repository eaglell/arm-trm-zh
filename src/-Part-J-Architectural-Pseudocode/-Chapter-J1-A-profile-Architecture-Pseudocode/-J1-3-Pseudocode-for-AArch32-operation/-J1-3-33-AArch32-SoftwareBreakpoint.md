##### ​J1.3.33 AArch32_SoftwareBreakpoint

##### J1.3.33 AArch32_SoftwareBreakpoint

<div>

    // AArch32_SoftwareBreakpoint()
    // ============================
    func AArch32_SoftwareBreakpoint(immediate : bits(16))
    begin
        if ((EL2Enabled() && !ELUsingAArch32(EL2) &&
             (HCR_EL2().TGE == ‘1’ || MDCR_EL2().TDE == ‘1’)) || !ELUsingAArch32(EL1)) then
            AArch64_SoftwareBreakpoint(immediate);
        end;
        let accdesc : AccessDescriptor = CreateAccDescIFetch();
        var fault : FaultRecord = NoFault(accdesc, ARBITRARY : bits(64));
        fault.statuscode = Fault_Debug;
        fault.debugmoe   = DebugException_BKPT;
        AArch32_Abort(fault);
    end;

</div>
