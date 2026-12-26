##### ​J1.2.389 AuthIB

##### J1.2.389 AuthIB

<div>

    // AuthIB()
    // ========
    // Returns a 64-bit value containing x, but replacing the pointer authentication code
    // field bits with the extension of the address bits. The instruction checks a pointer
    // authentication code in the pointer authentication code field bits of x, using the same
    // algorithm and key as AddPACIB().
    func AuthIB(x : bits(64), y : bits(64), is_combined : boolean) => bits(64)
    begin
        let APIBKey_EL1 : bits(128) = APIBKeyHi_EL1()[63:0] :: APIBKeyLo_EL1()[63:0];
        if !IsAPIBKeyEnabled() then
            return x;
        else
            return Auth(x, y, APIBKey_EL1, FALSE, ‘1’, is_combined);
        end;
    end;

</div>
