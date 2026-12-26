##### ​J1.2.666 TLBIDomains

##### J1.2.666 TLBIDomains

<div>

    // TLBIDomains()
    // =============
    // Determine the domains the TLBI operation is broadcast to
    readonly func TLBIDomains(broadcast_in : Broadcast, tlbid_in : bits(16)) => bits(16)
    begin
        assert broadcast_in != Broadcast_OSHnISH;
        var broadcast : Broadcast = broadcast_in;
        var tlbid : bits(16)      = tlbid_in;
        if !IsFeatureImplemented(FEAT_TLBID)        then return DEFAULT_TLBI_DOMAIN; end;
        if broadcast == Broadcast_NSH               then return DEFAULT_TLBI_DOMAIN; end;
        if broadcast == Broadcast_ISH_CnP           then return DEFAULT_TLBI_DOMAIN; end;
        if PSTATE.EL == EL3                         then return DEFAULT_TLBI_DOMAIN; end;
        if PSTATE.EL == EL0 && HCR_EL2().TGE == ‘1’ then return DEFAULT_TLBI_DOMAIN; end;
        let nos : integer{} = UInt(TLBIDIDR_EL1().NOS);
        assert nos <= 16;
        if broadcast == Broadcast_OSH && nos == 0 then
            return DEFAULT_TLBI_DOMAIN;
        end;
        let nis : integer{} = UInt(TLBIDIDR_EL1().NIS);
        assert nis <= 16;
        if broadcast == Broadcast_ISH && nis == 0 then
            return DEFAULT_TLBI_DOMAIN;
        end;
        if PSTATE.EL == EL2 then
            if broadcast == Broadcast_OSH then
                return ZeroExtend{16}(tlbid[nos-1:0]);
            else    // Broadcast_ISH
                return ZeroExtend{16}(tlbid[nis-1:0]);
            end;
        end;
        assert PSTATE.EL == EL1 || (PSTATE.EL == EL0 && HCR_EL2().TGE == ‘0’);
        if broadcast == Broadcast_ForcedISH then
            // For a TLBI instruction without an IS or OS qualifier executed at EL1, if HCR_EL2.FB
            // is 1 then the process for a TLBI IS instruction is followed as though TLBID is zero.
            broadcast = Broadcast_ISH;
            tlbid     = Zeros{16};
        end;
        assert broadcast IN {Broadcast_ISH, Broadcast_OSH};
        // If the Effective value of VTLBID(OS)En is 0 the TLBID field is not transformed.
        if ((HaveEL(EL3) && SCR_EL3().VTLBIDEn == ‘0’) || !IsHCRXEL2Enabled() ||
              (broadcast == Broadcast_OSH && HCRX_EL2().VTLBIDOSEn == ‘0’) ||
              (broadcast == Broadcast_ISH && HCRX_EL2().VTLBIDEn == ‘0’)) then
            if broadcast == Broadcast_OSH then
                return ZeroExtend{16}(tlbid[nos-1:0]);
            else    // Broadcast_ISH
                return ZeroExtend{16}(tlbid[nis-1:0]);
            end;
        end;
        if broadcast == Broadcast_OSH then
            let nvos : integer{} = UInt(TLBIDIDR_EL1().NVOS);
            assert (nos <= 8 && nvos <= 5) || (nos <= 16 && nvos <= 4);
            // If NVOS is 0, the TLBID field is ignored as only VTLBIDOS[n]_EL2.TD0 is implemented.
            let d : integer{} = if nvos == 0 then 0 else UInt(tlbid[nvos-1:0]);
            let s : integer{} = if nos <= 8 then 8 else 4;
            let n : integer = d DIVRM s;
            let m : integer = d MOD s;
            var vtlbid : bits(16);
            if nos <= 8 then
                vtlbid = ZeroExtend{16}(VTLBIDOS_EL2(n)[8*m+:8]);
            else
                vtlbid = VTLBIDOS_EL2(n)[16*m+:16];
            end;
            return ZeroExtend{16}(vtlbid[nos-1:0]);
        else    // Broadcast_ISH
            let nvis : integer{} = UInt(TLBIDIDR_EL1().NVIS);
            assert (nis <= 8 && nvis <= 5) || (nis <= 16 && nvis <= 4);
            // If NVIS is 0, the TLBID field is ignored as only VTLBID[n]_EL2.TD0 is implemented.
            let d : integer{} = if nvis == 0 then 0 else UInt(tlbid[nvis-1:0]);
            let s : integer{} = if nis <= 8 then 8 else 4;
            let n : integer = d DIVRM s;
            let m : integer = d MOD s;
            var vtlbid : bits(16);
            if nis <= 8 then
                vtlbid = ZeroExtend{16}(VTLBID_EL2(n)[8*m+:8]);
            else
                vtlbid = VTLBID_EL2(n)[16*m+:16];
            end;
            return ZeroExtend{16}(vtlbid[nis-1:0]);
        end;
    end;

</div>
