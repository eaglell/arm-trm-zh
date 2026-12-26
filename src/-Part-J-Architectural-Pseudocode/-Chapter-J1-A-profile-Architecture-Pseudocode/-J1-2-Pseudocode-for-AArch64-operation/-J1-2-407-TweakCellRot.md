##### ​J1.2.407 TweakCellRot

##### J1.2.407 TweakCellRot

<div>

    // TweakCellRot()
    // ==============
    func TweakCellRot(incell : bits(4)) => bits(4)
    begin
        var outcell : bits(4);
        outcell[3] = incell[0] XOR incell[1];
        outcell[2] = incell[3];
        outcell[1] = incell[2];
        outcell[0] = incell[1];
        return outcell;
    end;

</div>
