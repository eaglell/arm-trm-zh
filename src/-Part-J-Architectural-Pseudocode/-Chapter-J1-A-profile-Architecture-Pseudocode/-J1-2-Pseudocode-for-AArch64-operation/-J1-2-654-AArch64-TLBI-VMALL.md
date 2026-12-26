##### ​J1.2.654 AArch64_TLBI_VMALL

##### J1.2.654 AArch64_TLBI_VMALL

<div>

    // AArch64_TLBI_VMALL()
    // ====================
    // Invalidate all stage 1 entries for the indicated translation regime with the
    // the indicated security state for all TLBs within the indicated broadcast
    // domain that match the indicated VMID (where applicable).
    // Note: stage 1 and stage 2 combined entries are in the scope of this operation.
    // Note: stage 2 only entries are not in the scope of this operation.
    func AArch64_TLBI_VMALL(security : SecurityState, regime_in : Regime,
                            vmid_in : bits(MAX_VMIDBITS), broadcast_in : Broadcast,
                            attr_in : TLBIMemAttr, Xt : bits(64))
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
        r.op           = TLBIOp_VMALL;
        r.from_aarch64 = TRUE;
        r.security     = security;
        r.regime       = regime;
        r.level        = TLBILevel_Any;
        r.vmid         = vmid;
        r.use_vmid     = UseVMID(regime);
        r.attr         = attr;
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
