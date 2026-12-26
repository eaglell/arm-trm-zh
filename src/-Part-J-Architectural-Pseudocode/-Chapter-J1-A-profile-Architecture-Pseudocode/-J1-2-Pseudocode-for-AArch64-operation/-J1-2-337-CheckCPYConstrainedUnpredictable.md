##### ​J1.2.337
CheckCPYConstrainedUnpredictable

##### J1.2.337 CheckCPYConstrainedUnpredictable

<div>

    // CheckCPYConstrainedUnpredictable()
    // ==================================
    // Check for CONSTRAINED UNPREDICTABLE behavior in the CPY* and CPYF* instructions.
    func CheckCPYConstrainedUnpredictable(n : integer, d : integer, s : integer)
    begin
        if (s == n || s == d || n == d) then
            let c : Constraint = ConstrainUnpredictable(Unpredictable_MOPSOVERLAP);
            assert c IN {Constraint_UNDEF, Constraint_NOP};
            case c of
                when Constraint_UNDEF => Undefined();
                when Constraint_NOP   => ExecuteAsNOP();
            end;
        end;
        if (d == 31 || s == 31 || n == 31) then
            let c : Constraint = ConstrainUnpredictable(Unpredictable_MOPS_R31);
            assert c IN {Constraint_UNDEF, Constraint_NOP};
            case c of
                when Constraint_UNDEF => Undefined();
                when Constraint_NOP   => ExecuteAsNOP();
            end;
        end;
    end;

</div>
