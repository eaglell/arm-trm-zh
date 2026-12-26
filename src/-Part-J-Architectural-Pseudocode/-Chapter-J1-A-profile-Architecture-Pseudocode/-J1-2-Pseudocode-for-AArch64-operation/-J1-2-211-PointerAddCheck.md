##### ​J1.2.211 PointerAddCheck

##### J1.2.211 PointerAddCheck

<div>

    // PointerAddCheck()
    // =================
    // Apply Checked Pointer Arithmetic for addition.
    func PointerAddCheck(result : bits(64), base : bits(64)) => bits(64)
    begin
        return PointerCheckAtEL(PSTATE.EL, result, base, FALSE);
    end;

</div>
