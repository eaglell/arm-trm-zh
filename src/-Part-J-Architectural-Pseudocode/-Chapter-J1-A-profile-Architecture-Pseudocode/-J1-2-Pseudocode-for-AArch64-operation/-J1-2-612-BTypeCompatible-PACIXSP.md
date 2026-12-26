##### ​J1.2.612 BTypeCompatible_PACIXSP

##### J1.2.612 BTypeCompatible_PACIXSP

<div>

    // BTypeCompatible_PACIXSP()
    // =========================
    // Returns TRUE if PACIASP or PACIBSP instructions are implicitly compatible with PSTATE.BTYPE,
    // FALSE otherwise.
    func BTypeCompatible_PACIXSP() => boolean
    begin
        let pacinst : PACInstType = PACIxSP;
        return BTypeCompatible_PAC(pacinst);
    end;

</div>
