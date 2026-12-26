##### ​J1.4.611 ConditionHolds

##### J1.4.611 ConditionHolds

<div>

    // ConditionHolds()
    // ================
    // Return TRUE iff COND currently holds
    func ConditionHolds(cond : bits(4)) => boolean
    begin
        // Evaluate base condition.
        var result : boolean;
        case cond[3:1] of
            when ‘000’ => result = (PSTATE.Z == ‘1’);                          // EQ or NE
            when ‘001’ => result = (PSTATE.C == ‘1’);                          // CS or CC
            when ‘010’ => result = (PSTATE.N == ‘1’);                          // MI or PL
            when ‘011’ => result = (PSTATE.V == ‘1’);                          // VS or VC
            when ‘100’ => result = (PSTATE.C == ‘1’ && PSTATE.Z == ‘0’);       // HI or LS
            when ‘101’ => result = (PSTATE.N == PSTATE.V);                     // GE or LT
            when ‘110’ => result = (PSTATE.N == PSTATE.V && PSTATE.Z == ‘0’);  // GT or LE
            when ‘111’ => result = TRUE;                                       // AL
        end;
        // Condition flag values in the set ‘111x’ indicate always true
        // Otherwise, invert condition if necessary.
        if cond[0] == ‘1’ && cond != ‘1111’ then
            result = !result;
        end;
        return result;
    end;

</div>
