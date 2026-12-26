##### ​J1.2.336 CPYSizeChoice

##### J1.2.336 CPYSizeChoice

<div>

    // CPYSizeChoice()
    // ===============
    // Returns the size of the block this performed for an iteration of the copy given the
    // parameters of the destination, source and size of the copy.
    impdef func CPYSizeChoice(memcpy : CPYParams) => MOPSBlockSize
    begin
        return ARBITRARY : MOPSBlockSize;
    end;

</div>
