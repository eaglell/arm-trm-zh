##### ​J1.3.166 CurrentCond

##### J1.3.166 CurrentCond

<div>

    // CurrentCond()
    // =============
    // Returns the condition code that applies to the currently executing instruction
    impdef func CurrentCond() => bits(4)
    begin
        return Zeros{4};
    end;

</div>
