##### ​J1.2.667 TLBILevelMatch

##### J1.2.667 TLBILevelMatch

<div>

    // TLBILevelMatch()
    // ================
    // Determine whether the level information in a TLBI instruction matches a TLB entry.
    func TLBILevelMatch(tlbi : TLBIRecord, tlb_entry : TLBRecord) => boolean
    begin
        if tlbi.level == TLBILevel_Last && tlb_entry.walkstate.istable then
            return FALSE;
        end;
        if tlbi.from_aarch64 && !ResTLBITTL(tlbi.ttl) then
            if DecodeTLBITG(tlbi.ttl[3:2]) != tlb_entry.context.tg then
                return FALSE;
            elsif tlb_entry.walkstate.istable then
                return tlb_entry.walkstate.level < UInt(tlbi.ttl[1:0]);
            else
                return tlb_entry.walkstate.level == UInt(tlbi.ttl[1:0]);
            end;
        end;
        return TRUE;
    end;

</div>
