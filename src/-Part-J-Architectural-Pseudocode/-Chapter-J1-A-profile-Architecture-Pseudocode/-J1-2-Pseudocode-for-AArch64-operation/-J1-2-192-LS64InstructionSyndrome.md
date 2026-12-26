##### ​J1.2.192 LS64InstructionSyndrome

##### J1.2.192 LS64InstructionSyndrome

<div>

    // LS64InstructionSyndrome()
    // =========================
    // Returns the syndrome information and LST for a Data Abort by a
    // ST64B, ST64BV, ST64BV0, or LD64B instruction. The syndrome information
    // includes the ISS2, extended syndrome field.
    impdef func LS64InstructionSyndrome() => (bits(24), bits(11))
    begin
        return (Zeros{24}, LSInstructionSyndrome());
    end;

</div>
