##### ​J1.2.726 AArch64_TLBContextEL3

##### J1.2.726 AArch64_TLBContextEL3

<div>

    // AArch64_TLBContextEL3()
    // =======================
    // Gather translation context for accesses under EL3 regime to match against TLB entries
    func AArch64_TLBContextEL3(ss : SecurityState, va : bits(64), tg : TGx) => TLBContext
    begin
        var tlbcontext : TLBContext;
        tlbcontext.ss     = ss;
        tlbcontext.regime = Regime_EL3;
        tlbcontext.tg     = tg;
        tlbcontext.ia     = va;
        tlbcontext.cnp    = if IsFeatureImplemented(FEAT_TTCNP) then TTBR0_EL3().CnP else ‘0’;
        return tlbcontext;
    end;

</div>
