##### ​J1.2.212 PointerAddCheckAtEL

##### J1.2.212 PointerAddCheckAtEL

<div>

    // PointerAddCheckAtEL()
    // =====================
    // Apply Checked Pointer Arithmetic for addition at the specified EL.
    func PointerAddCheckAtEL(el : bits(2), result : bits(64), base : bits(64)) => bits(64)
    begin
        return PointerCheckAtEL(el, result, base, FALSE);
    end;

</div>
