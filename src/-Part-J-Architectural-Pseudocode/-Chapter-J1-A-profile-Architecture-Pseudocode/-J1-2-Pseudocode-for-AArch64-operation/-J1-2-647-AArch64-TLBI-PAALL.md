##### ​J1.2.647 AArch64_TLBI_PAALL

##### J1.2.647 AArch64_TLBI_PAALL

<div>

    // AArch64_TLBI_PAALL()
    // ====================
    // TLB Invalidate ALL GPT Information.
    // Invalidates cached copies of GPT entries from TLBs in the indicated
    // Shareability domain.
    // The invalidation applies to all TLB entries containing GPT information.
    func AArch64_TLBI_PAALL(broadcast : Broadcast)
    begin
        assert IsFeatureImplemented(FEAT_RME) && PSTATE.EL == EL3;
        var r : TLBIRecord;
        // r.security and r.regime do not apply for TLBI by PA operations
        r.op    = TLBIOp_PAALL;
        r.level = TLBILevel_Any;
        r.attr  = TLBI_AllAttr;
        let domains : bits(16) = TLBIDomains(broadcast, Zeros{16});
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
