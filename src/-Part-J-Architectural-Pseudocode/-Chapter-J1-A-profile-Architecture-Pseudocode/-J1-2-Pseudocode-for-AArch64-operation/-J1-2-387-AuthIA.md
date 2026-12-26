##### ​J1.2.387 AuthIA

##### J1.2.387 AuthIA

<div>

    // AuthIA()
    // ========
    // Returns a 64-bit value containing x, but replacing the pointer authentication code
    // field bits with the extension of the address bits. The instruction checks a pointer
    // authentication code in the pointer authentication code field bits of x, using the same
    // algorithm and key as AddPACIA().
    func AuthIA(x : bits(64), y : bits(64), is_combined : boolean) => bits(64)
    begin
        let APIAKey_EL1 : bits(128) = APIAKeyHi_EL1()[63:0] :: APIAKeyLo_EL1()[63:0];
        if !IsAPIAKeyEnabled() then
            return x;
        else
            return Auth(x, y, APIAKey_EL1, FALSE, ‘0’, is_combined);
        end;
    end;

</div>
