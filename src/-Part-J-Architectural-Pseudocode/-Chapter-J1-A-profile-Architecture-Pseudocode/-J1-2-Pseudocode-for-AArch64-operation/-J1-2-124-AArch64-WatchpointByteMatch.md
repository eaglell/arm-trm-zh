##### ​J1.2.124
AArch64_WatchpointByteMatch

##### J1.2.124 AArch64_WatchpointByteMatch

<div>

    // AArch64_WatchpointByteMatch()
    // =============================
    func AArch64_WatchpointByteMatch(n : integer, vaddress : bits(64)) => boolean
    begin
        let dbgtop : AddressSize        = DebugAddrTop();
        let cmpbottom : integer{}       = if DBGWVR_EL1(n)[2] == ‘1’ then 2 else 3;// Word or doubleword
        var bottom : integer{}          = cmpbottom;
        let select : integer{}          = UInt(vaddress[cmpbottom-1:0]);
        var byte_select_match : boolean = (DBGWCR_EL1(n).BAS[select] != ‘0’);
        var mask : integer{}            = UInt(DBGWCR_EL1(n).MASK);
        // If DBGWCR_EL1(n).MASK is a nonzero value and DBGWCR_EL1(n).BAS is not set to ‘11111111’, or
        // DBGWCR_EL1(n).BAS specifies a non-contiguous set of bytes behavior is CONSTRAINED
        // UNPREDICTABLE.
        if mask > 0 && !IsOnes(DBGWCR_EL1(n).BAS) then
            byte_select_match = ConstrainUnpredictableBool(Unpredictable_WPMASKANDBAS);
        else
            let LSB : bits(8) = (DBGWCR_EL1(n).BAS AND NOT(DBGWCR_EL1(n).BAS - 1));
            let MSB : bits(8) = (DBGWCR_EL1(n).BAS + LSB);
            if !IsZero(MSB AND (MSB - 1)) then          // Not contiguous
                byte_select_match = ConstrainUnpredictableBool(Unpredictable_WPBASCONTIGUOUS);
                bottom            = 3;                  // For the whole doubleword
            end;
        end;
        // If the address mask is set to a reserved value, the behavior is CONSTRAINED UNPREDICTABLE.
        if mask > 0 && mask <= 2 then
            var c : Constraint;
            var unpred_mask : integer;
            (c, unpred_mask) = ConstrainUnpredictableInteger(3, 31, Unpredictable_RESWPMASK);
            assert c IN {Constraint_DISABLED, Constraint_NONE, Constraint_UNKNOWN};
            case c of
                when Constraint_DISABLED => return FALSE; // Disabled
                when Constraint_NONE     => mask = 0;     // No masking
                // Otherwise the value returned by ConstrainUnpredictableInteger is a not-reserved value
                otherwise                => mask = unpred_mask as integer{3..31};
            end;
        end;
        // When FEAT_LVA3 is not implemented, if the DBGWVR_EL1(n).RESS field bits are not a
        // sign extension of the MSB of DBGWVR_EL1(n).VA, it is CONSTRAINED UNPREDICTABLE
        // whether an address match is detected.
        let unpredictable_ress : boolean = (dbgtop < 55 && !IsOnes(DBGWVR_EL1(n)[63:dbgtop]) &&
                                            !IsZero(DBGWVR_EL1(n)[63:dbgtop]));
        let cmplsb : integer{}    = if mask > bottom then mask else bottom;
        let bottombit : integer{} = bottom;
        var WVR_match : boolean   = (vaddress[dbgtop:cmplsb] == DBGWVR_EL1(n)[dbgtop:cmplsb]);
        if WVR_match && unpredictable_ress then
            WVR_match = ConstrainUnpredictableBool(Unpredictable_DBGxVR_RESS);
        end;
        if mask > bottom then
            // If masked bits of DBGWVR_EL1(n) are not zero, the behavior is CONSTRAINED UNPREDICTABLE.
            if WVR_match && !IsZero(DBGWVR_EL1(n)[cmplsb-1:bottombit]) then
                WVR_match = ConstrainUnpredictableBool(Unpredictable_WPMASKEDBITS);
            end;
        end;
        return (WVR_match && byte_select_match);
    end;

</div>
