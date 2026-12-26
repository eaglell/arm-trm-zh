##### ​J1.2.661 OSHDomainExceedsNIS

##### J1.2.661 OSHDomainExceedsNIS

<div>

    // OSHDomainExceedsNIS()
    // =====================
    // Returns TRUE if a TLBI *OS* instruction affects TLBs in the Outer shareability domain,
    // but not in the Inner shareability domain.
    readonly func OSHDomainExceedsNIS(domains : bits(16)) => boolean
    begin
        // If the TLBID value exceeds the supported value in TLBIDIDR_EL1.NIS, then no TLBs in the
        // Inner Shareable shareability domain are guaranteed to be affected by the TLBI operation.
        let nis : integer{} = UInt(TLBIDIDR_EL1().NIS);
        return nis < 16 && !IsZero(domains[15:nis]);
    end;

</div>
