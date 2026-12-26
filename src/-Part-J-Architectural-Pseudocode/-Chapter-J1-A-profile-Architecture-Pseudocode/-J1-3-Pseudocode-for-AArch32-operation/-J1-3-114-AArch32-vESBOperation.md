##### ​J1.3.114 AArch32_vESBOperation

##### J1.3.114 AArch32_vESBOperation

<div>

    // AArch32_vESBOperation()
    // =======================
    // Perform the ESB operation for virtual SError exceptions executed in AArch32 state.
    // If FEAT_E3DSE is implemented and there is no masked virtual SError exception
    // pending, then AArch64_dESBOperation() is called to perform the AArch64 ESB operation
    // for a pending delegated SError exception.
    func AArch32_vESBOperation()
    begin
        assert PSTATE.EL IN {EL0, EL1} && EL2Enabled();
        // Check for EL2 using AArch64 state
        if !ELUsingAArch32(EL2) then
            AArch64_vESBOperation();
            return;
        end;
        // If physical SError exceptions are routed to Hyp mode, and TGE is not set, then a virtual
        // SError exception might be pending.
        let vsei_pending : boolean = IsVirtualSErrorPending() && HCR().TGE == ‘0’ && HCR().AMO == ‘1’;
        let vsei_masked : boolean  = (PSTATE.A == ‘1’ || Halted() ||
                                      ExternalDebugInterruptsDisabled(EL1));
        // Check for a masked virtual SError pending
        if vsei_pending && vsei_masked then
            var syndrome : bits(32) = Zeros{32};
            syndrome[31]    = ‘1’;           // A
            syndrome[15:14] = VDFSR()[15:14];  // AET
            syndrome[12]    = VDFSR()[12];     // ExT
            syndrome[9]     = TTBCR().EAE;     // LPAE
            if TTBCR().EAE == ‘1’ then         // Long-descriptor format
                syndrome[5:0]    = ‘010001’; // STATUS
            else                             // Short-descriptor format
                syndrome[10, 3:0] = ‘10110’; // FS
            end;
            VDISR() = syndrome;
            ClearPendingVirtualSError();
        elsif IsFeatureImplemented(FEAT_E3DSE) && !ELUsingAArch32(EL3) then
            AArch64_dESBOperation();
        end;
        return;
    end;

</div>
