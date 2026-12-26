##### ​J1.2.645 AArch64_TLBI_ASID

##### J1.2.645 AArch64_TLBI_ASID

<div>

    // AArch64_TLBI_ASID()
    // ===================
    // Invalidate all stage 1 entries matching the indicated VMID (where regime supports)
    // and ASID in the parameter Xt in the indicated translation regime with the
    // indicated security state for all TLBs within the indicated broadcast domain.
    // Note: stage 1 and stage 2 combined entries are in the scope of this operation.
    func AArch64_TLBI_ASID(security : SecurityState, regime_in : Regime, vmid_in : bits(MAX_VMIDBITS),
                           broadcast_in : Broadcast, attr_in : TLBIMemAttr,
                           Xt :  bits(64))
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
        r.op           = TLBIOp_ASID;
        r.from_aarch64 = TRUE;
        r.security     = security;
        r.regime       = regime;
        r.vmid         = vmid;
        r.use_vmid     = UseVMID(regime);
        r.level        = TLBILevel_Any;
        r.attr         = attr;
        r.asid         = Xt[63:48];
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
