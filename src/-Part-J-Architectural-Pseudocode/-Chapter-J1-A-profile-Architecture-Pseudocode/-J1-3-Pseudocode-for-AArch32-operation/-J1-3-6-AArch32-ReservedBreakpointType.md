##### ​J1.3.6
AArch32_ReservedBreakpointType

##### J1.3.6 AArch32_ReservedBreakpointType

<div>

    // AArch32_ReservedBreakpointType()
    // ================================
    // Checks if the given DBGBCR(n).BT value is reserved and will generate Constrained Unpredictable
    // behavior, otherwise returns Constraint_NONE.
    func AArch32_ReservedBreakpointType(n : integer, bt_in : bits(4)) => (Constraint, bits(4))
    begin
        var bt : bits(4)       = bt_in;
        var reserved : boolean = FALSE;
        let context_aware : boolean = IsContextAwareBreakpoint(n);
        // Address mismatch
        if bt == ‘010x’ && HaltOnBreakpointOrWatchpoint() then
            reserved = TRUE;
        end;
        // Context matching
        if bt != ‘0x0x’ && !context_aware then
            reserved = TRUE;
        end;
        // EL2 extension
        if bt == ‘1xxx’ && !HaveEL(EL2) then
            reserved = TRUE;
        end;
        // Context matching
        if (bt IN {‘011x’, ‘11xx’} && !IsFeatureImplemented(FEAT_VHE) &&
              !IsFeatureImplemented(FEAT_Debugv8p2)) then
            reserved = TRUE;
        end;
        if reserved then
            var c : Constraint;
            (c, bt) = ConstrainUnpredictableBits{4}(Unpredictable_RESBPTYPE);
            assert c IN {Constraint_DISABLED, Constraint_UNKNOWN};
            if c == Constraint_DISABLED then
                return (c, ARBITRARY : bits(4));
            // Otherwise the value returned by ConstrainUnpredictableBits must be a not-reserved value
            end;
        end;
        return (Constraint_NONE, bt);
    end;

</div>
