##### ​J1.2.281 AArch64_EffectiveOpScope

##### J1.2.281 AArch64_EffectiveOpScope

<div>

    // AArch64_EffectiveOpScope()
    // ==========================
    func AArch64_EffectiveOpScope(opscope_in : CacheOpScope) => CacheOpScope
    begin
        var opscope : CacheOpScope = opscope_in;
        if PSTATE.EL != EL1 then return opscope; end;
        if IsFeatureImplemented(FEAT_TLBID) then
            let fnb : bit = if IsHCRXEL2Enabled() then HCRX_EL2().FNB else ‘0’;
            case fnb::HCR_EL2().FB of
                when ‘00’ =>
                    pass;
                when ‘01’ =>
                    if opscope == CacheOpScope_ALLU then
                        // The operation is broadcast within the Inner Shareable shareability domain.
                        opscope = CacheOpScope_ALLUIS;
                    end;
                when ‘10’ =>
                    if opscope == CacheOpScope_ALLUIS then
                        // The operation only affects the PE on which the instruction is executed.
                        opscope = CacheOpScope_ALLU;
                    end;
                when ‘11’ =>
                    if opscope == CacheOpScope_ALLUIS then
                        // The operation is broadcast to PEs which would share TLB entries with the
                        // current PE if CnP were 1.
                        opscope = CacheOpScope_ALLUIS_CnP;
                    end;
            end;
        else
            if opscope == CacheOpScope_ALLU && EL2Enabled() && HCR_EL2().FB == ‘1’ then
                opscope = CacheOpScope_ALLUIS;
            end;
        end;
        return opscope;
    end;

</div>
