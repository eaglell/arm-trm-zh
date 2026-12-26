##### ​J1.2.56 EffectivePMBLIMITR_EL1_nVM

##### J1.2.56 EffectivePMBLIMITR_EL1_nVM

<div>

    // EffectivePMBLIMITR_EL1_nVM()
    // ============================
    readonly func EffectivePMBLIMITR_EL1_nVM() => bit
    begin
        if !IsFeatureImplemented(FEAT_SPE_nVM) then
            return ‘0’;
        end;
        if HaveEL(EL2) then
            let (owning_ss, owning_el) : (SecurityState, bits(2)) = ProfilingBufferOwner();
            if ((owning_ss != SS_Secure || IsSecureEL2Enabled()) && owning_el == EL1 &&
                  PMSCR_EL2().EnVM == ‘0’) then
                return ‘0’;
            end;
        end;
        return PMBLIMITR_EL1().nVM;
    end;

</div>
