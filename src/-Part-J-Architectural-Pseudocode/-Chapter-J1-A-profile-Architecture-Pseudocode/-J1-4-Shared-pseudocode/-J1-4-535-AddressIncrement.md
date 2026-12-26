##### ​J1.4.535 AddressIncrement

##### J1.4.535 AddressIncrement

<div>

    // AddressIncrement()
    // ==================
    // Increment an address and return the result.
    // If FEAT_CPA2 is implemented, the pointer arithmetic may be checked.
    func AddressIncrement(base : bits(64), increment : integer, accdesc : AccessDescriptor) => bits(64)
    begin
        return AddressIncrement(base, increment[63:0], accdesc);
    end;
    func AddressIncrement(base : bits(64), increment : bits(64), accdesc : AccessDescriptor) => bits(64)
    begin
        var result : bits(64) = base + increment;
        // Checking the Pointer Arithmetic on an increment is equivalent to checking the
        // bytes in a sequential access crossing the 0xXXFF_FFFF_FFFF_FFFF boundary.
        if ConstrainUnpredictableBool(Unpredictable_CPACHECK) then
            result = PointerAddCheckAtEL(accdesc.el, result, base);
        end;
        return result;
    end;

</div>
