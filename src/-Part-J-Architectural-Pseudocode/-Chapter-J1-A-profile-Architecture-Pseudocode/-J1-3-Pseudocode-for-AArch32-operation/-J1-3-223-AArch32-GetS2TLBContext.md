##### ​J1.3.223 AArch32_GetS2TLBContext

##### J1.3.223 AArch32_GetS2TLBContext

<div>

    // AArch32_GetS2TLBContext()
    // =========================
    // Gather translation context for accesses with IPA to match against TLB entries
    func AArch32_GetS2TLBContext(ipa : FullAddress) => TLBContext
    begin
        assert ipa.paspace == PAS_NonSecure;
        var tlbcontext : TLBContext;
        tlbcontext.ss          = SS_NonSecure;
        tlbcontext.regime      = Regime_EL10;
        tlbcontext.ipaspace    = ipa.paspace;
        tlbcontext.vmid        = ZeroExtend{MAX_VMIDBITS}(VTTBR().VMID);
        tlbcontext.tg          = TGx_4KB;
        tlbcontext.includes_s1 = FALSE;
        tlbcontext.includes_s2 = TRUE;
        tlbcontext.ia          = ZeroExtend{64}(ipa.address);
        tlbcontext.cnp         = if IsFeatureImplemented(FEAT_TTCNP) then VTTBR().CnP else ‘0’;
        return tlbcontext;
    end;

</div>
