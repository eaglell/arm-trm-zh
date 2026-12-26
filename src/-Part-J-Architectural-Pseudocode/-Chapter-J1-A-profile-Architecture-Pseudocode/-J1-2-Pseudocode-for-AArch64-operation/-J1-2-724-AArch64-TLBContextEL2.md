##### ​J1.2.724 AArch64_TLBContextEL2

##### J1.2.724 AArch64_TLBContextEL2

<div>

    // AArch64_TLBContextEL2()
    // =======================
    // Gather translation context for accesses under EL2 regime to match against TLB entries
    func AArch64_TLBContextEL2(ss : SecurityState, va : bits(64), tg : TGx) => TLBContext
    begin
        var tlbcontext : TLBContext;
        tlbcontext.ss     = ss;
        tlbcontext.regime = Regime_EL2;
        tlbcontext.tg     = tg;
        tlbcontext.ia     = va;
        tlbcontext.cnp    = if IsFeatureImplemented(FEAT_TTCNP) then TTBR0_EL2().CnP else ‘0’;
        return tlbcontext;
    end;

</div>
