##### ​J1.2.427 AArch64_dESBOperation

##### J1.2.427 AArch64_dESBOperation

<div>

    // AArch64_dESBOperation()
    // =======================
    // Perform the AArch64 ESB operation for a pending delegated SError exception.
    func AArch64_dESBOperation()
    begin
        assert IsFeatureImplemented(FEAT_E3DSE) && !ELUsingAArch32(EL3) && PSTATE.EL != EL3;
        // When FEAT_E3DSE is implemented, SCR_EL3.DSE might inject a delegated SError exception.
        var dsei_pending, dsei_masked : boolean;
        dsei_pending = EffectiveSCR_EL3_EnDSE() == ‘1’ && SCR_EL3().DSE == ‘1’;
        (dsei_masked, -) = AArch64_DelegatedSErrorTarget();
        if dsei_pending && dsei_masked then
            var target : bits(64) = Zeros{64};
            target[31] = ‘1’;                  // A
            target[24:0] = VSESR_EL3()[24:0];
            VDISR_EL3() = target;
            ClearPendingDelegatedSError();
        end;
        return;
    end;

</div>
