##### ​J1.4.618 EndOfInstruction

##### J1.4.618 EndOfInstruction

<div>

    // EndOfInstruction()
    // ==================
    // Terminate processing of the current instruction.
    noreturn impdef func EndOfInstruction(EndReason : EndOfInstructionReason)
    begin
        throw EndOfInstructionException{reason=EndReason};
    end;

</div>
