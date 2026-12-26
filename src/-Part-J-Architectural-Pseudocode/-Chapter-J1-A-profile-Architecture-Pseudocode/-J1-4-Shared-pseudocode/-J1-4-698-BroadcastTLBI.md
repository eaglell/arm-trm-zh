##### ​J1.4.698 BroadcastTLBI

##### J1.4.698 BroadcastTLBI

<div>

    // BroadcastTLBI()
    // ===============
    // IMPLEMENTATION DEFINED function to broadcast TLBI operation within the indicated broadcast
    // domain.
    impdef func BroadcastTLBI(broadcast : Broadcast, r : TLBIRecord)
    begin
        BroadcastTLBI(broadcast, r, DEFAULT_TLBI_DOMAIN);
    end;
    impdef func BroadcastTLBI(broadcast : Broadcast, r : TLBIRecord, domains : bits(16))
    begin
        return;
    end;

</div>
