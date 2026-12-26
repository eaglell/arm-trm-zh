##### ​J1.3.225 AArch32_TLBContextEL2

##### J1.3.225 AArch32_TLBContextEL2

<div>

    // AArch32_TLBContextEL2()
    // =======================
    // Gather translation context for accesses under EL2 regime to match against TLB entries
    func AArch32_TLBContextEL2(va : bits(32)) => TLBContext
    begin
        var tlbcontext : TLBContext;
        tlbcontext.ss     = SS_NonSecure;
        tlbcontext.regime = Regime_EL2;
        tlbcontext.ia     = ZeroExtend{64}(va);
        tlbcontext.tg     = TGx_4KB;
        tlbcontext.cnp    = if IsFeatureImplemented(FEAT_TTCNP) then HTTBR().CnP else ‘0’;
        return tlbcontext;
    end;

</div>
