##### ​J1.2.660 IsBroadcast_OSHnISH

##### J1.2.660 IsBroadcast_OSHnISH

<div>

    // IsBroadcast_OSHnISH()
    // =====================
    // Returns TRUE if a TLBI *OS* instruction affects TLBs in the Outer shareability domain,
    // but not in the Inner shareability domain.
    readonly func IsBroadcast_OSHnISH() => boolean
    begin
        case PSTATE.EL of
            when EL3  => return FALSE;
            when EL2  => return IsSCTLR2EL2Enabled() && SCTLR2_EL2().TLBOSNIS == ‘1’;
            when EL1  => return IsSCTLR2EL1Enabled() && SCTLR2_EL1().TLBOSNIS == ‘1’;
            otherwise => unreachable;
        end;
    end;

</div>
