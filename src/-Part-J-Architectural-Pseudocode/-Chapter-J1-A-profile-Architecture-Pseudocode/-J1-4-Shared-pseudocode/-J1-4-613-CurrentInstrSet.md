##### ​J1.4.613 CurrentInstrSet

##### J1.4.613 CurrentInstrSet

<div>

    // CurrentInstrSet()
    // =================
    readonly func CurrentInstrSet() => InstrSet
    begin
        var result : InstrSet;
        if UsingAArch32() then
            result = if PSTATE.T == ‘0’ then InstrSet_A32 else InstrSet_T32;
            // PSTATE.J is RES0. Implementation of T32EE or Jazelle state not permitted.
        else
            result = InstrSet_A64;
        end;
        return result;
    end;

</div>
