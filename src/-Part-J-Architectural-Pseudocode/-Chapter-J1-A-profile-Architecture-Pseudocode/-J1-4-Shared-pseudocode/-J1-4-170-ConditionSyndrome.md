##### ​J1.4.170 ConditionSyndrome

##### J1.4.170 ConditionSyndrome

<div>

    // ConditionSyndrome()
    // ===================
    // Return CV and COND fields of instruction syndrome
    func ConditionSyndrome() => bits(5)
    begin
        var syndrome : bits(5);
        if UsingAArch32() then
            let cond : bits(4) = CurrentCond();
            if PSTATE.T == ‘0’ then             // A32
                syndrome[4] = ‘1’;
                // A conditional A32 instruction that is known to pass its condition code check
                // can be presented either with COND set to 0xE, the value for unconditional, or
                // the COND value held in the instruction.
                if ConditionHolds(cond) && ConstrainUnpredictableBool(Unpredictable_ESRCONDPASS) then
                    syndrome[3:0] = ‘1110’;
                else
                    syndrome[3:0] = cond;
                end;
            else                                // T32
                // When a T32 instruction is trapped, it is IMPLEMENTATION DEFINED whether:
                //  * CV set to 0 and COND is set to an UNKNOWN value
                //  * CV set to 1 and COND is set to the condition code for the condition that
                //    applied to the instruction.
                if ImpDefBool(“Condition valid for trapped T32”) then
                    syndrome[4] = ‘1’;
                    syndrome[3:0] = cond;
                else
                    syndrome[4] = ‘0’;
                    syndrome[3:0] = ARBITRARY : bits(4);
                end;
            end;
        else
            syndrome[4] = ‘1’;
            syndrome[3:0] = ‘1110’;
        end;
        return syndrome;
    end;

</div>
