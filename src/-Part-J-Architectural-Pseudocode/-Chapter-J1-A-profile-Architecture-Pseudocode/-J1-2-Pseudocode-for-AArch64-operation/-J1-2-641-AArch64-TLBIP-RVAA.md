##### ​J1.2.641 AArch64_TLBIP_RVAA

##### J1.2.641 AArch64_TLBIP_RVAA

<div>

    // AArch64_TLBIP_RVAA()
    // ====================
    // Range invalidate by VA range all stage 1 TLB entries in the indicated
    // broadcast domain matching the indicated VMID (where regimesupports VMID)
    // and all ASID in the indicated regime with the indicated security state.
    // VA range related parameters are derived from Xt.
    // Note: stage 1 and stage 2 combined entries are in the scope of this operation.
    func AArch64_TLBIP_RVAA(security : SecurityState, regime_in : Regime, vmid_in : bits(MAX_VMIDBITS),
                            broadcast_in : Broadcast, level : TLBILevel, attr_in : TLBIMemAttr,
                            Xt : bits(128))
    begin
        assert PSTATE.EL IN {EL3, EL2, EL1};
        var broadcast : Broadcast   = AArch64_EffectiveBroadcast(broadcast_in);
        var attr      : TLBIMemAttr = attr_in;
        if attr == TLBI_AllAttr && ExcludeXS() then
            attr = TLBI_ExcludeXS;
        end;
        var regime : Regime   = regime_in;
        var vmid   : bits(MAX_VMIDBITS) = vmid_in;
        if ELIsInHost(EL0) then
            regime = Regime_EL20;
            vmid   = VMID_NONE;
        end;
        var r : TLBIRecord;
        r.op           = TLBIOp_RVAA;
        r.from_aarch64 = TRUE;
        r.security     = security;
        r.regime       = regime;
        r.vmid         = vmid;
        r.use_vmid     = UseVMID(regime);
        r.level        = level;
        r.attr         = attr;
        r.ttl[1:0]     = Xt[38:37];
        if IsFeatureImplemented(FEAT_TLBID) && Xt[32] == ‘1’ then
            r.d64      = TRUE;
            r.d128     = r.ttl[1:0] == ‘00’;
        else
            r.d64      = r.ttl[1:0] == ‘00’;
            r.d128     = TRUE;
        end;
        var valid : boolean;
        (valid, r.tg, r.address, r.end_address) = TLBIPRange(regime, Xt);
        if !valid then return; end;
        let domains : bits(16) = TLBIDomains(broadcast, Xt[15:0]);
        if (broadcast == Broadcast_OSH &&
              (IsBroadcast_OSHnISH() || OSHDomainExceedsNIS(domains))) then
            broadcast = Broadcast_OSHnISH;
        end;
        if broadcast == Broadcast_NSH then
            TLBI(r);
        else
            if IsZero(domains) || PEWithinTLBIDomain(domains) then
                TLBI(r);
            end;
            BroadcastTLBI(broadcast, r, domains);
        end;
        return;
    end;

</div>
