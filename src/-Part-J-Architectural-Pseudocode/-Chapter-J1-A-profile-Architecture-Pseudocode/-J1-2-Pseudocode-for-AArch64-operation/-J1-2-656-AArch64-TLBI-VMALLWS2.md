##### ​J1.2.656 AArch64_TLBI_VMALLWS2

##### J1.2.656 AArch64_TLBI_VMALLWS2

<div>

    // AArch64_TLBI_VMALLWS2()
    // =======================
    // Remove stage 2 dirty state from entries for the indicated translation regime
    // with the indicated security state for all TLBs within the indicated broadcast
    // domain that match the indicated VMID.
    func AArch64_TLBI_VMALLWS2(security : SecurityState, regime : Regime, vmid : bits(16),
                               broadcast_in : Broadcast, attr : TLBIMemAttr,
                               Xt : bits(64))
    begin
        assert PSTATE.EL IN {EL3, EL2};
        assert regime == Regime_EL10;
        if security == SS_Secure && HaveEL(EL3) && SCR_EL3().EEL2 == ‘0’ then
            return;
        end;
        var broadcast : Broadcast = broadcast_in;
        var r : TLBIRecord;
        r.op           = TLBIOp_VMALLWS2;
        r.from_aarch64 = TRUE;
        r.security     = security;
        r.regime       = regime;
        r.level        = TLBILevel_Any;
        r.vmid         = vmid;
        r.use_vmid     = TRUE;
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
