##### ​J1.3.168 LastInITBlock

##### J1.3.168 LastInITBlock

<div>

    // LastInITBlock()
    // ===============
    func LastInITBlock() => boolean
    begin
        return (PSTATE.IT[3:0] == ‘1000’);
    end;

</div>
