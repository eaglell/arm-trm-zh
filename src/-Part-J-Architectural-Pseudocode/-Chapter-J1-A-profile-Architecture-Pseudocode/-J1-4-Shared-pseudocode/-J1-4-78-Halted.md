##### ​J1.4.78 Halted

##### J1.4.78 Halted

<div>

    // Halted()
    // ========
    readonly func Halted() => boolean
    begin
        return ! EDSCR().STATUS IN {‘000001’, ‘000010’};                    // Halted
    end;

</div>
