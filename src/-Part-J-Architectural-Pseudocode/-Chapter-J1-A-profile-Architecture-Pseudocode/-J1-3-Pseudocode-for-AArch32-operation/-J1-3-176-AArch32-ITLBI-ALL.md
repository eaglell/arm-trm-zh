##### ​J1.3.176 AArch32_ITLBI_ALL

##### J1.3.176 AArch32_ITLBI_ALL

<div>

    // AArch32_ITLBI_ALL()
    // ===================
    // Invalidate all instruction TLB entries for the indicated translation regime with the
    // the indicated security state for all TLBs within the indicated broadcast domain.
    // Invalidation applies to all applicable stage 1 and stage 2 entries.
    func AArch32_ITLBI_ALL(security : SecurityState, regime : Regime, vmid : bits(MAX_VMIDBITS),
                           broadcast_in : Broadcast, attr_in : TLBIMemAttr)
    begin
        assert PSTATE.EL IN {EL3, EL2, EL1};
        var attr : TLBIMemAttr = attr_in;
        let broadcast : Broadcast = AArch32_EffectiveBroadcast(broadcast_in);
        if ExcludeXS() then
            attr = TLBI_ExcludeXS;
        end;
        var r : TLBIRecord;
        r.op           = TLBIOp_IALL;
        r.from_aarch64 = FALSE;
        r.security     = security;
        r.regime       = regime;
        r.vmid         = vmid;
        r.use_vmid     = UseVMID(regime);
        r.level        = TLBILevel_Any;
        r.attr         = attr;
        TLBI(r);
        if broadcast != Broadcast_NSH then BroadcastTLBI(broadcast, r); end;
        return;
    end;

</div>
