##### ​J1.2.26
AArch64_ReservedBreakpointType

##### J1.2.26 AArch64_ReservedBreakpointType

<div>

    // AArch64_ReservedBreakpointType()
    // ================================
    // Checks if the given DBGBCR_EL1(n).[BT2,BT] values are reserved and will
    // generate Constrained Unpredictable behavior, otherwise returns Constraint_NONE.
    func AArch64_ReservedBreakpointType(n : integer, bt_in : bits(5)) => (Constraint, bits(5))
    begin
        var bt : bits(5)            = bt_in;
        var reserved : boolean      = FALSE;
        let context_aware : boolean = IsContextAwareBreakpoint(n);
        if bt[4] == ‘0’ then
            // Context matching
            if bt != ‘00x0x’ && !context_aware then
                reserved = TRUE;
            end;
            // EL2 extension
            if bt == ‘01xxx’ && !HaveEL(EL2) then
                reserved = TRUE;
            end;
            // Context matching
            if (bt IN {‘0011x’, ‘011xx’} && !IsFeatureImplemented(FEAT_VHE) &&
                  !IsFeatureImplemented(FEAT_Debugv8p2)) then
                reserved = TRUE;
            end;
            // Reserved
            if bt == ‘0010x’ && !IsFeatureImplemented(FEAT_BWE) && !HaveAArch32EL(EL1) then
                reserved = TRUE;
            end;
        else
            // Reserved
            if bt != ‘10x0x’ then
                reserved = TRUE;
            end;
        end;
        if reserved then
            var c : Constraint;
            (c, bt) = ConstrainUnpredictableBits{5}(Unpredictable_RESBPTYPE);
            assert c IN {Constraint_DISABLED, Constraint_UNKNOWN};
            if c == Constraint_DISABLED then
                return (c, ARBITRARY : bits(5));
            // Otherwise the value returned by ConstrainUnpredictableBits must be a not-reserved value
            end;
        end;
        return (Constraint_NONE, bt);
    end;

</div>
