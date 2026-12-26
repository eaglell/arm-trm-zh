##### ​J1.2.380 AddPACIB2

##### J1.2.380 AddPACIB2

<div>

    // AddPACIB2()
    // ===========
    // Returns a 64-bit value containing x, but replacing the pointer authentication code
    // field bits with a pointer authentication code, where the pointer authentication
    // code is derived using a cryptographic algorithm as a combination of x, y, z, and
    // the APIBKey_EL1.
    func AddPACIB2(x : bits(64), y : bits(64), z : bits(64)) => bits(64)
    begin
        let APIBKey_EL1 : bits(128) = APIBKeyHi_EL1()[63:0] :: APIBKeyLo_EL1()[63:0];
        if !IsAPIBKeyEnabled() then
            return x;
        else
            return AddPAC2(x, y, z, APIBKey_EL1, FALSE);
        end;
    end;

</div>
