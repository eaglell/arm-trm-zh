##### ​J1.4.681 HighestEL

##### J1.4.681 HighestEL

<div>

    // HighestEL()
    // ===========
    // Returns the highest implemented Exception level.
    readonly func HighestEL() => bits(2)
    begin
        if HaveEL(EL3) then
            return EL3;
        elsif HaveEL(EL2) then
            return EL2;
        else
            return EL1;
        end;
    end;

</div>
