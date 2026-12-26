##### ​J1.2.375 AddPACDB

##### J1.2.375 AddPACDB

<div>

    // AddPACDB()
    // ==========
    // Returns a 64-bit value containing x, but replacing the pointer authentication code
    // field bits with a pointer authentication code, where the pointer authentication
    // code is derived using a cryptographic algorithm as a combination of x, y and the
    // APDBKey_EL1.
    func AddPACDB(x : bits(64), y : bits(64)) => bits(64)
    begin
        let APDBKey_EL1 : bits(128) = APDBKeyHi_EL1()[63:0] :: APDBKeyLo_EL1()[63:0];
        if !IsAPDBKeyEnabled() then
            return x;
        else
            return AddPAC(x, y, APDBKey_EL1, TRUE);
        end;
    end;

</div>
