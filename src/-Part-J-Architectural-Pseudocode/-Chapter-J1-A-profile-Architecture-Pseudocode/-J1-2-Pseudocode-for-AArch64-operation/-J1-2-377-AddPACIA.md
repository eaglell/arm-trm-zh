##### ​J1.2.377 AddPACIA

##### J1.2.377 AddPACIA

<div>

    // AddPACIA()
    // ==========
    // Returns a 64-bit value containing x, but replacing the pointer authentication code
    // field bits with a pointer authentication code, where the pointer authentication
    // code is derived using a cryptographic algorithm as a combination of x, y, and the
    // APIAKey_EL1.
    func AddPACIA(x : bits(64), y : bits(64)) => bits(64)
    begin
        let APIAKey_EL1 : bits(128) = APIAKeyHi_EL1()[63:0]::APIAKeyLo_EL1()[63:0];
        if !IsAPIAKeyEnabled() then
            return x;
        else
            return AddPAC(x, y, APIAKey_EL1, FALSE);
        end;
    end;

</div>
