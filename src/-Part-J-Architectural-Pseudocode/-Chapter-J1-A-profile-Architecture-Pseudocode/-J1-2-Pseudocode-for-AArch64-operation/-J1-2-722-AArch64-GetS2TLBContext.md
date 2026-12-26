##### ​J1.2.722 AArch64_GetS2TLBContext

##### J1.2.722 AArch64_GetS2TLBContext

<div>

    // AArch64_GetS2TLBContext()
    // =========================
    // Gather translation context for accesses with IPA to match against TLB entries
    func AArch64_GetS2TLBContext(ss : SecurityState, ipa : FullAddress, tg : TGx) => TLBContext
    begin
        assert EL2Enabled();
        var tlbcontext : TLBContext;
        tlbcontext.ss       = ss;
        tlbcontext.regime   = Regime_EL10;
        tlbcontext.ipaspace = ipa.paspace;
        tlbcontext.vmid     = VMID();
        tlbcontext.tg       = tg;
        tlbcontext.ia       = ZeroExtend{64}(ipa.address);
        if IsFeatureImplemented(FEAT_TTCNP) then
            tlbcontext.cnp = if ipa.paspace == PAS_Secure then VSTTBR_EL2().CnP else VTTBR_EL2().CnP;
        else
            tlbcontext.cnp = ‘0’;
        end;
        tlbcontext.includes_s1  = FALSE;
        tlbcontext.includes_s2  = TRUE;
        tlbcontext.use_vmid     = TRUE;
        // This may be amended if Granule Protection Check passes
        tlbcontext.includes_gpt = FALSE;
        return tlbcontext;
    end;

</div>
