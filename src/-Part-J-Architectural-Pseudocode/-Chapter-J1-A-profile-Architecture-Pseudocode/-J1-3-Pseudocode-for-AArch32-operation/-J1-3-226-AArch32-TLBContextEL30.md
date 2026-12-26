##### ​J1.3.226 AArch32_TLBContextEL30

##### J1.3.226 AArch32_TLBContextEL30

<div>

    // AArch32_TLBContextEL30()
    // ========================
    // Gather translation context for accesses under EL30 regime
    // (PL10 in Secure state and EL3 is A32) to match against TLB entries
    func AArch32_TLBContextEL30(va : bits(32)) => TLBContext
    begin
        var tlbcontext : TLBContext;
        tlbcontext.ss     = SS_Secure;
        tlbcontext.regime = Regime_EL30;
        if TTBCR_S().EAE == ‘1’ then
            tlbcontext.asid = ZeroExtend{MAX_ASIDBITS}(if TTBCR_S().A1 == ‘0’ then TTBR0_S().ASID
                                                                          else TTBR1_S().ASID);
        else
            tlbcontext.asid = ZeroExtend{MAX_ASIDBITS}(CONTEXTIDR_S().ASID);
        end;
        tlbcontext.tg = TGx_4KB;
        tlbcontext.ia = ZeroExtend{64}(va);
        if IsFeatureImplemented(FEAT_TTCNP) && TTBCR_S().EAE == ‘1’ then
            if AArch32_GetVARange(va, TTBCR_S().T0SZ, TTBCR_S().T1SZ) == VARange_LOWER then
                tlbcontext.cnp = TTBR0_S().CnP;
            else
                tlbcontext.cnp = TTBR1_S().CnP;
            end;
        else
            tlbcontext.cnp = ‘0’;
        end;
        return tlbcontext;
    end;

</div>
