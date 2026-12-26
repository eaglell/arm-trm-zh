##### ​J1.3.5
AArch32_BreakpointValueMatch

##### J1.3.5 AArch32_BreakpointValueMatch

<div>

    // AArch32_BreakpointValueMatch()
    // ==============================
    // The first result is whether an Address Match or Context breakpoint is programmed on the
    // instruction at “address”. The second result is whether an Address Mismatch breakpoint is
    // programmed on the instruction, that is, whether the instruction should be stepped.
    func AArch32_BreakpointValueMatch(n_in : integer, vaddress : bits(32),
                                      linked_to : boolean) => (boolean, boolean)
    begin
        // “n” is the identity of the breakpoint unit to match against.
        // “vaddress” is the current instruction address, ignored if linked_to is TRUE and for Context
        //   matching breakpoints.
        // “linked_to” is TRUE if this is a call from StateMatch for linking.
        var n : integer = n_in;
        var c : Constraint;
        // If a non-existent breakpoint then it is CONSTRAINED UNPREDICTABLE whether this gives
        // no match or the breakpoint is mapped to another UNKNOWN implemented breakpoint.
        if n >= NUM_BREAKPOINTS then
            (c, n) = ConstrainUnpredictableInteger(0, NUM_BREAKPOINTS - 1, Unpredictable_BPNOTIMPL);
            assert c IN {Constraint_DISABLED, Constraint_UNKNOWN};
            if c == Constraint_DISABLED then return (FALSE, FALSE); end;
        end;
        // If this breakpoint is not enabled, it cannot generate a match.
        // (This could also happen on a call from StateMatch for linking).
        if DBGBCR(n).E == ‘0’ then return (FALSE, FALSE); end;
        var dbgtype : bits(4) = DBGBCR(n).BT;
        (c, dbgtype) = AArch32_ReservedBreakpointType(n, dbgtype);
        if c == Constraint_DISABLED then return (FALSE, FALSE); end;
        // Otherwise the dbgtype value returned by AArch32_ReservedBreakpointType is valid.
        // Determine what to compare against.
        let match_addr : boolean      = (dbgtype == ‘0x0x’);
        let mismatch : boolean        = (dbgtype == ‘010x’);
        let match_vmid : boolean      = (dbgtype == ‘10xx’);
        let match_cid1 : boolean      = (dbgtype == ‘xx1x’);
        let match_cid2 : boolean      = (dbgtype == ‘11xx’);
        let linking_enabled : boolean = (dbgtype == ‘xxx1’);
        // If called from StateMatch, is CONSTRAINED UNPREDICTABLE if the
        // breakpoint is not programmed with linking enabled.
        if linked_to && !linking_enabled then
            if !ConstrainUnpredictableBool(Unpredictable_BPLINKINGDISABLED) then
                return (FALSE, FALSE);
            end;
        end;
        // If called from BreakpointMatch return FALSE for Linked context ID and/or VMID matches.
        if !linked_to && linking_enabled && !match_addr then
            return (FALSE, FALSE);
        end;
        var bvr_match : boolean  = FALSE;
        var bxvr_match : boolean = FALSE;
        // Do the comparison.
        if match_addr then
            let byte : integer = UInt(vaddress[1:0]);
            assert byte IN {0, 2};                     // “vaddress” is halfword aligned
            let byte_select_match : boolean = (DBGBCR(n).BAS[byte] == ‘1’);
            bvr_match = (vaddress[31:2] == DBGBVR(n)[31:2]) && byte_select_match;
        elsif match_cid1 then
            bvr_match = (PSTATE.EL != EL2 && CONTEXTIDR() == DBGBVR(n)[31:0]);
        end;
        if match_vmid then
            let vmid : bits(MAX_VMIDBITS) = VMID();
            var bvr_vmid : bits(MAX_VMIDBITS);
            if ELUsingAArch32(EL2) then
                bvr_vmid = ZeroExtend{MAX_VMIDBITS}(DBGBXVR(n)[7:0]);
            elsif !IsFeatureImplemented(FEAT_VMID16) || VTCR_EL2().VS == ‘0’ then
                bvr_vmid = ZeroExtend{MAX_VMIDBITS}(DBGBXVR(n)[7:0]);
            else
                bvr_vmid = DBGBXVR(n)[15:0];
            end;
            bxvr_match = (PSTATE.EL IN {EL0, EL1} && EL2Enabled() && vmid == bvr_vmid);
        elsif match_cid2 then
            bxvr_match = (PSTATE.EL != EL3 && EL2Enabled() && !ELUsingAArch32(EL2) &&
                          DBGBXVR(n)[31:0] == CONTEXTIDR_EL2()[31:0]);
        end;
        let bvr_match_valid : boolean  = (match_addr || match_cid1);
        let bxvr_match_valid : boolean = (match_vmid || match_cid2);
        let match : boolean = (!bxvr_match_valid || bxvr_match) && (!bvr_match_valid || bvr_match);
        return (match && !mismatch, !match && mismatch);
    end;

</div>
