##### ​J1.3.222 AArch32_GetS1TLBContext

##### J1.3.222 AArch32_GetS1TLBContext

<div>

    // AArch32_GetS1TLBContext()
    // =========================
    // Gather translation context for accesses with VA to match against TLB entries
    func AArch32_GetS1TLBContext(regime : Regime, ss : SecurityState, va : bits(32)) => TLBContext
    begin
        var tlbcontext : TLBContext;
        case regime of
            when Regime_EL2  => tlbcontext = AArch32_TLBContextEL2(va);
            when Regime_EL10 => tlbcontext = AArch32_TLBContextEL10(ss, va);
            when Regime_EL30 => tlbcontext = AArch32_TLBContextEL30(va);
        end;
        tlbcontext.includes_s1 = TRUE;
        // The following may be amended for EL1&0 Regime if caching of stage 2 is successful
        tlbcontext.includes_s2 = FALSE;
        return tlbcontext;
    end;

</div>
