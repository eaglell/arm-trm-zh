##### ​J1.2.428 AArch64_vESBOperation

##### J1.2.428 AArch64_vESBOperation

<div>

    // AArch64_vESBOperation()
    // =======================
    // Perform the AArch64 ESB operation for a masked pending virtual SError exception.
    // If FEAT_E3DSE is implemented and there is no masked virtual SError exception
    // pending, then AArch64_dESBOperation() is called to perform the AArch64 ESB operation
    // for a pending delegated SError exception.
    func AArch64_vESBOperation()
    begin
        assert PSTATE.EL IN {EL0, EL1} && EL2Enabled() && !ELUsingAArch32(EL2);
        // If physical SError exceptions are routed to EL2, and TGE is not set, then a virtual
        // SError exception might be pending.
        let vsei_pending : boolean = (IsVirtualSErrorPending() && EffectiveTGE() == ‘0’ &&
                                      (EffectiveHCR_AMO() == ‘1’ || EffectiveHCRX_EL2_TMEA() == ‘1’));
        let vsei_masked : boolean = PSTATE.A == ‘1’ || Halted() || ExternalDebugInterruptsDisabled(EL1);
        // Check for a masked virtual SError pending
        if vsei_pending && vsei_masked then
            // This function might be called for the interprocessing case, and INTdis is masking
            // the virtual SError exception.
            if ELUsingAArch32(EL1) then
                var target : bits(32) = Zeros{32};
                target[31]    = ‘1’;             // A
                target[15:14] = VDFSR()[15:14];  // AET
                target[12]    = VDFSR()[12];     // ExT
                target[9]     = TTBCR().EAE;     // LPAE
                if TTBCR().EAE == ‘1’ then       // Long-descriptor format
                    target[5:0]    = ‘010001’;   // STATUS
                else                             // Short-descriptor format
                    target[10, 3:0] = ‘10110’;   // FS
                end;
                VDISR() = target;
            else
                var target : bits(64) = Zeros{64};
                target[31]   = ‘1’;              // A
                target[24:0] = VSESR_EL2()[24:0];
                VDISR_EL2() = target;
            end;
            ClearPendingVirtualSError();
        elsif IsFeatureImplemented(FEAT_E3DSE) then
            AArch64_dESBOperation();
        end;
        return;
    end;

</div>
