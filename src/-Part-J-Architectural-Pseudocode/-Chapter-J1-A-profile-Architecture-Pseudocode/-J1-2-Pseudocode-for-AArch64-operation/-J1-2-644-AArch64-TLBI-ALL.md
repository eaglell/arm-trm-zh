##### ​J1.2.644 AArch64_TLBI_ALL

##### J1.2.644 AArch64_TLBI_ALL

<div>

    // AArch64_TLBI_ALL()
    // ==================
    // Invalidate all entries for the indicated translation regime with the
    // the indicated security state for all TLBs within the indicated broadcast domain.
    // Invalidation applies to all applicable stage 1 and stage 2 entries.
    func AArch64_TLBI_ALL(security : SecurityState, regime : Regime,
                          broadcast_in : Broadcast, attr : TLBIMemAttr, Xt : bits(64))
    begin
        assert PSTATE.EL IN {EL3, EL2};
        var broadcast : Broadcast = broadcast_in;
        var r : TLBIRecord;
        r.op           = TLBIOp_ALL;
        r.from_aarch64 = TRUE;
        r.security     = security;
        r.regime       = regime;
        r.level        = TLBILevel_Any;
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
