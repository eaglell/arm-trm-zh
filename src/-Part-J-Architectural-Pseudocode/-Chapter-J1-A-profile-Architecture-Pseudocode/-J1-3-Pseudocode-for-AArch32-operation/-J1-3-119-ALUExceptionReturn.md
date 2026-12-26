##### ​J1.3.119 ALUExceptionReturn

##### J1.3.119 ALUExceptionReturn

<div>

    // ALUExceptionReturn()
    // ====================
    func ALUExceptionReturn(address : bits(32))
    begin
        if PSTATE.EL == EL2 then
            Undefined();
        elsif PSTATE.M IN {M32_User, M32_System} then
            let c : Constraint = ConstrainUnpredictable(Unpredictable_ALUEXCEPTIONRETURN);
            assert c IN {Constraint_UNDEF, Constraint_NOP};
            case c of
                when Constraint_UNDEF =>
                    Undefined();
                when Constraint_NOP =>
                    ExecuteAsNOP();
            end;
        else
            AArch32_ExceptionReturn(address, SPSR_curr());
        end;
    end;

</div>
