##### ​J1.2.367 SETSizeChoice

##### J1.2.367 SETSizeChoice

<div>

    // SETSizeChoice()
    // ===============
    // Returns the size of the block this performed for an iteration of the set given
    // the parameters of the destination and size of the set. The size of the block
    // is an integer multiple of alignsize.
    impdef func SETSizeChoice(memset : SETParams, alignsize : integer) => MOPSBlockSize
    begin
        return ARBITRARY : MOPSBlockSize;
    end;

</div>
