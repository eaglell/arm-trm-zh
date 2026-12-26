##### ​J1.3.19 AArch32_Abort

##### J1.3.19 AArch32_Abort

<div>

    // AArch32_Abort()
    // ===============
    // Abort and Debug exception handling in an AArch32 translation regime.
    func AArch32_Abort(fault : FaultRecord)
    begin
        // Check if routed to AArch64 state
        var route_to_aarch64 : boolean = ((IsExternalAbort(fault) &&
                                          !ELUsingAArch32(SyncExternalAbortTarget(fault))) ||
                                          (PSTATE.EL == EL0 && !ELUsingAArch32(EL1)));
        if !route_to_aarch64 && EL2Enabled() && !ELUsingAArch32(EL2) then
            route_to_aarch64 = (HCR_EL2().TGE == ‘1’ || IsSecondStage(fault) ||
                                (IsDebugException(fault) && MDCR_EL2().TDE == ‘1’));
        end;
        if route_to_aarch64 then
            AArch64_Abort(fault);
        end;
        if fault.accessdesc.acctype == AccessType_IFETCH then
            AArch32_TakePrefetchAbortException(fault);
        else
            AArch32_TakeDataAbortException(fault);
        end;
    end;

</div>
