##### ​J1.4.186 LSInstructionSyndrome

##### J1.4.186 LSInstructionSyndrome

<div>

    // LSInstructionSyndrome()
    // =======================
    // Returns the extended syndrome information for a second stage fault.
    //  [10]  - Syndrome valid bit. The syndrome is valid only for certain types of access instruction.
    //  [9:8] - Access size.
    //  [7]   - Sign extended (for loads).
    //  [6:2] - Transfer register.
    //  [1]   - Transfer register is 64-bit.
    //  [0]   - Instruction has acquire/release semantics.
    impdef func LSInstructionSyndrome() => bits(11)
    begin
        return ARBITRARY : bits(11);
    end;

</div>
