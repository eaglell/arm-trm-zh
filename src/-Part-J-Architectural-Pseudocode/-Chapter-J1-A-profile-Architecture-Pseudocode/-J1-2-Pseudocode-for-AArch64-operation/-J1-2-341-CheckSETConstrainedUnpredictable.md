##### ​J1.2.341
CheckSETConstrainedUnpredictable

##### J1.2.341 CheckSETConstrainedUnpredictable

<div>

    // CheckSETConstrainedUnpredictable()
    // ==================================
    // Check for CONSTRAINED UNPREDICTABLE behavior in the SET* and SETG* instructions.
    func CheckSETConstrainedUnpredictable(memset : SETParams)
    begin
        if (memset.s == memset.n || memset.s == memset.d || memset.n == memset.d) then
            let c : Constraint = ConstrainUnpredictable(Unpredictable_MOPSOVERLAP);
            assert c IN {Constraint_UNDEF, Constraint_NOP};
            case c of
                when Constraint_UNDEF => Undefined();
                when Constraint_NOP   => ExecuteAsNOP();
            end;
        end;
        if (memset.d == 31 || memset.n == 31) then
            let c : Constraint = ConstrainUnpredictable(Unpredictable_MOPS_R31);
            assert c IN {Constraint_UNDEF, Constraint_NOP};
            case c of
                when Constraint_UNDEF => Undefined();
                when Constraint_NOP   => ExecuteAsNOP();
            end;
        end;
    end;

</div>
