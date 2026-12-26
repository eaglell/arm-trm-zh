##### ​J1.2.649 AArch64_TLBI_RPA

##### J1.2.649 AArch64_TLBI_RPA

<div>

    // AArch64_TLBI_RPA()
    // ==================
    // TLB Range Invalidate GPT Information by PA.
    // Invalidates cached copies of GPT entries from TLBs in the indicated
    // Shareability domain.
    // The invalidation applies to TLB entries containing GPT information relating
    // to the indicated physical address range.
    // When the indicated level is
    //     TLBILevel_Any  : this applies to TLB entries containing GPT information
    //                      from all levels of the GPT walk
    //     TLBILevel_Last : this applies to TLB entries containing GPT information
    //                      from the last level of the GPT walk
    func AArch64_TLBI_RPA(level : TLBILevel, Xt : bits(64), broadcast : Broadcast)
    begin
        assert IsFeatureImplemented(FEAT_RME) && PSTATE.EL == EL3;
        var r : TLBIRecord;
        var range_bits : AddressSize;
        var p : AddressSize;
        // r.security and r.regime do not apply for TLBI by PA operations
        r.op    = TLBIOp_RPA;
        r.level = level;
        r.attr  = TLBI_AllAttr;
        // SIZE field
        case Xt[47:44] of
            when ‘0000’ => range_bits = 12; // 4KB
            when ‘0001’ => range_bits = 14; // 16KB
            when ‘0010’ => range_bits = 16; // 64KB
            when ‘0011’ => range_bits = 21; // 2MB
            when ‘0100’ => range_bits = 25; // 32MB
            when ‘0101’ => range_bits = 29; // 512MB
            when ‘0110’ => range_bits = 30; // 1GB
            when ‘0111’ => range_bits = 34; // 16GB
            when ‘1000’ => range_bits = 36; // 64GB
            when ‘1001’ => range_bits = 39; // 512GB
            otherwise   => return;  // Reserved encoding, no TLB entries are required to be invalidated
        end;
        // If SIZE selects a range smaller than PGS, then PGS is used instead
        case DecodePGS(GPCCR_EL3().PGS) of
            when PGS_4KB  => p = 12;
            when PGS_16KB => p = 14;
            when PGS_64KB => p = 16;
            otherwise     => return; // Reserved encoding, no TLB entries are required to be invalidated
        end;
        if range_bits < p then
            range_bits = p;
        end;
        var BaseADDR : bits(NUM_PABITS) = Zeros{NUM_PABITS};
        case GPCCR_EL3().PGS of
            when ‘00’ => BaseADDR[51:12] = Xt[39:0];   // 4KB
            when ‘10’ => BaseADDR[51:14] = Xt[39:2];   // 16KB
            when ‘01’ => BaseADDR[51:16] = Xt[39:4];   // 64KB
        end;
        if IsFeatureImplemented(FEAT_D128) && AArch64_PASize() == 56 then
            BaseADDR[55:52] = Xt[43:40]; // Extension to Address
        end;
        // The calculation here automatically aligns BaseADDR to the size of
        // the region specified in SIZE. However, the architecture does not
        // require this alignment and if BaseADDR is not aligned to the region
        // specified by SIZE then no entries are required to be invalidated.
        let range_pbits : integer{} = range_bits;
        let start_addr : bits(NUM_PABITS) = (BaseADDR AND
                                               NOT ZeroExtend{NUM_PABITS}(Ones{range_pbits}));
        let end_addr : bits(NUM_PABITS)   = start_addr + ZeroExtend{NUM_PABITS}(Ones{range_pbits});
        // PASpace is not considered in TLBI by PA operations
        r.address     = ZeroExtend{64}(start_addr);
        r.end_address = ZeroExtend{64}(end_addr);
        let domains : bits(16) = TLBIDomains(broadcast, Xt[15:0]);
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
