##### ​J1.2.374 AddPACDA

##### J1.2.374 AddPACDA

<div>

    // AddPACDA()
    // ==========
    // Returns a 64-bit value containing x, but replacing the pointer authentication code
    // field bits with a pointer authentication code, where the pointer authentication
    // code is derived using a cryptographic algorithm as a combination of x, y and the
    // APDAKey_EL1.
    func AddPACDA(x : bits(64), y : bits(64)) => bits(64)
    begin
        let APDAKey_EL1 : bits(128) = APDAKeyHi_EL1()[63:0] :: APDAKeyLo_EL1()[63:0];
        if !IsAPDAKeyEnabled() then
            return x;
        else
            return AddPAC(x, y, APDAKey_EL1, TRUE);
        end;
    end;

</div>
