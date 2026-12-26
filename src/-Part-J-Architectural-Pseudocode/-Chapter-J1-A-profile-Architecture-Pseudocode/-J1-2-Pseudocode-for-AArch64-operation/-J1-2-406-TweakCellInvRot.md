##### ​J1.2.406 TweakCellInvRot

##### J1.2.406 TweakCellInvRot

<div>

    // TweakCellInvRot()
    // =================
    func TweakCellInvRot(incell : bits(4)) => bits(4)
    begin
        var outcell : bits(4);
        outcell[3] = incell[2];
        outcell[2] = incell[1];
        outcell[1] = incell[0];
        outcell[0] = incell[0] XOR incell[3];
        return outcell;
    end;

</div>
