##### ​J1.4.684 IsHighestEL

##### J1.4.684 IsHighestEL

<div>

    // IsHighestEL()
    // =============
    // Returns TRUE if given exception level is the highest exception level implemented
    readonly func IsHighestEL(el : bits(2)) => boolean
    begin
        return HighestEL() == el;
    end;

</div>
