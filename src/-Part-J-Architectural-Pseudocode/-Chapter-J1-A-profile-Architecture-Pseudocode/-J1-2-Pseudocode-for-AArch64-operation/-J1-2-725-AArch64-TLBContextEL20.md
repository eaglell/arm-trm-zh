##### ​J1.2.725 AArch64_TLBContextEL20

##### J1.2.725 AArch64_TLBContextEL20

<div>

    // AArch64_TLBContextEL20()
    // ========================
    // Gather translation context for accesses under EL20 regime to match against TLB entries
    func AArch64_TLBContextEL20(ss : SecurityState, va : bits(64), tg : TGx) => TLBContext
    begin
        var tlbcontext : TLBContext;
        tlbcontext.ss     = ss;
        tlbcontext.regime = Regime_EL20;
        if IsFeatureImplemented(FEAT_ASID2) && IsTCR2EL2Enabled() && TCR2_EL2().A2 == ‘1’ then
            let varange : VARange = AArch64_GetVARange(va);
            tlbcontext.asid = if varange == VARange_LOWER then TTBR0_EL2().ASID else TTBR1_EL2().ASID;
        else
            tlbcontext.asid = if TCR_EL2().A1 == ‘0’ then TTBR0_EL2().ASID else TTBR1_EL2().ASID;
        end;
        if !IsFeatureImplemented(FEAT_ASID16) || TCR_EL2().AS == ‘0’ then
            tlbcontext.asid[15:8] = Zeros{8};
        end;
        tlbcontext.tg     = tg;
        tlbcontext.ia     = va;
        if IsFeatureImplemented(FEAT_TTCNP) then
            if AArch64_GetVARange(va) == VARange_LOWER then
                tlbcontext.cnp = TTBR0_EL2().CnP;
            else
                tlbcontext.cnp = TTBR1_EL2().CnP;
            end;
        else
            tlbcontext.cnp = ‘0’;
        end;
        return tlbcontext;
    end;

</div>
