##### ​J1.4.521 NextInstrAddr

##### J1.4.521 NextInstrAddr

<div>

    // NextInstrAddr()
    // ===============
    // Return address of the sequentially next instruction.
    impdef func NextInstrAddr{N}() => bits(N)
    begin
        return Zeros{N};
    end;

</div>
