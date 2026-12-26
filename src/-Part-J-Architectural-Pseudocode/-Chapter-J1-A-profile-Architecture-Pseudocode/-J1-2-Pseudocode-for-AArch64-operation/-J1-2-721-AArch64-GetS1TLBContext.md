##### ​J1.2.721 AArch64_GetS1TLBContext

##### J1.2.721 AArch64_GetS1TLBContext

<div>

    // AArch64_GetS1TLBContext()
    // =========================
    // Gather translation context for accesses with VA to match against TLB entries
    func AArch64_GetS1TLBContext(regime : Regime, ss : SecurityState,
                                 va : bits(64), tg : TGx) => TLBContext
    begin
        var tlbcontext : TLBContext;
        case regime of
            when Regime_EL3 =>
                tlbcontext = AArch64_TLBContextEL3(ss, va, tg);
            when Regime_EL2 =>
                tlbcontext = AArch64_TLBContextEL2(ss, va, tg);
            when Regime_EL20 =>
                tlbcontext = AArch64_TLBContextEL20(ss, va, tg);
            when Regime_EL10 =>
                tlbcontext = AArch64_TLBContextEL10(ss, va, tg);
            otherwise =>
                unreachable;
        end;
        tlbcontext.includes_s1  = TRUE;
        // The following may be amended for EL1&0 Regime if caching of stage 2 is successful
        tlbcontext.includes_s2  = FALSE;
        tlbcontext.use_vmid     = UseVMID(regime);
        // The following may be amended if Granule Protection Check passes
        tlbcontext.includes_gpt = FALSE;
        return tlbcontext;
    end;

</div>
