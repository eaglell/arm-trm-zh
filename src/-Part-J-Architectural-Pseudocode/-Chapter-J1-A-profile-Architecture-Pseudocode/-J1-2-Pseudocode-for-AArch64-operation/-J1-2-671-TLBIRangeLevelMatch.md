##### ​J1.2.671 TLBIRangeLevelMatch

##### J1.2.671 TLBIRangeLevelMatch

<div>

    // TLBIRangeLevelMatch()
    // =====================
    // Determine whether the level information in a TLBI range instruction matches a TLB entry.
    func TLBIRangeLevelMatch(tlbi : TLBIRecord, tlb_entry : TLBRecord) => boolean
    begin
        if tlbi.level == TLBILevel_Last && tlb_entry.walkstate.istable then
            return FALSE;
        end;
        if tlbi.from_aarch64 && !ResTLBIRTTL(tlbi.tg, tlbi.ttl[1:0]) then
            if tlb_entry.walkstate.istable then
                return tlb_entry.walkstate.level < UInt(tlbi.ttl[1:0]);
            else
                return tlb_entry.walkstate.level == UInt(tlbi.ttl[1:0]);
            end;
        end;
        return TRUE;
    end;

</div>
