##### ​J1.4.80 Restarting

##### J1.4.80 Restarting

<div>

    // Restarting()
    // ============
    readonly func Restarting() => boolean
    begin
        return EDSCR().STATUS == ‘000001’;                                  // Restarting
    end;

</div>
