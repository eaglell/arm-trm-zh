##### ​J1.4.533 AddressAdd

##### J1.4.533 AddressAdd

<div>

    // AddressAdd()
    // ============
    // Add an address with an offset and return the result.
    // If FEAT_CPA2 is implemented, the pointer arithmetic is checked.
    func AddressAdd(base : bits(64), offset : integer, accdesc : AccessDescriptor) => bits(64)
    begin
        return AddressAdd(base, offset[63:0], accdesc);
    end;
    func AddressAdd(base : bits(64), offset : bits(64), accdesc : AccessDescriptor) => bits(64)
    begin
        var result : bits(64) = base + offset;
        result = PointerAddCheckAtEL(accdesc.el, result, base);
        return result;
    end;

</div>
