##### ​J1.4.742
EffectiveTRBLIMITR_EL1_nVM

##### J1.4.742 EffectiveTRBLIMITR_EL1_nVM

<div>

    // EffectiveTRBLIMITR_EL1_nVM()
    // ============================
    readonly func EffectiveTRBLIMITR_EL1_nVM() => bit
    begin
        if !SelfHostedTraceEnabled() then
            // If SelfHostedTraceEnabled() is FALSE, then this function is only called when
            // FEAT_TRBE_EXT is implemented.
            assert IsFeatureImplemented(FEAT_TRBE_EXT);
            return ‘1’;
        end;
        if IsFeatureImplemented(FEAT_TRBEv1p1) && HaveEL(EL2) then
            let (owning_ss, owning_el) : (SecurityState, bits(2)) = TraceBufferOwner();
            if ((owning_ss != SS_Secure || IsSecureEL2Enabled()) && owning_el == EL1 &&
                  TRFCR_EL2().DnVM == ‘1’) then
                return ‘0’;
            end;
        end;
        return TRBLIMITR_EL1().nVM;
    end;

</div>
