##### ​J1.2.203 BFXPreferred

##### J1.2.203 BFXPreferred

<div>

    // BFXPreferred()
    // ==============
    //
    // Return TRUE if UBFX or SBFX is the preferred disassembly of a
    // UBFM or SBFM bitfield instruction. Must exclude more specific
    // aliases UBFIZ, SBFIZ, UXT[BH], SXT[BHW], LSL, LSR and ASR.
    func BFXPreferred(sf : bit, uns : bit, imms : bits(6), immr : bits(6)) => boolean
    begin
        // must not match UBFIZ/SBFIX alias
        if UInt(imms) < UInt(immr) then
            return FALSE;
        end;
        // must not match LSR/ASR/LSL alias (imms == 31 or 63)
        if imms == sf::‘11111’ then
            return FALSE;
        end;
        // must not match UXTx/SXTx alias
        if immr == ‘000000’ then
            // must not match 32-bit UXT[BH] or SXT[BH]
            if sf == ‘0’ && imms IN {‘000111’, ‘001111’} then
                return FALSE;
            end;
            // must not match 64-bit SXT[BHW]
            if sf::uns == ‘10’ && imms IN {‘000111’, ‘001111’, ‘011111’} then
                return FALSE;
            end;
        end;
        // must be UBFX/SBFX alias
        return TRUE;
    end;

</div>
